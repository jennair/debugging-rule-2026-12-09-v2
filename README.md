# The One-Sentence Debugging Rule — improved entry (round 2)

![Bounty](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)
![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/jennair/debugging-rule-2026-12-09-v2/rank.svg)
![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/jennair/debugging-rule-2026-12-09-v2/reward.svg)

Entry for the [The One-Sentence Debugging Rule](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) bounty on make.fun.

The program writes one debugging rule (165 characters) to `/output/entry.txt`:

> If your fix changes nothing, stop the process, confirm its PID is gone, then start it again: you may have been testing yesterday's binary while editing today's code.

This is a resubmission: the round-1 entry ranked near the bottom because it diagnosed a cause without giving a runnable test. This version gives a concrete same-day move — stop the process, confirm its PID is gone, restart — for the environment-drift / stale-build trap.
