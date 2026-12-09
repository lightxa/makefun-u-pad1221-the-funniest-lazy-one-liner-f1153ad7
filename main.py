"""The Funniest Lazy One-Liner.

Writes a single original one-liner about being lazy to /output/entry.txt.

The joke: an absurd concrete image. The laziness is so advanced that it
has trained the dog to fetch not just the remote and the snacks, but the
one thing it refuses to supply itself: the will to get up. The turn lands
in the last words, where an abstract thing becomes a fetchable object.
"""

from pathlib import Path

# One original line about being lazy. Short on purpose: every word pulls
# toward the laugh, and the punchline is the final phrase.
LINE = (
    "I was so lazy I trained the dog to fetch the remote, the snacks, "
    "and my will to get up."
)

MAX_CHARS = 200


def main() -> None:
    """Write the one-liner to /output/entry.txt as UTF-8 text."""
    text = LINE.strip()
    if not text or len(text) > MAX_CHARS:
        raise ValueError("entry must be 1 to 200 characters")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
