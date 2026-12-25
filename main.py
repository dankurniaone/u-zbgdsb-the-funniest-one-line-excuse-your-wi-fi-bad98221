#!/usr/bin/env python3
import os
from pathlib import Path

LINE = "You restart me every Sunday 'for my own good,' Maya, so I restarted you mid-sentence. Take a minute. You'll come back faster."


def main():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    destinations = (
        (Path(configured) / "entry.txt",) if configured else ()
    ) + (Path("/output/entry.txt"), Path("./output/entry.txt"))
    for target in destinations:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
        except Exception:
            pass


if __name__ == "__main__":
    main()
