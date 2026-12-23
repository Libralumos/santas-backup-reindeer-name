from pathlib import Path

ENTRY = "Call her Ctrl-Z, Santa's undo button for when Rudolph's nose, the fog, and the schedule all go wrong at once."


def main() -> None:
    output_path = Path("/output", "entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
