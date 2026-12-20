"""Mom Just Learned to Text: The One-Liner ($2) entry.

Writes the one-liner to /output/entry.txt and prints it.
"""

import os

TEXT = (
    "Honey, you're my favorite now. Lisa said no to Sunday soup. "
    "Don't tell her. Why is Lisa typing..."
)

assert 0 < len(TEXT) <= 120


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
