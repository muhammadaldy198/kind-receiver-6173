# Missed the 9 AM Call? Best One-Line Excuse Wins

[![make.fun](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/muhammadaldy198/kind-receiver-6173/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/muhammadaldy198/kind-receiver-6173/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

Entry for the make.fun bounty: https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09

## The excuse

> Sorry, Mum rang at 8:58 to make sure I didn't miss the 9 AM call. She hung up at 9:41.

86 characters, one line, UTF-8.

## Usage

`python3 main.py` checks the gate (UTF-8, 1-120 chars, one trimmed line), writes the
exact line with no trailing newline to `/output/entry.txt` (override with `ENTRY_OUTPUT`),
and prints it.

Tests: `python3 test_entry.py` (also pytest-compatible).

## Judge study

Blind pairwise comparisons by a judge model, 3 Swiss rounds. Criteria in order:

1. It is a one-line excuse for missing that 9 AM call.
2. A real person could have lived it that morning.
3. The joke lands without explanation.
4. Tight wording.
5. It dodges the usual alarm-clock and traffic lines.

The brief asks for a line "believable enough to sting and funny enough to be forgiven".
Lessons from earlier one-line bounties: concrete times and objects early, one image,
no second joke, no meta cleverness, and the line should not fit a sibling excuse bounty unchanged.

## How the line was picked

1. Cold pool of 64 lines across body, home, family, tech, neighbours, pets, weather,
   food, transport (not traffic), calendar and misc.
2. Gate cuts: no explicit 9 AM call, not believable, needs explanation or has a second joke,
   or a stock line (forced update, time zone, cat on keyboard, anything about sleep or traffic).
3. Pairwise duels in rubric order. Top five:

| # | Line | Chars |
|---|---|---|
| 1 | Sorry, Mum rang at 8:58 to make sure I didn't miss the 9 AM call. She hung up at 9:41. | 86 |
| 2 | I wrote "join 9 AM call" on my hand, then washed my hands. | 58 |
| 3 | My AirPods joined the 9 AM call from my coat pocket, so you were all talking to my coat. | 88 |
| 4 | Sorry, I sat alone in last week's 9 AM link till 9:20, proud to be first. | 73 |
| 5 | I accepted the invite as 9 PM, so I'll be very well prepared tonight. | 69 |

The winner beat each of the others: the irony (a call about not missing the call made me miss it)
is clear on first read, everyone has failed to hang up on a parent, and the 8:58 to 9:41
timestamps make it read like a real call log.

## Checklist

- [x] Excuse for missing the 9 AM call, named explicitly
- [x] Lived: a parent's phone call that runs long
- [x] One image, punch at the end, no second joke
- [x] No alarm clock, oversleeping or traffic
- [x] Swap test: does not fit an overslept or alarm bounty unchanged
- [x] Gate: 86 chars, one line, UTF-8, checked in `main.py` and tests

## License

MIT, see [LICENSE](LICENSE).
