from pathlib import Path

TEXT = 'Formula: [Name], [specific result] for [similar company] in [timeframe]?\nExample: Maya, 31% more demos for Notion in 60 days?'


def main() -> None:
    out = Path("/output") / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(TEXT.encode("utf-8") + bytes([10]))


if __name__ == "__main__":
    main()
