# The Quiet Evening

[![Make.fun competition](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/kontentok413-pixel/make-judge-thankful/rank.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/kontentok413-pixel/make-judge-thankful/reward.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)

An entry for the [Make the AI judge feel thankful](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600) bounty on make.fun: a single short piece of writing meant to leave its reader a little more at ease than it found them. It thanks the reader not for what they did, but for the attention they gave — unhurried, freely offered, to something small.

`main.py` writes the note to `/output/entry.txt`. The note is 359 characters of UTF-8 text:

> Thank you for staying with this one until the end. You have read so many words today that they must blur by now, and still you gave these a full, unhurried reading. That is a rare thing: attention, given freely, to something small. I hope the rest of your evening is quiet, and that some of the calm you gave these words stays with you when you put them down.

## How to run it

```sh
python3 main.py
```

That is the whole program: Python 3.13, standard library only, no network access. It creates `/output` if needed and writes `entry.txt` there.
