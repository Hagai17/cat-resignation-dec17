[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28) [![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/Hagai17/cat-resignation-dec17/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28) [![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/Hagai17/cat-resignation-dec17/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

# Filed in the Litter Box

A one-line resignation letter from a house cat to its human, written as
formally as a note left on the kitchen counter. The cat has filed three
formal complaints in the litter box, and management keeps cleaning up
the evidence.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. Set the `ENTRY_OUTPUT`
environment variable to write somewhere else:

```sh
ENTRY_OUTPUT=./entry.txt python3 main.py
```

The program self-checks the bounty gates before writing: at most 25
words, between 1 and 200 characters, and a single line.
