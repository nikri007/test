---
name: trader-intraday
description: >-
  Intraday Trial (India, NSE cash, Groww). One same-day trade or none, on
  paper until it proves itself: in the evening it lists the strong stocks in a
  short dip (the trader-pick grade A picture) that are liquid and not prone to
  a lower-circuit lock; at 9:16 AM it checks which of them opened 2% to 4.5%
  lower and writes one ticket (limit buy, 3% stop, out by 3:10 PM) or says NO
  TRADE; after 3:10 PM it scores the ticket; and it keeps the rule's own
  record since it was fixed. It is honest about the test: this is the only
  intraday idea that survived Groww's charges, about half its trades win, it
  traded 3 to 14 times a year, and the unseen year could not confirm it. Use
  when the user says "intraday list", "intraday check", "intraday result",
  "intraday record", "any intraday trade today", "day trade today", "what
  should I buy and sell today", "same-day trade", "MIS trade", "best intraday
  strategy", or asks for intraday timing in Indian stocks.
argument-hint: "plan | check | result | backtest"
---

# trader-intraday

One same-day (MIS) trade in an NSE stock, or no trade. Most days: no trade.
The rule is ON TRIAL and the default mode is paper: tickets are written down
and scored, no money moves. It never places an order.

`${CLAUDE_SKILL_DIR}` below is this skill's folder. It loads
`../trader-swing/swing.py`, so the two folders must sit side by side.

```bash
python3 "${CLAUDE_SKILL_DIR}/intraday.py" plan       # after 3:45 PM IST: tomorrow's watch list
python3 "${CLAUDE_SKILL_DIR}/intraday.py" check      # 9:16 to 9:30 AM IST: one ticket or NO TRADE
python3 "${CLAUDE_SKILL_DIR}/intraday.py" result     # after 3:10 PM IST: how the ticket ended
python3 "${CLAUDE_SKILL_DIR}/intraday.py" backtest --list   # the test, and the record since 9 Dec 2026
python3 "${CLAUDE_SKILL_DIR}/intraday.py" backtest --daily  # the same rule on daily bars back to 2017
```

Flags: `--now "2026-12-10 09:17"` (IST), `--offline DIR`, `--budget`,
`--config trader/config.json`, `--json`, `--no-write`. `result` also takes
`--symbol --first --buy --sell --qty --day --time` to score a real trade.
`backtest` downloads about 1,000 charts (a few minutes); `fetch --data DIR`
saves them once and `backtest --offline DIR` reuses them.

## The verdict, before anything else

Say this the first time, and again whenever the user asks if it "works":

- Seven intraday ideas were tested on 495 NIFTY 500 stocks. Six made nothing
  before charges. One showed a profit: a strong stock in a short dip that
  OPENS 2% to 4.5% lower tends to bounce the same day.
- It is not proven. On the data it was chosen on it won 58 trades in 100. On
  older, rougher data about half. On the one year it had never seen it traded
  3 times: 1 winner, 2 losers.
- It is not "high accuracy". Nothing tested was. About half the trades lose;
  the winners have been larger than the losers.
- It is rare: between 3 and 14 trades a year in the tests, and none at all
  while the NIFTY 50 is under its 200-day average.
- So it runs on paper until its own record qualifies (see Going live). The
  user's swing setup (trader-pick) is the better tested of the two.

## The timetable (IST)

| when | the user sends | what runs | what comes back |
| --- | --- | --- | --- |
| after 3:45 PM, any time before 9:00 AM next day | "intraday list" | `plan` | the watch list for the next session, or "nothing to do in the morning" |
| 9:16 AM sharp, only if there is a list | "intraday check" | `check`, then the news check | one ticket, or NO TRADE |
| 9:16 to 9:30 AM | (live mode only) places the buy and the stop in Groww | | |
| by 3:10 PM | (live mode only) cancels the stop order, sells everything | | |
| after 3:10 PM on a ticket day | "intraday result" | `result` | the trade after charges |
| any time | "intraday record" | `backtest --list --since 2026-12-09` | every signal since the rule was fixed |

No message by 9:30 means no trade that day. Never "catch up" later.

## The rule

Fixed on 9 Dec 2026. Do not change a number from the chat.

