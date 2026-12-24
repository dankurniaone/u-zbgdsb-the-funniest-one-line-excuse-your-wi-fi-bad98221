#!/usr/bin/env python3
"""Wi-Fi router excuse one-liner for make.fun."""
import os

LINE = "You restart me every Sunday 'for my own good,' Maya, so I restarted your call mid-sentence. For your own good."


def main():
    output_candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        output_candidates.append(os.path.join(env_dir, "entry.txt"))
    output_candidates.append("/output/entry.txt")
    output_candidates.append(os.path.join(".", "output", "entry.txt"))

    for path in output_candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except Exception:
            continue


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
