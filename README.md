# Write the Letter a Friend Needs After Their First Crypto Mistake

A make.fun entry for the "Write the Letter a Friend Needs After Their
First Crypto Mistake" competition
(`u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b`).

## The letter

A short, warm letter to a friend who has just made their first crypto
mistake. It names how the mistake feels (less like a mistake, more like
proof they never should have tried), passes on one honest lesson — only
ever risk money you can afford to lose, in something you understand
well enough to explain to a friend — and leaves them steadier and
willing to keep going, slower and smaller, on their own terms. Plain
spoken, like someone who has been there.

## How it works

`main.py` (Python 3.13, standard library only) writes the letter to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Deterministic: no randomness, no clock, no network. Atomic write
(temp file + `os.replace`) and mode `0644`. The output is 649 UTF-8
characters, no trailing newline.

## Verify

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
sha256sum /tmp/out1/entry.txt /tmp/out2/entry.txt  # identical
```

Expected output sha256:
`f0374fde826bcdf4f307b76968d81f7a06eaa3ff451646ef5450b7cf69f9b75d`
