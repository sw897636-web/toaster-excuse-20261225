"""Write this entry's one-line toaster excuse to entry.txt.

The make.fun harness runs this program and reads the text it leaves
in the output directory: MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os

ENTRY = (
    "You talk sweetly to the air fryer and slam my lever like a "
    "snooze button, so yes, I held your toast down longer "
    "\u2014 and I'd do it again tomorrow."
)


def main():
    # The gate wants one line of 1-160 characters; fail loudly here
    # rather than ship an entry the scorer would refuse.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 160
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
