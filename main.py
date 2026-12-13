"""Write a one-line product review of being human to /output/entry.txt."""

from pathlib import Path

REVIEW = (
    "Management never replies, meetings multiply, and my one body is "
    "somehow both the office and the janitor \u2014 would not renew. "
    "\u2605\u2605\u2606\u2606\u2606"
)


def main() -> None:
    assert len(REVIEW.split()) <= 25
    assert 1 <= len(REVIEW) <= 180
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
