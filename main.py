"""One-Line Laugh-Off entry: writes a single funny line to /output/entry.txt.

Stdlib only. The line is written atomically: a temp file in the same
directory, then os.replace, then chmod 644.
"""

import os

LINE = "My video doorbell recognised the postman, the cat, and a fox, then at midnight flagged 'unknown visitor' \u2014 me, locked out, in pyjamas, holding a bin bag like a hostage negotiator."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    tmp_path = "%s.tmp.%d" % (OUTPUT_PATH, os.getpid())
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
