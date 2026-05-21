import random
from typing import Dict


def personalize(text: str, context: Dict[str, str]) -> str:
    """Simple placeholder replacement: replace {key} with context[key]."""
    try:
        return text.format(**context)
    except Exception:
        # fallback: naive replacement
        out = text
        for k, v in context.items():
            out = out.replace('{' + k + '}', str(v))
        return out


def generate_variants(base: str, n: int = 3):
    """Produce small textual variations to avoid identical templates.

    Very lightweight: adds small greetings or sign-offs at random.
    """
    intros = ["Hi", "Hello", "Hey", "Greetings"]
    endings = ["Regards", "Best", "Cheers", "Thanks"]
    variants = []
    for i in range(n):
        intro = random.choice(intros)
        end = random.choice(endings)
        variants.append(f"{intro}, {base}\n\n{end},\nTeam")
    return variants
