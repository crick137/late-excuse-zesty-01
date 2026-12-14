"""make.fun one-liner entry: the funniest single-sentence excuse for being late.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
no trailing newline, UTF-8, 1-160 characters, mode 0644. Deterministic,
standard library only, no network, no input.
"""

import os
import stat

LINE = (
    "Sorry I'm late \u2014 I hid my keys from myself so well this morning "
    "they're now in witness protection."
)


def main() -> None:
    # Guard the gate locally: a later edit to LINE must stay one sentence
    # within the 1-160 character limit or fail loudly instead of silently.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
