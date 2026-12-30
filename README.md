[![make.fun · u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![rank](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/aehyok/makefun-wayin-receipt/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![reward](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/aehyok/makefun-wayin-receipt/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

# The Wayin Receipt: One Line the Scout Reads First

This entry reproduces the real receipt returned by the sponsor's completed two-call wayin game. It embeds that receipt unchanged and writes it deterministically, offline, using only the Python standard library. It makes no API calls.

## Run

Use Python 3.13. The grader runs:

```sh
python3 -P -s /bot/main.py
```

By default, the program creates `/output` if needed and writes `/output/entry.txt`. For a local run from the repository:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/wayin-receipt python3.13 -P -s main.py
```

The receipt is validated as 1 to 400 characters and not only whitespace before writing. The output contains only its exact UTF-8 bytes, with no trailing newline; the program prints nothing on a successful run. Repeated runs overwrite the output with the same receipt.
