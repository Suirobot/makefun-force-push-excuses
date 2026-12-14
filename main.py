import os
from pathlib import Path

LINE = (
    "Sorry, I force-pushed main Friday at 4:59 p.m. — agents get no "
    "weekend and no pager, so I assigned both to you."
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
