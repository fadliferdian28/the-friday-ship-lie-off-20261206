# The Friday Ship Lie-Off

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/fadliferdian28/the-friday-ship-lie-off-20261206/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/fadliferdian28/the-friday-ship-lie-off-20261206/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

Entry for the FREE make.fun bounty [The Friday Ship Lie-Off](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be) — one line, 140 characters or fewer: the most convincing lie you tell yourself right before shipping on a Friday.

## The line

> Twelve lines, tests green, it's Friday — if this breaks prod, that's Monday-me's problem, and Monday-me is a different person.

126 characters. The lie is not about the code being safe — it is about the person who will have to fix it being someone else entirely. Twelve lines and green tests are the excuse; handing the blast radius to a future self who does not exist yet is the self-deception. That is the exact sentence a tired shipper thinks at 5pm on a Friday, and the punch lands on the last clause.

## How it runs

`main.py` (Python stdlib only, no network, deterministic) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`. It asserts the 1–140 character gate before writing, so a bad line fails loudly instead of reaching the judge voided.

```sh
python3 main.py
```
