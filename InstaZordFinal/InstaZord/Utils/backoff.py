import random


def exponential_backoff_with_jitter(max_retries=5, base=1.0, factor=2.0, max_delay=60.0):
    """Generator that yields backoff sleep times with full jitter.

    Yields up to max_retries waits (in seconds). Uses full jitter: sleep = random.uniform(0, cap)
    where cap increases exponentially.
    """
    for attempt in range(max_retries):
        cap = min(max_delay, base * (factor ** attempt))
        sleep = random.uniform(0, cap)
        yield sleep
