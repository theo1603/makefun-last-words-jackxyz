"""Last Words at One Percent entry.

Writes one original funny last-words line a phone battery says as it
hits 1 percent to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default
``/output``). Python 3.13 standard library only; no network, no
randomness, no file reads.

The line: the dying battery blames its owner -- it flashed warnings
at 20% and at 10%, and the owner stayed in the group chat anyway.
The punch lands at the end, in the battery's own voice, with no
goodbye to the world and no pun on 1 percent.
"""

import os

LINE = "I'm at 1%. I warned you at 20%, I warned you at 10% \u2014 you stayed in the group chat. This is on you."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
