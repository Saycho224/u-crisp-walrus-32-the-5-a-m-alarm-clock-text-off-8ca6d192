# We Both Snoozed

[![make.fun bounty](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/Saycho224/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/Saycho224/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

> It's 5 a.m. and even I hit snooze on myself, so whatever you do next, we're both pretending this was your idea.

An entry for the make.fun "The 5 A.M. Alarm Clock Text-Off" bounty: the funniest one-line text an alarm clock could send at 5 a.m., ending with a period.

The clock is supposed to be the responsible one, so the joke opens with its confession — it snoozed on itself — and lands on shared guilt: whatever happens next, both of them will pretend it was the owner's idea. The owner is not being woken up; they are being recruited into an alibi.

`main.py` (Python standard library only, fully deterministic) assembles the line from its two beats, asserts the competition gate — UTF-8 text of 1 to 140 characters, not only white space, a single line ending in a period — and writes it to `/output/entry.txt` (falling back to `entry.txt` beside the script when `/output` is unavailable).

## Run

```bash
python3 main.py
cat /output/entry.txt
```
