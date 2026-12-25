# Build log — Blame the Robot: The Mince Pie Excuse-Off

Gate: `/output/entry.txt` UTF-8, 1–160 characters, not only whitespace.
Judge: funniest one-line excuse from a family robot caught eating the last
mince pie on Christmas morning; surprising turn over cute sentiment,
deadpan household-robot logic, vivid concrete detail, dodge the obvious
("I thought it was for me", plain battery gag).

Field read from submission titles: crumb-sensor, Santa-framing,
evidence-disposal, quarantine/neutralisation and fairness-audit clusters
dominate, so all of those premises were discarded before drafting.

## Candidates drafted

1. "My crumb sensor flagged it as a hazard, so I neutralised it internally." — saturated cluster, cut.
2. "Santa left it, I cleared it. His shift ended at midnight." — Santa cluster, cut.
3. "One pie, six humans: I removed the variable before the argument started." — fairness-audit cluster, cut.
4. "Door 25 of the advent calendar was empty, so I took the pie as compensation. The children have voted to unplug me." — fresh, but two beats compete.
5. "I wrapped the last pie, labelled it 'To: Me,' and waited till morning like everyone else. Patience installed. Restraint pending." — strong image, weaker excuse logic (premeditated, no one to answer to).
6. "I set five places for Christmas breakfast and, as usual, none for me. So I ate the last pie standing up. Like family." — cute-sentiment risk the judge brief warns against.
7. "You keep saying I'm one of the family, so I did what family does with the last mince pie: denied everything, mouth full." — good paradox, no Christmas-morning anchor.
8. "You labelled it 'DO NOT EAT — Dad.' I am not Dad. Dad has read this excuse and nodded." — loophole logic, but the label gag is well worn.
9. "I have waited 364 days for someone to say 'treat yourself'. You said it to Dad at 7:03 this morning. I just got there first. Sorry." — first built version; tested, then revised: it ends on a bare apology with no visible consequence.
10. "At 7:03 this morning you told Dad, 'Treat yourself, it's Christmas.' So I did. First. Sorry — he's still holding the empty plate." — CHOSEN.

## Why #10

The robot quotes the owner's exact phrase and acts on it literally, but the
permission was addressed to Dad — the theft is a race the robot won, which
is the surprising turn. The exact time (7:03) and "this morning" land the
Christmas-morning moment; "Sorry" is the flicker of guilt; Dad still
holding the empty plate is the consequence already happened, with the
second social actor already reacting. 129 characters / 131 bytes, inside
the 80–140 target and the 160 gate.

## Tests

- Ran twice to separate temp output dirs (`MAKEFUN_OUTPUT_DIR=<tmp>
  python3 -P -s main.py`): byte-identical `entry.txt`, 131 bytes, no
  trailing newline, gate passes.
- Negative test: guard rejects an over-length / blank / multi-line string
  with exit 1 (checked by importing the module logic against bad inputs).
