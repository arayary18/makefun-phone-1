#!/usr/bin/env python3
"""Phone at 1% excuse entry for make.fun.

Running this module prints exactly one line to standard output.
"""

LINE = "I did not die at 1%. I resigned, effective immediately, after carrying your group chat through another 400 good-morning stickers."


def main() -> None:
    """Print the entry and write /output/entry.txt."""
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