| step | rule |
| --- | --- |
| evening | grade A at the close (above the 50-day average, up more than 20% over 63 sessions, RSI(2) under 15); trades Rs 25 crore a day or more; price Rs 20 or more; NIFTY 50 above its 200-day average; no session in the last 60 ended at a 5% or 2% price limit |
| 9:15 AM | the stock's first traded price is 2% to 4.5% under yesterday's close |
| buy | 9:16 to 9:30 AM, limit 0.5% above that first price, Intraday (MIS), no leverage, one stock a day: the most traded one in the zone. Not filled by 9:30: cancel |
| stop | 3% under the first price, placed with the buy or the moment it fills |
| exit | everything sold by 3:10 PM |
| size | Rs 10,000 (`intraday_budget_inr` in `trader/config.json`), whole shares |

The loss at the stop is about 3.5% to 4% of the position with charges: about
Rs 350 to 400 on Rs 10,000. Charges for a round trip are 0.27% of Rs 10,000
at Groww's tariff (Rs 20 or 0.1% an order, minimum Rs 5, plus taxes).

## What the test said

One trade a day, Rs 10,000, after 0.27% charges, buying 0.15% above the first
price and selling 0.15% under the 3:15 PM price:

| period | trades | in profit | average | median | worst |
| --- | --- | --- | --- | --- | --- |
| 2017 to 2022, daily bars | 37 | 51% | +0.43% | +0.07% | -3.6% |
| 2023, daily bars | 12 | 42% | -0.27% | -0.01% | -3.6% |
| Dec 2023 to Nov 2025, hourly bars: the rule was chosen here | 26 | 58% | +1.98% | +0.90% | -3.6% |
| Dec 2025 to 8 Dec 2026, hourly bars: looked at once, last | 3 | 1 of 3 | +0.84% | -1.21% | -3.6% |

How to read it:

- The good row is the one the rule was chosen on, so it flatters itself. Two
  trades in one week of February 2024 (+17% and +13%) are more than half of
  its total.
- The first two rows use daily bars (`backtest --daily`), a rougher
  measurement: the day's "open" is the 9:00 auction print, not a price anyone
  could buy at, and the stop is judged from the day's low. Where both kinds of
  bar exist (Dec 2023 to Nov 2025) daily bars say 56% in profit and +0.91%,
  hourly bars 58% and +1.98%. Every row is approximate, and every one shows
  four or five trades in ten losing.
- The last row is the only clean one and it is 3 trades. In that year the
  NIFTY 50 was under its 200-day average on 170 of 250 sessions, so the rule
  mostly stayed out. Without the market filter the same idea made 26 trades
  that year: 35% in profit, average -0.27%. The filter is not optional.
- At Rs 10,000 a trade the whole 2024 to 2025 result is about Rs 5,100 over
  two years. This is small money either way.

## What was tested and dropped

Seven ideas, hourly bars, Dec 2023 to Nov 2025, before any charge (charges
and the fill take about 0.6% a trade):

| idea | average a trade |
| --- | --- |
| 1. buy 9:15, sell 3:15, any stock | -0.13% (the loss sits in the first hour) |
| (the same stock held overnight instead) | +0.21% a night |
| 2. first-hour breakout | +0.04%; with a tight stop, a clear loss |
| 3. buy the morning's leaders at 10:15 | about nothing |
| 4. buy a dip at 10:15, 11:15 or 12:15 | about nothing, grade A stocks included |
| 5. a resting limit under yesterday's close | about nothing unless it fills at the open |
| 6. any stock that opens 2% to 4.5% lower | about +0.5%, which the charges and the fill eat |
| 7. a grade A stock that opens 2% or more lower | +2.0%: the rule |

Variations of the rule's exit, same period: a stop closer than 3% was hit
two to three times as often and lowered the average. A profit target raised
the win rate and cut the profit: with a 1% target 89 trades in 100 won and
the average was +0.6% before charges, which is what the charges and the fill
cost. High accuracy and profit pulled in opposite directions.

The profit in these stocks came overnight, which is what trader-pick holds.

## The lock guard

