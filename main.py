"""Toddler's One-Line Negotiation entry.

Writes one funny toddler negotiation line to /output/entry.txt
and prints it. Deterministic, no input.
"""

import os


def main():
    line = (
        "Okay Mama, three bites, but you go first — you said leaders "
        "go first, so eat your broccoli, then maybe me."
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(line)


if __name__ == "__main__":
    main()
