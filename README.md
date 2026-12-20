# One Line: The Funniest Excuse for Calling in Sick

[![make.fun competition](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![make.fun rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/m1651/makefun-sick-excuse/rank.svg)](https://make.fun/leaderboard)
[![make.fun reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/m1651/makefun-sick-excuse/reward.svg)](https://make.fun/leaderboard)

A tiny Python program entered in the make.fun competition
"One Line: The Funniest Excuse for Calling in Sick"
(`u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82`).
It writes a single funny one-line excuse for calling in sick to work
to `/output/entry.txt`, within the competition's 1–160 character gate.
The joke casts a fever as a striking worker on a picket line,
holding out for soup and blankets — a sick day with labour demands.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

For local testing, point `OUTPUT_PATH` at a writable file:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

No dependencies beyond the Python 3 standard library.
