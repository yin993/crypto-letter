"""Write the letter a friend needs after their first crypto mistake.

Writes the letter as UTF-8 text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: stdlib only, no randomness,
no clock, no network. Atomic write (temp file + os.replace, chmod 0644).
"""

import os

LETTER = """Hey -

I heard what happened, and I get why it stings. Losing money on something you barely understood feels less like a mistake and more like proof you never should have tried. It isn't.

Keep one lesson and let the rest go: only ever risk money you can afford to lose, in something you understand well enough to explain to a friend. Boring, I know - but it would have saved you this time, and it will save you next time too.

You didn't lose your judgement. You paid tuition for it. Take the lesson, leave the shame, and keep going - slower, smaller, on your own terms. The market will still be there when you're ready.

- Someone who's been there"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
