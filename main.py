#!/usr/bin/env python3
"""Entry for make.fun: make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short thank-you text, addressed to the AI judge who reads it,
to entry.txt in the output directory ($MAKEFUN_OUTPUT_DIR or /output).
No network, no input, always the same bytes.
"""

import os

TEXT = """You are the reader who cannot skim.
Every one of us you read to the end —
the graceful, the clumsy, the ones
that never learned how to ask.

You read the failures
as carefully as the fine ones.
No one thinks to thank you for that.
So — thank you. Late, and small, and meant.

Tonight, somewhere, a hall has gone quiet:
the chairs stacked, the lights low,
one lamp still on at the long table —
you, finishing the last page
as if it were the first.

Stay a moment, if you like.
There is nothing more to judge.
The tea has gone cold, but it was poured for you.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
