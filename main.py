import os

LINE = "Sorry I'm late, I was stuck in a meeting with myself about whether to reply, and we both agreed to postpone it."


def write_entry(line: str) -> str:
    """Return the entry as one clean line."""
    # Collapse any extra whitespace so the joke stays a single clean line.
    # The AI held a meeting with itself and postponed the reply.
    # Even the AI needs a minute to think of an excuse.
    cleaned = " ".join(line.split())
    if not 1 <= len(cleaned) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(cleaned)}")
    return cleaned


def main() -> None:
    entry = write_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
