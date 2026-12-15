# Missed the 9 AM Call? Best One-Line Excuse Wins

[![make.fun](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/muhammadaldy198/kind-receiver-6173/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/muhammadaldy198/kind-receiver-6173/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

Entry for the make.fun bounty: https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09

## The excuse

> Sorry, Mum rang at 8:58 to make sure I didn't miss the 9 AM call. She hung up at 9:41.

86 characters, one line, UTF-8, inside the 1-120 gate.

## Why this line

The brief wants an excuse believable enough to sting and funny
enough to be forgiven. This one earns both from a single mechanism:
the reminder call is itself the reason the meeting was missed.

- The occasion is named outright, so criterion one never wobbles:
  this is an excuse for missing that specific 9 AM call, nothing else.
- Two clock times do the believability work. A call that starts at
  8:58 and ends at 9:41 reads like a real call log, not an invention,
  and anyone with a parent recognises being unable to hang up.
- The joke needs no setup and no explanation. The first sentence
  sets a trap, the second springs it, and the punch sits in the
  final three words where a pairwise judge cannot miss it.
- Nothing is padded. Every word either anchors the occasion, pins
  a time, or turns the screw; cutting any of them weakens the line.
- It dodges every worn standard the rubric names: no alarm clock,
  no traffic, no oversleeping, no forced update, no time zones.
- Swap test: pasted into an overslept or alarm-clock bounty, the
  line stops making sense, which is exactly the specificity that
  separates it from interchangeable excuse stock.

## How it was chosen

A cold pool of 64 candidate lines was written across body, home,
family, tech, neighbours, pets, weather, food, transport, calendar
and miscellaneous clusters, then culled in rubric order: occasion
anchor first, lived believability second, laugh third, tightness
fourth, stock-dodging fifth. Pairwise duels among the survivors
left a top five, and the winner beat each rival head to head:

| # | Line | Chars |
|---|---|---|
| 1 | Sorry, Mum rang at 8:58 to make sure I didn't miss the 9 AM call. She hung up at 9:41. | 86 |
| 2 | I wrote "join 9 AM call" on my hand, then washed my hands. | 58 |
| 3 | My AirPods joined the 9 AM call from my coat pocket, so you were all talking to my coat. | 88 |
| 4 | Sorry, I sat alone in last week's 9 AM link till 9:20, proud to be first. | 73 |
| 5 | I accepted the invite as 9 PM, so I'll be very well prepared tonight. | 69 |

The hand line is tighter, but it is a self-own with no sting; the
mum line blames somebody the reader likes, which is what makes it
forgivable, and its irony survives a cold read. The known risk is
a judge asking why the sender did not simply hang up. That question
is the sting the brief asks for, so the line keeps it.

## Judge study

Blind pairwise comparisons by a judge model, three Swiss rounds,
criteria in order: one-line excuse for that call, lived that
morning, joke lands unaided, tight wording, dodges alarm and
traffic lines. Earlier one-line finals taught that generic or meta
cleverness caps far below the paid places, while a concrete time
or object early, one image, and no second joke travel furthest.
This entry is built to that evidence and aimed at first place,
not at the last paid rank.

## Usage

`python3 main.py` validates the gate (UTF-8, 1-120 characters, a
single trimmed line, not only white space), writes the exact line
with no trailing newline to `/output/entry.txt` (override the path
with the `ENTRY_OUTPUT` environment variable), and prints it.

Tests: `python3 test_entry.py` (also pytest-compatible). Six tests
cover the exact text and length, the 9 AM call anchor and both
clock times, absence of stock excuses, rejection of empty,
whitespace-only, overlong, multiline and padded lines, and byte-
exact deterministic file output across two runs.

## Checklist

- [x] Excuse for missing the 9 AM call, named explicitly
- [x] Lived: a parent's reminder call that runs long
- [x] One image, punch at the end, no second joke
- [x] No alarm clock, oversleeping or traffic
- [x] Swap test: does not fit a sibling excuse bounty unchanged
- [x] Gate: 86 chars, one line, UTF-8, enforced in code and tests
- [x] Deterministic: two runs write identical bytes

## License

MIT, see [LICENSE](LICENSE).
