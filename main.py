from pathlib import Path

PREMISE = "These are not pajamas, they are my work-from-home uniform"
PUNCHLINE = "the meeting is on camera from the shoulders up and the rest of me is technically off duty."
ENTRY_TEXT = "; ".join((PREMISE, PUNCHLINE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
