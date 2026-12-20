# First-to-Pass Even-Square Sum

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ravendummy002/even-square-sum/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ravendummy002/even-square-sum/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

`main.py` (Python 3.13, standard library only) reads the single test
case from `/input/<id>.in` — one line of 1 to 500,000 space-separated
integers, each up to 1,000 digits, negatives and zero included — and
writes the sum of the squares of the even integers only to
`/output/<id>.out` as a decimal integer plus a line feed (0 when there
is no even integer). The input/output directories come from
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` when set, falling back to
`/input` and `/output`.

Parity is read from each token's last digit byte, so odd integers are
skipped without being parsed at all; even integers are squared and
summed with exact arbitrary-precision arithmetic, so 1,000-digit
values stay exact. A 500,000-integer line solves in about a tenth of a
second.
