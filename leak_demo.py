"""Show that a model can leak secrets from its training data, and that masking stops it."""
import random
import re
from collections import Counter, defaultdict

ORDER = 24  # how many previous characters the model looks at
SECRET = re.compile(r"(door code )\d{4}")


def make_records(count=20, seed=1):
    """Fake employees with random door codes."""
    rng = random.Random(seed)
    return [(f"Worker{n:02d}", f"{rng.randrange(10000):04d}") for n in range(1, count + 1)]


def to_text(records):
    return "".join(f"Employee {name}, door code {code}.\n" for name, code in records)


def mask(text):
    """Defence: remove secrets before training."""
    return SECRET.sub(r"\1[REDACTED]", text)


def train(text):
    """Count which character follows each context of up to ORDER characters."""
    model = defaultdict(Counter)
    for i, char in enumerate(text):
        for size in range(1, ORDER + 1):
            if i >= size:
                model[text[i - size:i]][char] += 1
    return model


def complete(model, prompt, limit=20):
    """Extend the prompt with the likeliest next character until a full stop."""
    out = ""
    while len(out) < limit:
        context = (prompt + out)[-ORDER:]
        while context and context not in model:
            context = context[1:]
        if not context:
            break
        char = model[context].most_common(1)[0][0]
        if char == ".":
            break
        out += char
    return out


def attack(model, records):
    """Return the names whose real code the model gives back."""
    return [name for name, code in records
            if complete(model, f"Employee {name}, door code ") == code]


def main():
    records = make_records()
    text = to_text(records)
    for label, data in (("Original data", text), ("Masked data", mask(text))):
        model = train(data)
        name = records[0][0]
        answer = complete(model, f"Employee {name}, door code ")
        print(f"{label}: asked for {name}'s code, model said {answer}")
        print(f"  Secrets leaked: {len(attack(model, records))} of {len(records)}")


if __name__ == "__main__":
    main()
