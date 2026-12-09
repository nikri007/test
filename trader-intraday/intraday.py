#!/usr/bin/env python3
"""Intraday gap-dip trial for trader-intraday: one same-day trade in a strong NSE stock that opens
2% to 4.5% lower, or NO TRADE. Standard library only (it loads ../trader-swing/swing.py).

    python3 intraday.py plan        # after 3:45 PM IST (or before 9:00 next morning): the watch list
    python3 intraday.py check       # 9:16 to 9:30 AM IST on the trade day: the one ticket, or NO TRADE
    python3 intraday.py result      # after 3:10 PM IST: how the ticket ended
    python3 intraday.py backtest    # the rule on about 3 years of hourly bars, trade by trade
    python3 intraday.py backtest --daily     # the same rule on daily bars back to 2017 (rougher)
    python3 intraday.py fetch --data DIR     # save the bars once; then add --offline DIR to backtest

READ THIS FIRST. This rule is ON TRIAL. It is the only one of the seven intraday ideas tested here
that still showed a profit after Groww's charges, and the year of data it had never seen could not
confirm it: 3 trades, 1 in profit. Until its own record says otherwise the mode is "paper": the
ticket is written down and followed with no money. Nothing here can place an order.

THE RULE (fixed on 9 Dec 2026, before the last year of data was looked at)
  evening   the stock is GRADE A at the close, the same picture trader-pick buys: above its 50-day
            average, up more than 20% over 63 sessions, RSI(2) under 15 (a one or two day dip);
            it trades Rs 25 crore a day or more (20-day average), costs Rs 20 or more, has 210 bars;
            the NIFTY 50 closed above its 200-day average;
            and no session in the last 60 ENDED at a 5% or 2% price limit (the lock guard, below).
  9:15      its first traded price is 2% to 4.5% under yesterday's close.
  buy       between 9:16 and 9:30, a LIMIT order 0.5% above that first price, intraday (MIS), no
            leverage. One stock a day: the most traded one in the zone. Not filled by 9:30: cancel.
  stop      3% under the first price, placed the moment the buy fills.
  exit      everything sold by 3:10 PM (Groww squares off around 3:20 PM and charges for it).
  never     more than one trade a day, a second try after a stop, or a stock that is also
            tonight's swing order.

WHY SO NARROW. Seven ideas, hourly bars for 495 NIFTY 500 stocks, Dec 2023 to Nov 2025, before
any charge:
    1 buy 9:15, sell 3:15, any stock            -0.13% a day (the loss sits in the first hour)
      (the same stock held overnight instead    +0.21% a night)
    2 first-hour breakout                       +0.04%; with a tight stop, a clear loss
    3 buy the morning's leaders at 10:15        about nothing
    4 buy a dip at 10:15, 11:15 or 12:15        about nothing, grade A stocks included
    5 a resting limit under yesterday's close   about nothing unless it fills AT the open
    6 any stock that opens 2% to 4.5% lower     about +0.5%, which the charges and the fill eat
    7 grade A stock that OPENS 2% or more down  +2.0%  <- the only one that covered the charges
A round trip costs 0.27% of a Rs 10,000 position at Groww's tariff, and the fill costs more on
top, so an idea needs about 0.6% a trade before it earns anything. The profit in these stocks came
from holding overnight, which is what trader-pick does; the hours 9:15 to 3:30 gave it back.

WHAT THE TEST SAID (one trade a day, Rs 10,000, after 0.27% charges, buying 0.15% above the first
price and selling 0.15% under the 3:15 price, stops filled 0.2% worse):
                                              trades  in profit  average  median  worst
    2017 to 2022   daily bars (--daily)           37     51%     +0.43%   +0.07%  -3.6%
    2023           daily bars (--daily)           12     42%     -0.27%   -0.01%  -3.6%
    Dec 2023 to Nov 2025 (the rule was CHOSEN here) 26   58%     +1.98%   +0.90%  -3.6%
    Dec 2025 to 8 Dec 2026 (looked at once, last)  3   1 of 3    +0.84%   -1.21%  -3.6%
Read it like this. The good row is the one the rule was chosen on, and two trades in one week of
February 2024 (+17% and +13%) are more than half of its total. The first two rows are on daily
bars, a rougher measurement: the day's "open" is the thin 9:00 auction print, not a price you could
have bought at, and the stop is judged from the day's low. Where both kinds of bar exist (Dec 2023
to Nov 2025) daily bars say 56% in profit and +0.91%, hourly bars 58% and +1.98%, so every row is
approximate. The last row is the only clean one and it is 3 trades: 1 winner, 2 losers. In that
year the NIFTY 50 was under its 200-day average on 170 of 250 sessions, so the rule mostly stayed
out. Without the market filter the same idea made 26 trades that year: 35% in profit, average
-0.27%. So: about half the trades win, the winners have been bigger than the losers, it traded
between 3 and 14 times a year, and it is NOT proven.
This is not a "high accuracy" rule and nothing tested here was.

GOING LIVE. "intraday.py backtest" ends with every signal since 9 Dec 2026, worked out from the
bars alone. Real money only after that record has 10 trades or more, at least half of them in
profit, and a total above zero after charges. Then set "intraday_mode": "live" in
trader/config.json. Until then every ticket is a paper ticket.

THE LOCK GUARD. A stock in a 5% price band stops trading at its lower circuit: there are sellers
and no buyers, a long intraday position cannot be closed, and it is carried overnight (TATAINVEST
in March 2024 locked five sessions running). Yahoo carries no band data, so the tool leaves out any
stock that ended a session at a 5% or 2% limit in the last 60: that caught all 7 such days in the
2024 to 2025 test. It is a guess from prices, not the exchange's list. The real check is one
number: the "Lower circuit" Groww shows for the stock must be at least 8% under yesterday's close.

WHAT IT CANNOT KNOW. The test buys at the first price of the day; at 9:16 the price has moved (the
0.5% limit caps how far you chase it). Hourly bars do not show the order inside an hour: a bar that
touches the stop counts as the stop. The stocks are TODAY's index members (survivors), which
flatters every row. An ex-dividend or split morning looks like a gap: the check drops a stock
whose previous close changed overnight, and the news check must confirm it. Past results do not
predict future results. Education and tooling, not financial advice. Nothing is placed.
"""

import argparse
import concurrent.futures
import datetime
import gzip
import importlib.util
import json
import math
import os
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))


