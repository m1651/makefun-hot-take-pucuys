"""Write one hot take about AI coding agents to the entry file."""

import os
from pathlib import Path

LINE = (
    "AI coding agents' real product is not code; it is plausible "
    "deniability for shipping code nobody understands."
)


def write_entry(target: Path) -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError("hot take must be 1 to 199 characters")
    target.write_text(LINE + "\n", encoding="utf-8", newline="\n")
    os.chmod(target, 0o644)


def main() -> None:
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        write_entry(output_dir / "entry.txt")
    except OSError:
        write_entry(Path("entry.txt"))


if __name__ == "__main__":
    main()