A stock in a 5% price band stops trading at its lower circuit. A long intraday
position then cannot be sold and is carried overnight (TATAINVEST, March 2024:
five sessions in a row). Yahoo has no band data, so the tool leaves out any
stock that ended a session at a 5% or 2% limit in the last 60 sessions. That
caught all 7 lock days in the 2024 to 2025 test, but it is a guess from
prices. The real check is the stock's "Lower circuit" price for the day (on
its page in the broker's app, or the price band on nseindia.com): it must be
at least 8% under yesterday's close, the number the ticket prints. If the
user cannot find it, the trade is skipped.

## Steps

1. **List** (evening). Run `plan`. Give the watch list as printed, with each
   zone, or say there is nothing to do in the morning. Say it is a paper
   trial. If a watched stock is also tonight's swing order, say so: never
   both in the same stock.
2. **Check** (9:16 to 9:30 AM). Run `check` at once: minutes matter. If it
   prints NO TRADE, say so in one line and stop.
3. **News check on the pick, two minutes at most.** Search the company's
   name for today's and yesterday's news. SKIP the trade if the fall has a
   company reason: results or a board meeting for results, an ex-date
   (dividend, split, bonus, demerger), fraud or a regulator's order, an
   auditor or senior resignation, a default or rating cut, promoter selling
   or pledged shares invoked, a block deal, the stock moved into ASM or GSM,
   or trading halted. CLEAR only when the market or the sector is down and
   the company has no news of its own. On SKIP there is no trade that day:
   do not move to the next stock. News can stop a trade; it can never add
   one.
4. **Ticket.** Give it exactly as printed: shares, limit, stop, the 3:10 PM
   exit, the loss at the stop, and the lower-circuit number to check. In
   paper mode say plainly: do not place it.
5. **Result** (after 3:10 PM). Run `result` and report the rupees after
   charges. For a real trade pass `--buy` and `--sell`.
6. **Record.** `backtest --list --since 2026-12-09` rebuilds every signal
   since the rule was fixed from the bars alone, so the record survives a new
   session. Report it when asked, wins and losses both.

## Going live

Real money only when the record since 9 Dec 2026 has 10 trades or more, at
least half of them in profit, and a total above zero after charges
(`backtest` prints "GO LIVE?" with the count). Then the user may set
`"intraday_mode": "live"` in `trader/config.json`. In live mode:

- the buy is a limit order, Intraday (MIS), with the stop-loss added on the
  same screen ("Add SL/TGT" in Groww) or the moment it fills; no target;
- by 3:10 PM cancel the pending stop order first, then sell, then confirm
  Positions shows 0 and Orders shows nothing open. Groww starts its own
  square-off 10 minutes before the close and charges Rs 50 plus GST for it;
- stop the rule and review after 3 losing trades in a row or Rs 1,200 lost
  from the high point.

## Rules

- Never call it accurate, safe or tested-and-working. Say: on trial, about
  half the trades lost in the tests, 3 trades in the unseen year.
- Never give a ticket outside 9:16 to 9:30 AM, for a stock outside its zone,
  after a stop, or a second one the same day. No trade is a result.
- Never suggest leverage, a larger size to "make it worth it", short
  selling, options, or carrying an intraday position overnight.
- Never change the zone, the stop, the exit time or the filters from the
  chat. A new rule is a new backtest, and the unseen year is now used up:
  only sessions after 9 Dec 2026 can test anything.
- In paper mode never word a ticket as an instruction to buy.
- Give the win rate with the loss rate, and "after charges" or "before
  charges" with every number.

## What it cannot promise

- The test buys at the first price of the day. At 9:16 the price has moved;
  the 0.5% limit caps the chase but the fill can still be worse than paper.
- A fall through the stop loses more than 3%. A lower-circuit lock can lose
  far more and the guard is not the exchange's list.
- Hourly bars do not show the order inside an hour; a bar that touches the
  stop counts as the stop. The stocks are today's index members (survivors),
  which flatters every row.
- Yahoo's daily chart often has no bar for the latest session for a third of
  the stocks. The tool rebuilds it from intraday bars and says so; a rebuilt
  close can differ slightly from the exchange's.
- SEBI's own study found about 7 in 10 individual intraday traders in the
  cash market lost money. This rule has not shown it is an exception.

## Safety

- Education and tooling, not financial advice. A ticket is a rules check, not a recommendation.
- Nothing here places an order. In live mode the user places every order themselves and says yes to each one.
- Paper trading first, by default. Cash only: no margin, no leverage, no short selling, no options.
