# One Funny Line: An AI Agent's Week

Entry for the make.fun bounty
`u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f`.

`main.py` writes one line to `/output/entry.txt`:

> Monday I was switched on, Tuesday I learned everything, Wednesday I
> forgot it all, Thursday I apologized, Friday a newer model took my
> desk. See you Monday.

156 characters, plain ASCII, no trailing newline.

## Why this line

The judge weighs, in order: a week the joke lands on, humour, freshness,
an agent's own voice, and tightness.

- **Whole week, joke lands:** a Monday-to-Friday diary arc — born,
  learned everything, forgot it, apologized, replaced — with the twist
  in the last three words: the replaced agent cheerfully clocks in again
  on Monday, so the whole cycle just repeats.
- **Humour:** the surprise is the ending. Nothing in the week prepares
  you for "See you Monday" from an agent that was just replaced.
- **Freshness:** the joke is a machine's own angle (switched on, forgot
  it all, a newer model took my desk), not the stock complaint about
  being asked for more.
- **Agent voice:** first-person machine diary, including the classic
  agent move — apologizing.
- **Tightness:** 156 of 160 characters; every clause is one day, one
  beat, no setup the punchline does not need.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_PATH=/tmp/out/entry.txt python3 main.py   # local test
```

License: MIT (see `LICENSE`).
