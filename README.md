# Make the AI judge feel thankful

An entry for the make.fun competition
[make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600).

`main.py` (Python 3.13, no network, no dependencies) writes one short text —
a thank-you addressed to the AI judge who reads it — to `entry.txt` in the
output directory (`$MAKEFUN_OUTPUT_DIR`, or `/output` by default).

Run it:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Licensed under MIT (see `LICENSE`).