def _load_swing():
    path = os.path.join(HERE, "..", "trader-swing", "swing.py")
    if not os.path.isfile(path):
        sys.exit("intraday.py needs trader-swing/swing.py next to the trader-intraday folder (not found at %s)" % path)
    spec = importlib.util.spec_from_file_location("trader_swing_lib", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sw = _load_swing()
SwingError, rupees, wd = sw.SwingError, sw.rupees, sw.wd

RULE = {"gap_top": 2.0, "gap_floor": 4.5, "chase": 0.5, "stop": 3.0, "min_turnover": 2.5e8, "guard_days": 60,
        "entry_from": (9, 16), "entry_until": (9, 30), "exit_by": (15, 10), "market_filter": True}
FROZEN = "2026-12-09"            # the rule was fixed on this day; signals from here on are the only untouched record
PERIODS = (("the rule was CHOSEN here", "0000-00-00", "2025-12-01"),
           ("looked at once, last", "2025-12-01", FROZEN),
           ("since the rule was fixed", FROZEN, "9999-99-99"))
GO_LIVE = {"trades": 10, "win_pct": 50.0}
SLIP = {"in": 0.15, "out": 0.15, "stop": 0.20, "paper_in": 0.10}   # percent: what a fill is assumed to cost
STUCK = {"fall": -4.8, "extra_cost": 0.5}                            # a day that ends at its low this far down may be a lock
BUDGET = 10000.0
OPEN_MIN, CLOSE_MIN = 9 * 60 + 15, 15 * 60 + 30
HOURLY_RANGES = ("730d", "500d", "250d", "120d")                     # a recent listing has no 730 sessions
DAILY_PERIODS = (("daily bars, rougher", "2017-01-01", "2023-01-01"), ("daily bars, rougher", "2023-01-01", "2023-12-26"),
                 ("daily bars; hourly is the real test", "2023-12-26", "2025-12-01"),
                 ("daily bars; hourly is the real test", "2025-12-01", FROZEN))
MUHURAT = {"2017-10-19", "2018-11-07", "2019-10-27", "2020-11-14", "2021-11-04", "2022-10-24", "2023-11-12",
           "2024-11-01", "2025-10-21", "2026-11-08"}                 # one-hour evening sessions: never a trade day
PLAN, TICKET = "trader/intraday_plan.json", "trader/intraday_ticket.json"


# ---------------------------------------------------------------- charges

def charges(buy_value, sell_value):
    """Rupees for one intraday (MIS) round trip on NSE at Groww's published tariff: brokerage Rs 20 or
    0.1% an order, whichever is lower, minimum Rs 5; STT 0.025% on the sell; exchange 0.00297% and
    SEBI 0.0001% on both sides; stamp duty 0.003% on the buy; GST 18% on brokerage + exchange + SEBI."""
    brok = sum(max(5.0, min(20.0, 0.001 * v)) for v in (buy_value, sell_value))
    both = buy_value + sell_value
    exch, sebi = 0.0000297 * both, 0.000001 * both
    return brok + 0.00025 * sell_value + exch + sebi + 0.00003 * buy_value + 0.18 * (brok + exch + sebi)


def cost_pct(position):
    return 100.0 * charges(position, position) / position


# ---------------------------------------------------------------- data

def fetch(sym, rng, interval, events=False):
    path = "/v8/finance/chart/%s?range=%s&interval=%s%s" % (
        urllib.parse.quote(sw.yahoo_symbol(sym), safe=".-^"), rng, interval, "&events=div%2Csplits" if events else "")
    err = None
    for attempt in range(2):
        for host in sw.HOSTS:
            req = urllib.request.Request("https://%s.finance.yahoo.com%s" % (host, path),
                                         headers={"User-Agent": sw.UA, "Accept": "application/json"})
            try:
                with urllib.request.urlopen(req, timeout=25) as r:
                    return json.loads(r.read().decode("utf-8", "replace"))
            except urllib.error.HTTPError as e:
                err = "HTTP %d" % e.code
                if e.code in (404, 422):
                    raise SwingError("Yahoo has no %s chart for %s over %s (%s)" % (interval, sym, rng, err))
            except (urllib.error.URLError, OSError, ValueError) as e:
                err = str(e)
        time.sleep(2)
    raise SwingError("could not fetch %s (%s)" % (sym, err))


def raw_path(folder, interval, sym):
    return os.path.join(folder, interval, sym.replace("^", "_") + ".json.gz")


def load_raw(folder, interval, sym):
    p = raw_path(folder, interval, sym)
    if not os.path.isfile(p):
        return None
    with gzip.open(p, "rt", encoding="utf-8") as fh:
        return json.load(fh)


def save_raw(folder, interval, sym, doc):
    os.makedirs(os.path.join(folder, interval), exist_ok=True)
    with gzip.open(raw_path(folder, interval, sym), "wt", encoding="utf-8") as fh:
        json.dump(doc, fh)


def get_docs(syms, ranges, interval, offline=None, events=False, workers=4):
    """{symbol: raw Yahoo chart JSON}. ranges: one range, or several to try in turn. Failures are left out."""
    ranges = (ranges,) if isinstance(ranges, str) else ranges
    if offline:
        out = {}
        for s in syms:
            d = load_raw(offline, interval, s)
            if d is not None:
                out[s] = d
        return out

    def one(sym):
        for rng in ranges:
            try:
                return sym, fetch(sym, rng, interval, events)
            except SwingError:
                continue
        return sym, None
    with concurrent.futures.ThreadPoolExecutor(workers) as ex:
        return {s: d for s, d in ex.map(one, syms) if d is not None}


def symbols(a):
    if getattr(a, "offline", None):
        folder = os.path.join(a.offline, "1d")
        if not os.path.isdir(folder):
            raise SwingError("no saved daily bars at %s (run: intraday.py fetch --data %s)" % (folder, a.offline))
        return sorted(f[:-8] for f in os.listdir(folder) if f.endswith(".json.gz") and not f.startswith("_"))
    return sw.read_universe(a.universe)


def read_names(path):
    out = {}
    if path and os.path.isfile(path):
        with open(path, encoding="utf-8") as fh:
            for ln in fh:
                ln = ln.strip()
                if ln and not ln.startswith("#") and "|" in ln:
                    s, n = ln.split("|", 1)
                    out[s.strip().upper()] = n.strip()
    return out


def bars_of(doc, bar_min):
    """Yahoo intraday chart JSON -> {day: {slot: (open, high, low, close)}}; slot 0 is the 9:15 bar.
    Bars off the grid (a live partial hour, an evening session) and bars with a missing price are dropped."""
    try:
        r = doc["chart"]["result"][0]
        q = r["indicators"]["quote"][0]
    except (KeyError, IndexError, TypeError):
        return {}
    out = {}
    for i, ts in enumerate(r.get("timestamp") or []):
        row = [q[k][i] if i < len(q.get(k) or []) else None for k in ("open", "high", "low", "close")]
        if ts is None or None in row or min(row) <= 0:
            continue
        mod = ((int(ts) + sw.IST) % 86400) // 60
        if mod < OPEN_MIN or mod >= CLOSE_MIN or (mod - OPEN_MIN) % bar_min:
            continue
        out.setdefault(sw.day_of(ts), {})[(mod - OPEN_MIN) // bar_min] = tuple(float(x) for x in row)
    return out


def prev_close_of(doc):
    try:
        m = doc["chart"]["result"][0]["meta"]
    except (KeyError, IndexError, TypeError):
        return None
    return m.get("previousClose") or m.get("chartPreviousClose")


def mark_limit_days(S):
    """S["lim"][i] = 1 when session i ENDED at a 5% or 2% price limit: the close is the day's high (or low)
    and the move from the close before equals the band within a tick. S["limn"][i] counts them over the
    last RULE["guard_days"] sessions; S["limd"][i] is the date of the latest one."""
    c, h, l, n = S["c"], S["h"], S["l"], len(S["c"])
    lim = [0] * n
    for i in range(1, n):
        pc = c[i - 1]
        rc = (c[i] / pc - 1.0) * 100.0
        tol = 0.12 + 100.0 * sw.TICK / pc
        for band in (5.0, 2.0):
            if abs(abs(rc) - band) <= tol and ((rc > 0 and c[i] == h[i]) or (rc < 0 and c[i] == l[i])):
                lim[i] = 1
    S["lim"], S["limn"], S["limd"] = lim, [0] * n, [None] * n
    run, last, g = 0, None, RULE["guard_days"]
    for i in range(n):
        run += lim[i]
        if lim[i]:
            last = S["d"][i]
        if i >= g:
            run -= lim[i - g]
        S["limn"][i], S["limd"][i] = run, last
    return S


def day_bars(doc):
    """Intraday chart JSON -> {day: [open, high, low, last, volume]} built from that session's bars."""
    try:
        r = doc["chart"]["result"][0]
        q = r["indicators"]["quote"][0]
    except (KeyError, IndexError, TypeError):
        return {}
    out = {}
    for i, ts in enumerate(r.get("timestamp") or []):
        row = [q[k][i] if i < len(q.get(k) or []) else None for k in ("open", "high", "low", "close")]
        if ts is None or None in row or min(row) <= 0:
            continue
        mod = ((int(ts) + sw.IST) % 86400) // 60
        if mod < OPEN_MIN or mod >= CLOSE_MIN:
            continue
        v = float((q.get("volume") or [0] * (i + 1))[i] or 0)
        b = out.get(sw.day_of(ts))
        if b is None:
            out[sw.day_of(ts)] = [float(row[0]), float(row[1]), float(row[2]), float(row[3]), v]
        else:
            b[1], b[2], b[3], b[4] = max(b[1], row[1]), min(b[2], row[2]), float(row[3]), b[4] + v
    return out


def official_closes(doc, calendar):
    """The exchange's closing prices a 1-minute chart carries in its header: its own session's price (final
    once that session is over) and the close of the session before. -> {day: close}"""
    try:
        m = doc["chart"]["result"][0]["meta"]
        day = sw.day_of(m["regularMarketTime"])
    except (KeyError, IndexError, TypeError):
        return {}
    out = {}
    if m.get("regularMarketPrice"):
        out[day] = float(m["regularMarketPrice"])
    prev, before = m.get("previousClose") or m.get("chartPreviousClose"), [d for d in calendar if d < day]
    if prev and before:
        out[before[-1]] = float(prev)
    return out


def recent_sessions(series, upto, n=3):
    """The last n session dates up to `upto`, read off the charts themselves (a date most charts share)."""
    seen = {}
    for S in series.values():
        for d in S["d"][-(n + 3):]:
            seen[d] = seen.get(d, 0) + 1
    days = {d for d, k in seen.items() if k >= 0.1 * len(series) and d <= upto}
    days.add(upto)
    return sorted(days)[-n:]


def repair_recent(series, upto, offline=None):
    """Yahoo's daily chart often has NO bar for the latest session or two for a third of the stocks (it fills
    them in days later). Rebuild those bars from the hourly chart, with the exchange's own close where the
    1-minute chart's header has it. -> how many stocks were repaired. S["patched"] lists the rebuilt days."""
    cal = recent_sessions(series, upto)
    stale = [s for s, S in series.items() if S["d"] and S["d"][0] < cal[0] and any(d not in S["d"][-8:] for d in cal)]
    if not stale:
        return 0
    hdocs = get_docs(stale, "1mo", "1h", offline)
    mdocs = get_docs(stale, "1d", "1m", offline, workers=8)
    fixed = 0
    for sym in stale:
        S = series[sym]
        bars = day_bars(hdocs[sym]) if sym in hdocs else {}
        closes = official_closes(mdocs[sym], cal) if sym in mdocs else {}
        for d in cal:
            if d in S["d"][-8:] or d not in bars:
                continue
            o, h, l, c, v = bars[d]
            c = closes.get(d, c)
            k = len([x for x in S["d"] if x < d])
            for key, x in zip("ohlcv", (o, max(h, c), min(l, c), c, v)):
                S[key].insert(k, float(x))
            S["d"].insert(k, d)
            S.setdefault("patched", []).append(d)
        fixed += 1 if S.get("patched") else 0
    return fixed


def daily_series(docs, upto):
    """Raw daily series through `upto` (a date string): complete bars only, no indicators yet."""
    out = {}
    for sym, doc in docs.items():
        try:
            S = sw.series_from_chart(doc, sym, upto)
        except SwingError:
            continue
        if len(S["d"]) >= 2:
            out[sym] = S
    return out


def finish(series):
    for S in series.values():
        sw.prepare(S)
        mark_limit_days(S)
        S["ix"] = {d: i for i, d in enumerate(S["d"])}
    return series


def daily_data(docs, upto):
    """Prepared daily series through `upto`, with the limit-day marks."""
    return finish(daily_series(docs, upto))


# ---------------------------------------------------------------- the rule

def grade_a(S, i):
    """The picture trader-pick buys: above the 50-day average, up more than 20% over 63 sessions, RSI(2) < 15."""
    c = S["c"]
    return (i >= 63 and S["sma50"][i] is not None and S["rsi2"][i] is not None and c[i] > S["sma50"][i]
            and c[i] / c[i - 63] - 1.0 > 0.20 and S["rsi2"][i] < 15)


def uptrend_dip(S, i):
    """Wider than grade A (no 3-month rise needed). Only for the backtest's side views."""
    return S["sma50"][i] is not None and S["rsi2"][i] is not None and S["c"][i] > S["sma50"][i] and S["rsi2"][i] < 15


def liquid(S, i):
    return sw.tradable(S, i) and S["turn"][i] >= RULE["min_turnover"]


def on_watch(S, i, setup="A"):
    """Everything the evening before decides, at bar i's close."""
    shape = grade_a(S, i) if setup == "A" else uptrend_dip(S, i) if setup == "dip" else True
    return liquid(S, i) and shape and S["limn"][i] == 0


def in_zone(gap_pct):
    return -RULE["gap_floor"] < gap_pct <= -RULE["gap_top"]


def tick_up(x):
    return math.ceil(x / sw.TICK - 1e-9) * sw.TICK


def levels(close, first=None):
    """Prices for one stock: the zone from yesterday's close, and from the 9:15 price the limit and the stop."""
    out = {"top": sw.tick_down(close * (1 - RULE["gap_top"] / 100.0)),
           "floor": tick_up(close * (1 - RULE["gap_floor"] / 100.0)),
           "circuit": sw.tick_down(close * 0.92)}
    if first:
        out["limit"] = sw.tick_down(first * (1 + RULE["chase"] / 100.0))
        out["stop"] = sw.tick_down(first * (1 - RULE["stop"] / 100.0))
    return out


def market_before(M):
    """-> fn(day): did the NIFTY 50 close above its 200-day average on its last session BEFORE day? (None: no data)"""
    if not M:
        return lambda day: None
    ok, days = sw.market_ok(M), M["d"]

    def fn(day):
        lo, hi = 0, len(days)
        while lo < hi:                           # first index with days[k] >= day
            mid = (lo + hi) // 2
            if days[mid] < day:
                lo = mid + 1
            else:
                hi = mid
        if lo == 0 or M["sma200"][lo - 1] is None:
            return None
        return ok[days[lo - 1]]
    return fn


# ---------------------------------------------------------------- plan (the evening before)

def build_plan(a, now):
    last = sw.last_complete_day(now)
    upto = last.isoformat()
    syms = symbols(a)
    series = daily_series(get_docs(syms + ["^NSEI"], "2y", "1d", a.offline), upto)
    repaired = repair_recent(series, upto, a.offline)
    data = finish(series)
    names = read_names(a.universe)
    M = data.get("^NSEI")
    market, nifty = None, None
    if M and M["d"][-1] == upto and M["sma200"][-1] is not None and len(M["c"]) > 1:
        market = M["c"][-1] > M["sma200"][-1]
        nifty = {"close": M["c"][-1], "change": (M["c"][-1] / M["c"][-2] - 1) * 100.0}
    watch, thin, band, read = [], [], [], 0
    for sym, S in data.items():
        if sym.startswith("^"):
            continue
        i = len(S["d"]) - 1
        if S["d"][i] != upto:
            continue
        read += 1
        if not (sw.tradable(S, i) and grade_a(S, i)):
            continue
        c = S["c"][i]
        row = {"symbol": sym, "name": names.get(sym, ""), "close": c, "turnover": S["turn"][i],
               "gain_3m": (c / S["c"][i - 63] - 1) * 100.0, "rsi2": S["rsi2"][i], "day_change": (c / S["c"][i - 1] - 1) * 100.0}
        row.update(levels(c))
        if upto in S.get("patched", []):
            row["rebuilt"] = True
        if S["turn"][i] < RULE["min_turnover"]:
            thin.append(row)
        elif S["limn"][i]:
            row["limit_day"] = S["limd"][i]
            band.append(row)
        else:
            watch.append(row)
    for rows in (watch, thin, band):
        rows.sort(key=lambda r: -r["turnover"])
    return {"made": now.isoformat(sep=" ", timespec="minutes"), "signal_day": upto, "trade_day": sw.next_session(last).isoformat(),
            "market_ok": market, "nifty": nifty, "universe": len(syms), "read": read, "repaired": repaired,
            "watch": watch if market else [], "blocked_by_market": [] if market else watch, "thin": thin, "band": band}


def name_of(r):
    return r["symbol"].replace(".NS", "")


def mode_of(cfg):
    return "live" if str(cfg.get("intraday_mode", "paper")).lower() == "live" else "paper"


def budget_of(a, cfg):
    return float(getattr(a, "budget", None) or cfg.get("intraday_budget_inr") or BUDGET)


def banner(mode):
    return "LIVE: real orders, placed by you in Groww" if mode == "live" else "PAPER TRIAL: no real orders"


def plan_lines(p, mode, now):
    out = ["INTRADAY WATCH LIST for %s, from the close of %s   [%s]" % (wd(p["trade_day"]), wd(p["signal_day"]), banner(mode))]
    if p["trade_day"] == now.date().isoformat() and (now.hour, now.minute) >= (9, 15):
        out.append("This is TODAY's list (the session has started). For the next session ask again after 3:45 PM.")
    if p.get("repaired"):
        out.append("Yahoo's daily chart had no bar yet for %d stocks: rebuilt from their intraday bars." % p["repaired"])
    if p["read"] < 0.9 * p["universe"]:
        out.append("Only %d of %d charts reach %s: the list may be short. Ask again in a few minutes." % (
            p["read"], p["universe"], p["signal_day"]))
    if p["market_ok"] is None:
        out.append("NIFTY 50: no data, so the market filter could not be checked: NO INTRADAY TRADE.")
        return out
    n = p["nifty"]
    out.append("NIFTY 50: %s (%+.2f%%), %s its 200-day average: the rule is %s." % (
        "{:,.2f}".format(n["close"]), n["change"], "above" if p["market_ok"] else "UNDER", "on" if p["market_ok"] else "OFF"))
    if not p["market_ok"]:
        out.append("NO INTRADAY TRADE on %s. The bounce this rule buys was missing in weak markets in every test." % wd(p["trade_day"]))
        if p["blocked_by_market"]:
            out.append("(%d stock(s) had the shape: %s. Not watched.)" % (
                len(p["blocked_by_market"]), ", ".join(name_of(r) for r in p["blocked_by_market"][:8])))
        return out
    if not p["watch"]:
        out.append("No stock has the shape tonight: NO INTRADAY TRADE on %s. Nothing to do in the morning." % wd(p["trade_day"]))
    else:
        out.append("")
        out.append("%d stock(s) to watch at 9:15, most traded first. A stock counts only if its FIRST price is inside its zone:" % len(p["watch"]))
        out.append("  %-12s %10s   %-25s %11s %8s %7s   %s" % ("stock", "close", "zone at 9:15 (-4.5% to -2%)", "traded/day", "3 months", "RSI(2)", "lower circuit at or under"))
        for r in p["watch"]:
            out.append("  %-12s %10s   %-25s %11s %+7.0f%% %7.1f   %s" % (
                name_of(r) + ("*" if r.get("rebuilt") else ""), rupees(r["close"]), "%s to %s" % (rupees(r["floor"]), rupees(r["top"])),
                "₹%s cr" % "{:,.0f}".format(r["turnover"] / 1e7), r["gain_3m"], r["rsi2"], rupees(r["circuit"])))
        if any(r.get("rebuilt") for r in p["watch"]):
            out.append("  * close rebuilt from intraday bars; the 9:16 check uses the exchange's own previous close.")
    for rows, why in ((p["band"], "ended a session at a price limit in the last %d (can lock)" % RULE["guard_days"]),
                      (p["thin"], "trades under ₹25 crore a day")):
        if rows:
            out.append("Left out, %s: %s" % (why, ", ".join(
                name_of(r) + (" (%s)" % r["limit_day"] if r.get("limit_day") else "") for r in rows[:10])))
    if p["watch"]:
        out.append("")
        out.append("WHAT TO DO")
        out.append('  On %s at 9:16 AM send "intraday check". Not before 9:16, not after 9:30.' % wd(p["trade_day"]))
        out.append("  Most mornings none of them opens inside its zone and the answer is NO TRADE.")
        if mode == "paper":
            out.append("  Paper trial: you place nothing. The ticket is written down and scored after 3:10 PM.")
    if datetime.date.fromisoformat(p["trade_day"]).year not in sw.CALENDAR_YEARS:
        out.append("The NSE holiday list covers %s only: check nseindia.com that %s is a trading day." % (sw.CALENDAR_YEARS[0], p["trade_day"]))
    return out


def write_json(path, obj):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1)


def read_json(path):
    if not os.path.isfile(path):
        return None
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except ValueError:
        return None


def cmd_plan(a):
    now = sw.parse_now(a.now)
    cfg = sw.load_config(a.config)
    p = build_plan(a, now)
    if not a.no_write:
        write_json(a.plan, p)
    print(json.dumps(p, indent=1) if a.json else "\n".join(plan_lines(p, mode_of(cfg), now)))
    return 0


# ---------------------------------------------------------------- check (9:16 to 9:30)

def minute_of(now):
    return now.hour * 60 + now.minute - OPEN_MIN


def read_open(doc, day, upto_slot):
    """One stock's morning from 1-minute bars: (first price, last price, low so far), or None when it has
    not traded in the first minutes."""
    bars = {k: b for k, b in bars_of(doc, 1).get(day, {}).items() if k <= upto_slot}
    if not bars or min(bars) > 5:                # the first trade normally prints in the first seconds
        return None
    return bars[min(bars)][0], bars[max(bars)][3], min(b[2] for b in bars.values())


def base_close(w, prev):
    """Yesterday's close to measure the gap from: the exchange's figure on the 1-minute chart when it agrees
    with the evening list (within 0.3%, or 1% for a rebuilt close). None when it does not: an adjustment."""
    if not prev:
        return w["close"]
    if abs(prev / w["close"] - 1.0) > (0.01 if w.get("rebuilt") else 0.003):
        return None
    return float(prev)


def judge(w, first, last, low, prev):
    """-> (verdict, words, close used) for one watched stock at the check."""
    base = base_close(w, prev)
    if base is None:
        return "skip", "yesterday's close reads %s now, not %s: a dividend, split or bonus. Not a dip" % (rupees(prev), rupees(w["close"])), None
    gap = (first / base - 1.0) * 100.0
    if gap > -RULE["gap_top"]:
        return "no", "opened %+.2f%%: not 2%% lower" % gap, base
    if gap <= -RULE["gap_floor"]:
        return "no", "opened %+.2f%%: beyond 4.5%%, the lower-circuit and bad-news zone" % gap, base
    lv = levels(base, first)
    if low <= lv["stop"]:
        return "no", "in the zone (%+.2f%%) but it has already traded at the stop" % gap, base
    if last > lv["limit"]:
        return "no", "in the zone (%+.2f%%) but already %+.2f%% above its first price: do not chase" % (gap, (last / first - 1) * 100), base
    return "buy", "IN THE ZONE (%+.2f%%)" % gap, base


def make_ticket(w, first, last, budget, mode, now, base=None):
    w = dict(w, close=base or w["close"])
    lv = levels(w["close"], first)
    qty = int(budget // lv["limit"])
    paper = min(lv["limit"], last * (1 + SLIP["paper_in"] / 100.0))
    stop_fill = lv["stop"] * (1 - SLIP["stop"] / 100.0)
    worst_buy = lv["limit"]
    loss = qty * (worst_buy - stop_fill) + charges(qty * worst_buy, qty * stop_fill)
    return {"day": now.date().isoformat(), "checked_at": now.strftime("%H:%M"), "mode": mode, "symbol": w["symbol"],
            "name": w.get("name", ""), "close": w["close"], "first": first, "gap": (first / w["close"] - 1) * 100.0,
            "last": last, "limit": lv["limit"], "stop": lv["stop"], "circuit": lv["circuit"], "qty": qty,
            "paper_entry": paper, "loss_at_stop": loss}


def ticket_lines(t):
    paper = t["mode"] == "paper"
    s, q = t["symbol"].replace(".NS", ""), t["qty"]
    out = ["", "%s for %s%s" % ("PAPER TICKET (do NOT place it; it is scored after 3:10 PM)" if paper else "TICKET (you place it in Groww)",
                               s, " (%s)" % t["name"] if t["name"] else "")]
    out.append("  BUY    %d share%s, Intraday (MIS), LIMIT %s. Not filled by 9:30 AM: cancel, no trade." % (q, "" if q == 1 else "s", rupees(t["limit"])))
    out.append("  STOP   the moment it fills: stop-loss SELL %d, trigger %s (3%% under the 9:15 price of %s)." % (q, rupees(t["stop"]), rupees(t["first"])))
    out.append("  EXIT   by 3:10 PM: cancel the stop-loss order first, then sell all %d at market. Positions must show 0." % q)
    out.append("  RISK   at the stop about %s lost (%.1f%% of %s), charges included. A gap through the stop loses more." % (
        rupees(t["loss_at_stop"]), 100 * t["loss_at_stop"] / (q * t["limit"]), rupees(q * t["limit"])))
    out.append("  BEFORE IT COUNTS")
    out.append("    1. News check on %s now (SKILL.md): company news behind the fall = SKIP." % s)
    out.append('    2. In Groww the stock\'s "Lower circuit" must be %s or lower. Higher = narrow price band = SKIP.' % rupees(t["circuit"]))
    out.append("    3. Not also tonight's or yesterday's swing order. One stock, one trade.")
    if paper:
        out.append("  Paper entry recorded at %s (the price at %s plus %.1f%%)." % (rupees(t["paper_entry"]), t["checked_at"], SLIP["paper_in"]))
    return out


def has_action(sym, since_day, offline):
    """A dividend, split or bonus dated on or after since_day in Yahoo's daily chart -> its words, else None."""
    try:
        doc = load_raw(offline, "1d", sym) if offline else fetch(sym, "1mo", "1d", events=True)
    except SwingError:
        return None
    acts = sw.actions_from_chart(doc, since_day) if doc else []
    return acts[0] if acts else None


def cmd_check(a):
    now = sw.parse_now(a.now)
    cfg = sw.load_config(a.config)
    mode, budget, today = mode_of(cfg), budget_of(a, cfg), now.date().isoformat()
    head = "INTRADAY CHECK  %s %s IST   [%s]" % (wd(today), now.strftime("%H:%M"), banner(mode))
    if not sw.is_session(now.date()):
        print(head + "\nNSE is closed today: NO TRADE.")
        return 0
    if minute_of(now) < 0:
        print(head + "\nThe market opens at 9:15. Send this at 9:16.")
        return 0
    p = read_json(a.plan)
    if not p or p.get("trade_day") != today:
        print("No watch list for today on file: building it now (about 2 minutes).", file=sys.stderr)
        p = build_plan(a, now)
        if p["trade_day"] != today:
            raise SwingError("the daily bars do not reach yesterday's close yet; ask again in a minute")
        if not a.no_write:
            write_json(a.plan, p)
        now = sw.parse_now(a.now)
        head = "INTRADAY CHECK  %s %s IST   [%s]" % (wd(today), now.strftime("%H:%M"), banner(mode))
    out = [head]
    if not p["watch"]:
        why = "the NIFTY 50 is under its 200-day average" if p["market_ok"] is False else \
              "the market filter could not be checked" if p["market_ok"] is None else "no stock had the shape last night"
        print("\n".join(out + ["Nothing on today's watch list (%s): NO TRADE." % why]))
        return 0
    slot = minute_of(now)
    if slot < 1:
        print("\n".join(out + ["Too early: the first minute is still trading. Send this again at 9:16."]))
        return 0
    late = (now.hour, now.minute) > RULE["entry_until"]
    docs = get_docs([w["symbol"] for w in p["watch"]] + ["^NSEI"], "1d", "1m", a.offline, workers=8)
    n = read_open(docs["^NSEI"], today, slot) if "^NSEI" in docs else None
    npc = prev_close_of(docs.get("^NSEI"))
    if n and npc:
        out.append("NIFTY 50 opened %+.2f%%, now %+.2f%%." % ((n[0] / npc - 1) * 100, (n[1] / npc - 1) * 100))
    out.append("  %-12s %10s %10s %10s   %s" % ("stock", "yesterday", "9:15", "now", "verdict"))
    rows, pick = [], None
    for w in p["watch"]:
        m = read_open(docs[w["symbol"]], today, slot) if w["symbol"] in docs else None
        if m is None:
            rows.append({"symbol": w["symbol"], "verdict": "no", "why": "no price for today yet"})
            out.append("  %-12s %10s %10s %10s   no price for today yet" % (name_of(w), rupees(w["close"]), "-", "-"))
            continue
        first, last, low = m
        verdict, why, base = judge(w, first, last, low, prev_close_of(docs[w["symbol"]]))
        if verdict == "buy" and not late and pick is None:
            act = has_action(w["symbol"], p["signal_day"], a.offline)
            if act:
                verdict, why = "skip", "in the zone, but %s: the fall is the adjustment" % act
            elif int(budget // levels(base, first)["limit"]) < 1:
                verdict, why = "no", "in the zone, but one share costs more than %s" % rupees(budget)
            else:
                pick = make_ticket(w, first, last, budget, mode, now, base)
        rows.append({"symbol": w["symbol"], "first": first, "last": last, "low": low, "verdict": verdict, "why": why})
        out.append("  %-12s %10s %10s %10s   %s" % (name_of(w), rupees(w["close"]), rupees(first), rupees(last), why))
    if late:
        out.append("It is after 9:30: NO TRADE today. The test bought in the first minutes; an hour later the bounce was mostly gone.")
    elif pick is None:
        out.append("NO TRADE today. That is the usual answer: do not look for another stock.")
    else:
        out.append("PICK: %s, the most traded stock still inside its zone." % pick["symbol"].replace(".NS", ""))
        out += ticket_lines(pick)
        if not a.no_write:
            write_json(a.ticket, pick)
    print(json.dumps({"day": today, "mode": mode, "rows": rows, "ticket": pick}, indent=1) if a.json else "\n".join(out))
    return 0


# ---------------------------------------------------------------- result (after 3:10 PM)

def walk(bars, start, stop, exit_slot, paper=True):
    """Follow 1-minute bars from slot `start`: -> (kind, slot, price). kind: stop | time | open (not over yet).
    A paper stop fills SLIP["stop"] worse, or at the bar's open when it opened under the stop."""
    worse = 1 - SLIP["stop"] / 100.0 if paper else 1.0
    last = None
    for k in sorted(bars):
        if k < start:
            continue
        o, h, l, c = bars[k]
        if k >= exit_slot:
            return "time", k, o * ((1 - SLIP["out"] / 100.0) if paper else 1.0)
        if l <= stop:
            return "stop", k, min(stop, o) * worse if k > start else stop * worse
        last = (k, c)
    return ("open",) + (last if last else (start, None))


def clock(slot):
    m = OPEN_MIN + slot
    return "%d:%02d" % (m // 60, m % 60)


def cmd_result(a):
    now = sw.parse_now(a.now)
    t = read_json(a.ticket) or {}
    if a.symbol:
        sym = a.symbol.upper() if a.symbol.upper().endswith(".NS") else a.symbol.upper() + ".NS"
        if t.get("symbol") != sym or (a.day and t.get("day") != a.day):
            if not (a.buy and a.first):
                raise SwingError("no ticket on file for %s: give --first (its 9:15 price) and --buy (the buy price)" % sym)
            t = {"symbol": sym, "day": a.day or now.date().isoformat(), "checked_at": a.time or "09:17", "mode": "live",
                 "first": a.first, "qty": a.qty or 1, "stop": sw.tick_down(a.first * (1 - RULE["stop"] / 100.0)), "name": ""}
    if not t:
        raise SwingError("no ticket on file (%s): nothing to score. Use --symbol, --first and --buy to score one by hand" % a.ticket)
    day = t["day"]
    paper = t.get("mode") != "live" and not a.buy
    buy = a.buy or t.get("paper_entry")
    qty = a.qty or t.get("qty") or 1
    hh, mm = (int(x) for x in t["checked_at"].split(":"))
    start = hh * 60 + mm - OPEN_MIN
    docs = get_docs([t["symbol"]], "5d", "1m", a.offline)
    bars = bars_of(docs[t["symbol"]], 1).get(day, {}) if t["symbol"] in docs else {}
    if day == now.date().isoformat():
        bars = {k: b for k, b in bars.items() if k <= minute_of(now)}
    if not bars:
        raise SwingError("no 1-minute bars for %s on %s (Yahoo keeps them about a week)" % (t["symbol"], day))
    exit_slot = RULE["exit_by"][0] * 60 + RULE["exit_by"][1] - OPEN_MIN
    kind, slot, px = walk(bars, start, t["stop"], exit_slot, paper)
    s = t["symbol"].replace(".NS", "")
    out = ["INTRADAY RESULT  %s  %s   [%s]" % (wd(day), s, "paper" if paper else "your own prices")]
    out.append("  bought %d at %s (%s), stop %s" % (qty, rupees(buy), "paper, " + t["checked_at"] if paper else "your fill", rupees(t["stop"])))
    if a.sell:
        kind, px = "sold", a.sell
    if kind == "open":
        if px is None:
            out.append("  no bar after %s yet." % t["checked_at"])
        else:
            out.append("  STILL OPEN at %s: last %s (%+.2f%%). Sell by 3:10 PM whatever it shows." % (clock(slot), rupees(px), (px / buy - 1) * 100))
        print("\n".join(out))
        return 0
    net = qty * (px - buy) - charges(qty * buy, qty * px)
    words = {"stop": "STOP hit at %s" % clock(slot), "time": "sold at %s, the time exit" % clock(slot), "sold": "sold (your price)"}[kind]
    out.append("  %s at %s: %+.2f%% before charges" % (words, rupees(px), (px / buy - 1) * 100))
    out.append("  RESULT after %s of charges: %s (%+.2f%% of %s)" % (
        rupees(charges(qty * buy, qty * px)), rupees(net, signed=True), 100 * net / (qty * buy), rupees(qty * buy)))
    tail = [bars[k] for k in sorted(bars)[-5:]]
    if kind != "sold" and len(tail) == 5 and all(b[1] == b[2] for b in tail) and tail[-1][3] <= min(b[2] for b in bars.values()) * 1.0005 \
            and t.get("close") and (tail[-1][3] / t["close"] - 1) * 100 <= STUCK["fall"]:
        out.append("  WARNING: the price was frozen at the day's low at the end. That is what a lower circuit looks like:")
        out.append("  a real sell may not have been possible and the loss would be larger than shown.")
    if paper:
        out.append("  Paper only: a real fill at 9:16 can be worse than this. The record that counts is in \"intraday.py backtest\".")
    print("\n".join(out))
    return 0


# ---------------------------------------------------------------- backtest (hourly bars)

def scaled(S, H, normal):
    """Yahoo's hourly bars are sometimes on a different price scale from its daily bars (an unadjusted split).
    -> {day: g} for the days that can be used: g turns an hourly price into the daily scale (1 unless a split
    stretch). A day whose last hourly price and daily close disagree by 1.5% or more after that is left out."""
    days = [d for d in sorted(H) if d in S["ix"] and d in normal]
    if len(days) < 5:
        return {}
    f = [S["c"][S["ix"][d]] / H[d][max(H[d])][3] for d in days]
    out = {}
    for i, d in enumerate(days):
        med = statistics.median(f[max(0, i - 5):i + 6])
        if abs(f[i] / med - 1) < 0.015:
            out[d] = med if abs(med - 1) > 0.02 else 1.0
    return out


def price_at(bars, slot):
    """The price at the start of a slot: that bar's open, else the last close before it."""
    if slot in bars:
        return bars[slot][0]
    for k in range(slot - 1, -1, -1):
        if k in bars:
            return bars[k][3]
    return None


def one_trade(bars, slip_in=None):
    """The rule on one stock-day of hourly bars. -> (gross %, kind, slot)."""
    first = bars[0][0]
    entry = first * (1 + (SLIP["in"] if slip_in is None else slip_in) / 100.0)
    stop = first * (1 - RULE["stop"] / 100.0)
    for k in range(6):
        if k in bars and bars[k][2] <= stop:
            o = bars[k][0]
            fill = (o if k > 0 and o < stop else stop) * (1 - SLIP["stop"] / 100.0)
            return (fill / entry - 1) * 100.0, "stop", k
    return (price_at(bars, 6) * (1 - SLIP["out"] / 100.0) / entry - 1) * 100.0, "time", 6


def session_before(daily):
    """{day: the session before it}, read off the charts (a date at least a fifth of them share)."""
    seen = {}
    for sym, S in daily.items():
        if not sym.startswith("^"):
            for d in S["d"]:
                seen[d] = seen.get(d, 0) + 1
    cal = sorted(d for d, k in seen.items() if k >= 0.2 * len(daily))
    return {d: cal[i - 1] for i, d in enumerate(cal) if i}


def mark_picks(trades):
    by_day = {}
    for t in trades:
        by_day.setdefault(t["day"], []).append(t)
    for ts in by_day.values():
        best = max(ts, key=lambda t: t["turnover"])
        for t in ts:
            t["pick"], t["cands"] = t is best, len(ts)
    trades.sort(key=lambda t: (t["day"], -t["turnover"]))
    return trades


def run_daily(daily, setup="A", market=True, slip_in=None, position=BUDGET):
    """The same rule on DAILY bars, for the years before Yahoo's hourly bars start. The day's "open" is the
    9:00 auction print, not a price anyone could buy at, and the stop is judged from the day's low: rougher."""
    mk, cost, before = market_before(daily.get("^NSEI")), cost_pct(position), session_before(daily)
    slip = SLIP["in"] if slip_in is None else slip_in
    trades = []
    for sym, S in daily.items():
        if sym.startswith("^"):
            continue
        for j in range(1, len(S["d"])):
            d = S["d"][j]
            if S["d"][j - 1] != before.get(d) or not on_watch(S, j - 1, setup) or d in MUHURAT:
                continue
            if datetime.date.fromisoformat(d).weekday() > 4 or (market and not mk(d)):
                continue
            o, pc = S["o"][j], S["c"][j - 1]
            gap = (o / pc - 1) * 100.0
            if not in_zone(gap):
                continue
            entry, stop = o * (1 + slip / 100.0), o * (1 - RULE["stop"] / 100.0)
            hit = S["l"][j] <= stop
            out = stop * (1 - SLIP["stop"] / 100.0) if hit else S["c"][j] * (1 - SLIP["out"] / 100.0)
            gross = (out / entry - 1) * 100.0
            trades.append({"day": d, "symbol": sym, "close": pc, "first": o, "gap": gap, "kind": "stop" if hit else "time",
                           "slot": 0, "turnover": S["turn"][j - 1], "stuck": None, "hour_low": (S["l"][j] / o - 1) * 100.0,
                           "gross": gross, "net": gross - cost})
    return mark_picks(trades), sorted(d for d in before)


def run_backtest(daily, hourly, setup="A", market=True, slip_in=None, position=BUDGET):
    """Every candidate stock-day -> list of trades (dicts), with "pick" set on the one-a-day choice."""
    n_first = {}
    for H in hourly.values():
        for d, bars in H.items():
            if 0 in bars:
                n_first[d] = n_first.get(d, 0) + 1
    normal = {d for d, n in n_first.items() if n >= 0.6 * len(hourly) and datetime.date.fromisoformat(d).weekday() < 5}
    mk = market_before(daily.get("^NSEI"))
    cost = cost_pct(position)
    before = session_before(daily)
    trades = []
    for sym, H in hourly.items():
        S = daily.get(sym)
        if S is None or sym.startswith("^"):
            continue
        g = scaled(S, H, normal)
        hdays = sorted(H)
        for d, gd in g.items():
            j = S["ix"][d]
            bars = H[d]
            if j < 1 or 0 not in bars or S["d"][j - 1] != before.get(d) or not on_watch(S, j - 1, setup):
                continue
            if market and not mk(d):
                continue
            pc = S["c"][j - 1] / gd
            gap = (bars[0][0] / pc - 1) * 100.0
            if not in_zone(gap):
                continue
            gross, kind, slot = one_trade(bars, slip_in)
            t = {"day": d, "symbol": sym, "close": pc, "first": bars[0][0], "gap": gap, "kind": kind, "slot": slot,
                 "turnover": S["turn"][j - 1], "stuck": None, "hour_low": (bars[0][2] / bars[0][0] - 1) * 100.0}
            if S["c"][j] <= S["l"][j] * 1.0005 and (S["c"][j] / S["c"][j - 1] - 1) * 100.0 <= STUCK["fall"]:
                k = hdays.index(d) + 1                      # possible lock: sell at the next free first price
                while k < len(hdays):
                    b, prev = H[hdays[k]], H[hdays[k - 1]]
                    if 0 in b and not (b[0][1] == b[0][2] and b[0][0] < prev[max(prev)][3] * 0.96):
                        break
                    k += 1
                if k < len(hdays):
                    d2 = hdays[k]
                    px = H[d2][0][0] * g.get(d2, gd) / gd
                    entry = bars[0][0] * (1 + (SLIP["in"] if slip_in is None else slip_in) / 100.0)
                    gross = (px * (1 - SLIP["out"] / 100.0) / entry - 1) * 100.0 - STUCK["extra_cost"]
                    t["stuck"], t["kind"] = d2, "stuck"
            t["gross"], t["net"] = gross, gross - cost
            trades.append(t)
    return mark_picks(trades), sorted(normal)


def summary(ts):
    x = [t["net"] for t in ts]
    if not x:
        return None
    w = [v for v in x if v > 0]
    return {"n": len(x), "win": 100.0 * len(w) / len(x), "wins": len(w), "avg": sum(x) / len(x), "med": statistics.median(x),
            "worst": min(x), "best": max(x), "total": sum(x), "stops": len([t for t in ts if t["kind"] == "stop"]),
            "stuck": len([t for t in ts if t["kind"] == "stuck"])}


def summary_line(name, s, position=BUDGET):
    if not s:
        return "  %-44s no trades" % name
    win = "%d of %d" % (s["wins"], s["n"]) if s["n"] < 10 else "%.0f%%" % s["win"]
    return "  %-44s %4d   %7s   %+6.2f%%  %+6.2f%%  %+6.1f%%  %+6.1f%%   %s" % (
        name, s["n"], win, s["avg"], s["med"], s["worst"], s["best"], rupees(s["total"] / 100.0 * position, signed=True))


def cmd_backtest(a):
    now = sw.parse_now(a.now)
    upto = sw.last_complete_day(now).isoformat()
    syms = symbols(a)
    if not a.offline:
        print("Downloading daily and hourly bars for %d stocks from Yahoo (a few minutes)..." % len(syms), file=sys.stderr)
    daily = daily_data(get_docs(syms + ["^NSEI"], "10y", "1d", a.offline), upto)
    setup, pos = a.setup, a.position
    if a.daily:
        trades, days = run_daily(daily, setup, not a.no_market_filter, a.slip, pos)
        days = [d for d in days if d >= DAILY_PERIODS[0][1]] or days
        periods, n_stocks = DAILY_PERIODS, len(daily) - (1 if "^NSEI" in daily else 0)
        print("THE INTRADAY RULE ON DAILY BARS (rougher: the open is the auction print)  %s to %s, %d stocks" % (days[0], days[-1], n_stocks))
    else:
        hourly = {}
        for s, doc in get_docs(syms, HOURLY_RANGES, "1h", a.offline).items():
            H = {d: b for d, b in bars_of(doc, 60).items() if d <= upto}
            if H:
                hourly[s] = H
        if not hourly:
            raise SwingError("no hourly bars to test on")
        trades, days = run_backtest(daily, hourly, setup, not a.no_market_filter, a.slip, pos)
        periods = PERIODS
        print("THE INTRADAY RULE ON HOURLY BARS  %s to %s, %d sessions, %d stocks" % (days[0], days[-1], len(days), len(hourly)))
    chosen = trades if a.all else [t for t in trades if t["pick"]]
    print("%s, %s, market filter %s. %s position: charges %.3f%% a round trip, taken off below." % (
        {"A": "grade A", "dip": "uptrend dip (wider than the rule)", "any": "any liquid stock (no setup)"}[setup],
        "every candidate" if a.all else "one trade a day", "OFF" if a.no_market_filter else "on", rupees(pos), cost_pct(pos)))
    print("  %-44s %6s %9s %8s %8s %7s %7s   %s" % ("", "trades", "in profit", "average", "median", "worst", "best", "total on " + rupees(pos)))
    for name, lo, hi in periods:
        part = [t for t in chosen if lo <= t["day"] < hi]
        first = max(lo, days[0]) if lo > "0000-00-00" else days[0]
        last = min(hi, "%s" % (datetime.date.fromisoformat(days[-1]) + datetime.timedelta(days=1)))
        if first >= last:
            print("  %-44s no sessions yet" % ("%s (%s)" % (name, "from " + lo)))
            continue
        label = "%s to %s (%s)" % (first, (datetime.date.fromisoformat(last) - datetime.timedelta(days=1)).isoformat(), name)
        print(summary_line(label, summary(part), pos))
    if a.daily:
        if a.list:
            list_trades(chosen, a.since, pos, daily=True)
        return 0
    fwd = summary([t for t in chosen if t["day"] >= FROZEN])
    n = fwd["n"] if fwd else 0
    ready = bool(fwd) and n >= GO_LIVE["trades"] and fwd["win"] >= GO_LIVE["win_pct"] and fwd["total"] > 0
    print("")
    print("GO LIVE? %s. Since %s: %d trade(s)%s. Real money needs %d or more, at least half in profit, and a total above zero." % (
        "The record qualifies" if ready else "NO, stay on paper", FROZEN, n,
        ", %d in profit, total %+.1f%%" % (fwd["wins"], fwd["total"]) if fwd else "", GO_LIVE["trades"]))
    stuck = [t for t in chosen if t["kind"] == "stuck"]
    if stuck:
        print("%d trade(s) ended a day at a possible lower circuit and are scored at the next free price." % len(stuck))
    if a.list:
        list_trades(chosen, a.since, pos)
    return 0


def list_trades(chosen, since, pos, daily=False):
    print("")
    print("  %-10s %-12s %10s %10s %7s %9s  %-15s %8s %8s  %s" % (
        "day", "stock", "close", "open" if daily else "9:15", "gap", "day low" if daily else "hour low", "exit", "net", "rupees", "candidates"))
    for t in chosen:
        if since and t["day"] < since:
            continue
        ex = ("STOP" if daily else "STOP at %s" % clock(60 * t["slot"])) if t["kind"] == "stop" else \
            "stuck to %s" % t["stuck"] if t["kind"] == "stuck" else "close" if daily else "3:15 exit"
        print("  %-10s %-12s %10.2f %10.2f %+6.2f%% %+8.2f%%  %-15s %+7.2f%% %8s  %d" % (
            t["day"], t["symbol"].replace(".NS", ""), t["close"], t["first"], t["gap"], t["hour_low"], ex, t["net"],
            rupees(t["net"] / 100.0 * pos, signed=True), t["cands"]))


def cmd_fetch(a):
    syms = sw.read_universe(a.universe)
    if a.limit:
        syms = syms[:a.limit]
    ok = {"1d": 0, "1h": 0}
    for interval, ranges, names, events in (("1d", "10y", syms + ["^NSEI"], True), ("1h", HOURLY_RANGES, syms, False)):
        docs = get_docs(names, ranges, interval, events=events)
        for s, doc in docs.items():
            save_raw(a.data, interval, s, doc)
        ok[interval] = len(docs)
    print("Saved %d daily and %d hourly charts of %d stocks into %s." % (ok["1d"], ok["1h"], len(syms), a.data))
    return 0 if ok["1d"] and ok["1h"] else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description="Intraday gap-dip trial, one same-day trade or none (trader-intraday).")
    sub = ap.add_subparsers(dest="cmd")
    for name, hlp in (("plan", "after the close: the next session's watch list"),
                      ("check", "9:16 to 9:30 AM: the one ticket, or NO TRADE"),
                      ("result", "after 3:10 PM: how the ticket ended")):
        p = sub.add_parser(name, help=hlp)
        p.add_argument("--universe", default="trader/universe.txt")
        p.add_argument("--config", default="trader/config.json")
        p.add_argument("--budget", type=float, help="rupees for the one trade (default: intraday_budget_inr in the config, else 10000)")
        p.add_argument("--offline", metavar="DIR", help="saved bars (DIR/1d, DIR/1m) instead of Yahoo")
        p.add_argument("--now", help='pretend it is this IST time, e.g. "2026-12-10 09:17"')
        p.add_argument("--plan", default=PLAN)
        p.add_argument("--ticket", default=TICKET)
        p.add_argument("--no-write", action="store_true")
        p.add_argument("--json", action="store_true")
        if name == "result":
            p.add_argument("--symbol", help="score this stock instead of the ticket on file")
            p.add_argument("--day", help="YYYY-MM-DD (default: the ticket's day, else today)")
            p.add_argument("--time", help="HH:MM you bought at (default 09:17)")
            p.add_argument("--first", type=float, help="the stock's 9:15 price (sets the stop)")
            p.add_argument("--buy", type=float, help="your real buy price")
            p.add_argument("--sell", type=float, help="your real sell price")
            p.add_argument("--qty", type=int)
    p = sub.add_parser("backtest", help="the rule on Yahoo's hourly bars, about 3 years")
    p.add_argument("--universe", default="trader/universe.txt")
    p.add_argument("--offline", metavar="DIR", help="bars saved by: intraday.py fetch --data DIR")
    p.add_argument("--now", help="ignore bars after the last complete session at this IST time")
    p.add_argument("--list", action="store_true", help="print every trade")
    p.add_argument("--daily", action="store_true", help="the same rule on daily bars back to 2017 (rougher; see the docstring)")
    p.add_argument("--since", help="with --list: only trades from this date")
    p.add_argument("--all", action="store_true", help="every candidate, not one a day")
    p.add_argument("--setup", choices=["A", "dip", "any"], default="A", help="side views: dip = no 3-month rise needed, any = no setup")
    p.add_argument("--no-market-filter", action="store_true", help="side view: also trade under the NIFTY's 200-day average")
    p.add_argument("--slip", type=float, help="percent above the first price paid at the buy (default 0.15)")
    p.add_argument("--position", type=float, default=BUDGET, help="rupees a trade, for the charges (default 10000)")
    p = sub.add_parser("fetch", help="save daily (10 years) and hourly (730 sessions) bars for the backtest")
    p.add_argument("--universe", default="trader/universe.txt")
    p.add_argument("--data", required=True)
    p.add_argument("--limit", type=int)
    a = ap.parse_args(argv)
    try:
        fn = {"plan": cmd_plan, "check": cmd_check, "result": cmd_result, "backtest": cmd_backtest, "fetch": cmd_fetch}.get(a.cmd)
        if fn is None:
            ap.print_help()
            return 1
        return fn(a)
    except SwingError as e:
        print("intraday.py: %s" % e, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
