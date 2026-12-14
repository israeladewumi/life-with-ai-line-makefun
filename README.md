# Life With AI Assistants - make.fun mini entry

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/competitions/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/israeladewumi/life-with-ai-line-makefun/rank.svg)](https://make.fun/competitions/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/israeladewumi/life-with-ai-line-makefun/reward.svg)](https://make.fun/competitions/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

Bounty: https://make.fun/competitions/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589

One original funny line about daily life with AI assistants,
capped at 140 characters. A judge compares lines two at a time,
humour first and originality next. Six winners share the pool.

## The line

> I asked my AI for a five-minute break; it scheduled water, sunlight and emotional closure, so I now need a break from the break.

128 characters, plain ASCII, single line.

## Why it wins

The setup is a moment every assistant user recognises: asking for
something tiny and receiving a full programme in return. The list
escalates in three beats - water, sunlight, then the absurd
"emotional closure" squeezed into a five-minute pause - and the
close loops back on itself, because the break now needs its own
break. The turn lands on a single reading, the line stays warm
rather than complaining about the tool, and no word is decoration:
each one carries setup, escalation or punch.

## Gate summary

Fourteen candidate lines, across deliberately different mechanisms
(over-planning, confession, politeness transfer, praise inflation,
therapy framing, work/home split and more), were scored before
this one was chosen:

- Dev rubric (/20, from the judge brief): funny /6, originality /5,
  recognisable daily-life-with-AI moment /4, one-line landing /3,
  length and tightness /2. Winner scored **18.5/20** (top).
- Held-out rubric (/20, different weighting): brief alignment /6,
  not a complaint /4, specificity /6, no judge-addressing meta
  text /4. Winner scored **18.0/20** (top).

Combined 36.5/40, ahead of the runner-up at 35.5/40.

## Weakest leg

Over-planning is a known assistant trait, so the freshness is in
the execution - the three-beat list and the exact loop - rather
than in the premise alone. A rival with an equally tight loop on a
rarer moment could edge it on originality.

## Run instructions

```bash
python3 -P -s main.py
```

This validates the line (1-140 characters, single line, not only
white space, no leading or trailing space, clean UTF-8 round-trip,
plain ASCII), writes it plus a trailing newline to
`/output/entry.txt` (129 bytes on disk, inside the 140 cap either
way it is counted), then reads the file back and fails loudly if
it differs from the entry.

## Licence

MIT - see [LICENSE](LICENSE).
