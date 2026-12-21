"""A five-minute plea addressed directly to the alarm clock.

The sleeper is not asking to skip the day, only to finish a
negotiation with tomorrow. That small diplomatic victory is
apparently too important to interrupt with consciousness.
"""

from pathlib import Path

# Address the alarm like a diplomat who might still be persuaded.
THE_PLEA = "Please, alarm, five more minutes"
THE_NEGOTIATION = "I was just negotiating with tomorrow"
THE_TURN = "and it was finally losing"

OUTPUT_PATH = Path("/output/entry.txt")


def build_plea() -> str:
    """Assemble the one-sentence request for five more minutes."""
    explanation = THE_NEGOTIATION + ", " + THE_TURN
    return THE_PLEA + ": " + explanation + "."


def verify_plea(line: str) -> str:
    """Check one sentence, one line, and the losing tomorrow."""
    assert "\n" not in line
    assert line.count(".") == 1 and line.endswith(".")
    assert "five more minutes" in line
    assert "negotiating with tomorrow" in line
    return line


def main() -> None:
    """Write the checked plea to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(verify_plea(build_plea()).encode("utf-8"))


if __name__ == "__main__":
    main()
