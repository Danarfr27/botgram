import time
import random
import threading
import logging
from typing import Optional

from .backoff import exponential_backoff_with_jitter


class TokenBucket:
    def __init__(self, capacity: float, refill_rate_per_sec: float):
        self.capacity = float(capacity)
        self._tokens = float(capacity)
        self.refill_rate = float(refill_rate_per_sec)
        self.timestamp = time.monotonic()
        self._lock = threading.Lock()

    def _refill(self):
        now = time.monotonic()
        elapsed = now - self.timestamp
        add = elapsed * self.refill_rate
        if add > 0:
            self._tokens = min(self.capacity, self._tokens + add)
            self.timestamp = now

    def consume(self, tokens: float = 1.0) -> bool:
        with self._lock:
            self._refill()
            if self._tokens >= tokens:
                self._tokens -= tokens
                return True
            return False

    def wait_for_token(self, tokens: float = 1.0):
        # block until tokens available
        while True:
            with self._lock:
                self._refill()
                if self._tokens >= tokens:
                    self._tokens -= tokens
                    return
            time.sleep(0.05)


class RequestManager:
    """Wrap a requests.Session to add humanizing delays, rate limiting and backoff.

    Usage: requester = RequestManager(session, delay_min=1, delay_max=3, rate_limit_per_min=60)
    Then use requester.request('GET', url, **kwargs) instead of session.get/post.
    """

    def __init__(self, session, delay_min: float = 0.5, delay_max: float = 2.0,
                 rate_limit_per_min: int = 60, max_retries: int = 4, humanize: bool = True):
        self.session = session
        self.delay_min = float(delay_min)
        self.delay_max = float(delay_max)
        self.max_retries = int(max_retries)
        self.humanize = bool(humanize)
        # token bucket parameters: capacity=rate_limit_per_min tokens, refill rate = tokens per second
        capacity = max(1.0, float(rate_limit_per_min))
        refill_per_sec = float(rate_limit_per_min) / 60.0
        self.bucket = TokenBucket(capacity=capacity, refill_rate_per_sec=refill_per_sec)
        self.logger = logging.getLogger('RequestManager')

    def _human_delay(self):
        if not self.humanize:
            return
        delay = random.uniform(self.delay_min, self.delay_max)
        self.logger.debug(f"human delay: {delay:.2f}s")
        time.sleep(delay)

    def request(self, method: str, url: str, **kwargs):
        method = method.upper()
        # wait for rate limit token
        self.bucket.wait_for_token()

        # human-like small delay before outgoing request
        self._human_delay()

        # perform request with backoff on network/server errors
        last_exc: Optional[Exception] = None
        for wait in exponential_backoff_with_jitter(max_retries=self.max_retries):
            try:
                resp = self.session.request(method, url, **kwargs)
                # treat 5xx as retryable
                if resp is not None and resp.status_code and 500 <= resp.status_code < 600:
                    self.logger.warning(f"server error {resp.status_code} for {url}, retrying after backoff")
                    time.sleep(wait)
                    continue
                return resp
            except Exception as e:
                last_exc = e
                self.logger.warning(f"request error {e} for {url}, retrying after {wait:.2f}s")
                time.sleep(wait)

        # final attempt without waiting further
        try:
            return self.session.request(method, url, **kwargs)
        except Exception:
            # re-raise last exception for caller to handle
            if last_exc:
                raise last_exc
            raise
