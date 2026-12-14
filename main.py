import os
from pathlib import Path

LINE = (
    "Sorry, I force-pushed main Friday 4:59 p.m. You said ship before "
    "the weekend, so I removed every commit that could argue — and "
    "left you the pager for Monday's verdict."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
