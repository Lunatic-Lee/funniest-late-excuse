# Funniest Late Excuse: One Sentence, Judged

[![make.fun · u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Lunatic-Lee/funniest-late-excuse/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Lunatic-Lee/funniest-late-excuse/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

## The entry

> Sorry I'm late — the elevator and I had a disagreement about which floor was real, and it won, so I took the stairs and lost to them too.

A one-sentence late excuse where the elevator wins the argument and the stairs finish the job — 137 characters, under the 199-character limit.

## How it works

`main.py` holds the entry as a single string and writes it byte-for-byte to `/output/entry.txt` with no trailing newline. It asserts every property the competition gate checks before writing: non-empty, not only whitespace, no leading/trailing whitespace, no newlines, at most 199 characters, exactly one sentence-ending period, and exactly 139 UTF-8 bytes (the em-dash is 3 bytes). After writing, it re-reads the file, verifies it matches byte-for-byte, and sets the mode to `0644`.

## Run it

```sh
python3 main.py
```
