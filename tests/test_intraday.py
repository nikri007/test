"""trader-intraday: the charges, the lock guard, the evening list, the 9:16 check, the result and the
hourly backtest (offline: synthetic Yahoo charts written to a temporary folder)."""

import contextlib
import datetime
import io
import json
import os
import shutil
import tempfile
import unittest

from _load import ROOT, load

it = load("trader-intraday", "intraday")
sw = it.sw

SIGNAL, TRADE, AFTER = "2026-12-09", "2026-12-10", "2026-12-11"      # Wed, Thu, Fri: NSE sessions


def ts(day, hh=9, mm=15):
    d = datetime.datetime.fromisoformat(day) + datetime.timedelta(hours=hh, minutes=mm)
    return int((d - datetime.datetime(1970, 1, 1)).total_seconds()) - sw.IST


def chart(rows, meta=None, events=None):
    """rows of (timestamp, open, high, low, close, volume) -> Yahoo chart JSON. A None price is a missing bar."""
    q = {k: [r[i + 1] for r in rows] for i, k in enumerate(("open", "high", "low", "close", "volume"))}
    res = {"meta": meta or {}, "timestamp": [r[0] for r in rows], "indicators": {"quote": [q]}}
    if events:
        res["events"] = events
    return {"chart": {"result": [res], "error": None}}


def sessions(last, n):
    out, d = [], datetime.date.fromisoformat(last)
    while len(out) < n:
        if sw.is_session(d):
            out.append(d.isoformat())
        d -= datetime.timedelta(days=1)
    return out[::-1]


def strong(n=300, step=0.005, dip=(0.975, 0.975)):
    """Up half a percent a day, then a two-day dip: grade A on the last bar."""
    out, x = [], 100.0
    for _ in range(n):
        x *= 1 + step
        out.append(x)
    for f in dip:
        x *= f
        out.append(x)
    return out


def daily(closes, last=SIGNAL, vol=5e6, at_high=(), missing=(), events=None):
    """Daily chart ending on `last`: open = the close before, a 1% range around both.
    at_high: indexes whose high IS the close (a session that ended at a price limit); missing: null bars."""
    days, rows, prev = sessions(last, len(closes)), [], closes[0]
    for k, (d, c) in enumerate(zip(days, closes)):
        k_neg = k - len(closes)
        if k_neg in missing:
            rows.append((ts(d), None, None, None, None, None))
        else:
            rows.append((ts(d), prev, c if k_neg in at_high else max(prev, c) * 1.01, min(prev, c) * 0.99, c, vol))
        prev = c
    return chart(rows, events=events)


def minutes(day, bars, prev):
    """1-minute chart from 9:15: bars of (open, high, low, close)."""
    rows = [(ts(day) + 60 * k, o, h, l, c, 1000) for k, (o, h, l, c) in enumerate(bars)]
    return chart(rows, {"previousClose": prev, "chartPreviousClose": prev, "regularMarketTime": rows[-1][0],
                        "regularMarketPrice": rows[-1][4]})


def flat(p, n=3):
    return [(p, p * 1.001, p * 0.999, p)] * n


def hours(days_closes, trade=None):
    """Hourly chart: quiet sessions that end on each day's close; `trade` = (day, 7 bars) replaces one day."""
    rows, prev = [], None
    for d, c in days_closes:
        prev = c if prev is None else prev
        bars = trade[1] if trade and trade[0] == d else [(prev, max(prev, c), min(prev, c), prev)] * 6 + [(prev, max(prev, c), min(prev, c), c)]
        rows += [(ts(d) + 3600 * k, o, h, l, cl, 1000) for k, (o, h, l, cl) in enumerate(bars)]
        prev = c
    return chart(rows)


GOOD = strong()
CLOSE = GOOD[-1]                                   # the signal day's close of every "strong" stock
UP = [20000 * 1.0005 ** k for k in range(302)]     # an index above its 200-day average
DOWN = [20000 * 0.9995 ** k for k in range(302)]


def lock_closes():
    c = strong()
    return c[:-20] + [x * 1.05 / 1.005 for x in c[-20:]]          # one +5% session 20 bars back


class Case(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir, True)
        self.put("1d", "^NSEI", daily(UP))
        self.put("1d", "GOOD.NS", daily(GOOD))
        self.put("1d", "THIN.NS", daily(GOOD, vol=4e5))
        self.put("1d", "LOCK.NS", daily(lock_closes(), at_high=(-20,)))
        self.put("1d", "FLAT.NS", daily([100.0 + (k % 2) for k in range(302)]))

    def put(self, interval, sym, doc):
        it.save_raw(self.dir, interval, sym, doc)

    def run_cmd(self, cmd, *argv, now=None):
        paths = ["--offline", self.dir, "--universe", os.path.join(self.dir, "none.txt")]
        if cmd != "backtest":
            paths += ["--config", os.path.join(self.dir, "config.json"), "--plan", os.path.join(self.dir, "plan.json"),
                      "--ticket", os.path.join(self.dir, "ticket.json")]
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = it.main([cmd] + paths + (["--now", now] if now else []) + list(argv))
        return code, out.getvalue(), err.getvalue()

    def ticket_file(self):
        with open(os.path.join(self.dir, "ticket.json"), encoding="utf-8") as fh:
            return json.load(fh)

    def plan(self, now=SIGNAL + " 16:00"):
        code, out, _ = self.run_cmd("plan", "--json", now=now)
        self.assertEqual(code, 0)
        return json.loads(out)

    def check(self, bars, at="09:17", sym="GOOD.NS", prev=CLOSE, extra=()):
        self.put("1m", sym, minutes(TRADE, bars, prev))
        code, out, _ = self.run_cmd("check", "--json", *extra, now="%s %s" % (TRADE, at))
        self.assertEqual(code, 0)
        return json.loads(out)


class Charges(unittest.TestCase):
    def test_groww_intraday_round_trip(self):
        self.assertAlmostEqual(it.charges(10000, 10000), 27.12, places=2)      # Rs 20 + STT 2.50 + ... + GST
        self.assertAlmostEqual(it.cost_pct(10000), 0.271, places=3)
        self.assertAlmostEqual(it.cost_pct(2500), 0.507, places=3)             # the Rs 5 minimum an order bites
        self.assertAlmostEqual(it.cost_pct(100000), 0.082, places=3)           # the Rs 20 cap an order
        self.assertAlmostEqual(it.cost_pct(20000), it.cost_pct(10000), places=6)   # 0.1% an order up to Rs 20,000


class LockGuard(unittest.TestCase):
    def series(self, moves, at_high=(), at_low=()):
        S = {"symbol": "T.NS", "d": [], "o": [], "h": [], "l": [], "c": [], "v": []}
        c = 200.0
        for k, m in enumerate([0.0] + list(moves)):
            prev, c = c, round(c * (1 + m / 100.0), 2)
            S["d"].append((datetime.date(2026, 1, 1) + datetime.timedelta(days=k)).isoformat())
            S["o"].append(prev)
            S["h"].append(c if k in at_high else max(prev, c) + 1)
            S["l"].append(c if k in at_low else min(prev, c) - 1)
            S["c"].append(c)
            S["v"].append(1e6)
        return it.mark_limit_days(S)

    def test_a_session_that_ends_at_the_band_is_marked(self):
        S = self.series([5.0, 5.0, -5.0, -5.0, 2.0, 4.0, 5.0], at_high=(1, 5, 6), at_low=(3,))
        #               up 5% at high | up 5% not at high | down 5% at low | down 5% not at low | 2% at high | 4% at high
        self.assertEqual(S["lim"], [0, 1, 0, 1, 0, 1, 0, 0])

    def test_the_mark_lasts_sixty_sessions(self):
        S = self.series([5.0] + [0.1] * 70, at_high=(1,))
        self.assertEqual((S["limn"][1], S["limn"][60], S["limn"][61]), (1, 1, 0))
        self.assertEqual(S["limd"][60], "2026-01-02")


class Plan(Case):
    def test_the_evening_list_keeps_only_the_safe_grade_a_stock(self):
        p = self.plan()
        self.assertEqual((p["signal_day"], p["trade_day"], p["market_ok"]), (SIGNAL, TRADE, True))
        self.assertEqual([r["symbol"] for r in p["watch"]], ["GOOD.NS"])
        self.assertEqual([r["symbol"] for r in p["thin"]], ["THIN.NS"])
        self.assertEqual([r["symbol"] for r in p["band"]], ["LOCK.NS"])
        r = p["watch"][0]
        self.assertAlmostEqual(r["close"], CLOSE)
        self.assertAlmostEqual(r["top"], sw.tick_down(CLOSE * 0.98))
        self.assertAlmostEqual(r["floor"], it.tick_up(CLOSE * 0.955))
        self.assertAlmostEqual(r["circuit"], sw.tick_down(CLOSE * 0.92))
        self.assertGreater(r["gain_3m"], 20)
        self.assertLess(r["rsi2"], 15)

    def test_the_text_says_what_to_do_and_that_it_is_paper(self):
        code, out, _ = self.run_cmd("plan", now=SIGNAL + " 16:00")
        self.assertIn("PAPER TRIAL: no real orders", out)
        self.assertIn('at 9:16 AM send "intraday check"', out)
        self.assertIn("Left out, ended a session at a price limit", out)
        self.assertIn("LOCK", out)

    def test_a_weak_market_means_no_list(self):
        self.put("1d", "^NSEI", daily(DOWN))
        p = self.plan()
        self.assertEqual((p["market_ok"], p["watch"]), (False, []))
        self.assertEqual([r["symbol"] for r in p["blocked_by_market"]], ["GOOD.NS"])
        self.assertIn("NO INTRADAY TRADE", self.run_cmd("plan", now=SIGNAL + " 16:00")[1])

    def test_no_index_means_no_trade(self):
        os.remove(it.raw_path(self.dir, "1d", "^NSEI"))
        self.assertIsNone(self.plan()["market_ok"])
        self.assertIn("could not be checked: NO INTRADAY TRADE", self.run_cmd("plan", now=SIGNAL + " 16:00")[1])

    def test_before_the_bar_is_final_the_list_is_for_today(self):
        p = self.plan(now=TRADE + " 13:00")            # mid-session: the last complete day is still the 9th
        self.assertEqual((p["signal_day"], p["trade_day"]), (SIGNAL, TRADE))
        self.assertIn("TODAY's list", self.run_cmd("plan", now=TRADE + " 13:00")[1])

    def test_a_missing_daily_bar_is_rebuilt_from_intraday_bars(self):
        self.put("1d", "GOOD.NS", daily(GOOD, missing=(-1,)))                  # Yahoo has no bar for the signal day
        self.assertEqual(self.plan()["watch"], [])                             # nothing to rebuild it from: left out
        days = sessions(SIGNAL, 3)
        self.put("1h", "GOOD.NS", hours(list(zip(days, [GOOD[-3], GOOD[-2], CLOSE * 0.99]))))   # last trade 1% off
        self.put("1m", "GOOD.NS", minutes(SIGNAL, flat(CLOSE * 0.99), GOOD[-2]))
        doc = it.load_raw(self.dir, "1m", "GOOD.NS")
        doc["chart"]["result"][0]["meta"]["regularMarketPrice"] = CLOSE        # the exchange's own close
        self.put("1m", "GOOD.NS", doc)
        p = self.plan()
        self.assertEqual(p["repaired"], 1)
        r = p["watch"][0]
        self.assertEqual((r["symbol"], r["rebuilt"]), ("GOOD.NS", True))
        self.assertAlmostEqual(r["close"], CLOSE)


class Check(Case):
    def setUp(self):
        super().setUp()
        self.plan()

    def test_a_first_price_inside_the_zone_gives_one_paper_ticket(self):
        first = round(CLOSE * 0.975, 2)
        t = self.check(flat(first))["ticket"]
        self.assertEqual((t["symbol"], t["mode"], t["day"], t["checked_at"]), ("GOOD.NS", "paper", TRADE, "09:17"))
        self.assertAlmostEqual(t["limit"], sw.tick_down(first * 1.005))
        self.assertAlmostEqual(t["stop"], sw.tick_down(first * 0.97))
        self.assertEqual(t["qty"], int(10000 // t["limit"]))
        self.assertAlmostEqual(t["paper_entry"], first * 1.001)
        self.assertTrue(3.0 < 100 * t["loss_at_stop"] / (t["qty"] * t["limit"]) < 4.2)
        self.assertEqual(self.ticket_file()["symbol"], "GOOD.NS")
        text = self.run_cmd("check", now=TRADE + " 09:17")[1]
        for words in ("PAPER TICKET (do NOT place it", "Intraday (MIS), LIMIT", "cancel the stop-loss order first",
                      '"Lower circuit" must be', "News check"):
            self.assertIn(words, text)

    def test_live_mode_and_the_budget_come_from_the_config(self):
        with open(os.path.join(self.dir, "config.json"), "w") as fh:
            json.dump({"intraday_mode": "live", "intraday_budget_inr": 5000}, fh)
        first = round(CLOSE * 0.975, 2)
        t = self.check(flat(first))["ticket"]
        self.assertEqual((t["mode"], t["qty"]), ("live", int(5000 // sw.tick_down(first * 1.005))))
        self.assertIn("TICKET (you place it in Groww)", self.run_cmd("check", now=TRADE + " 09:17")[1])

    def test_outside_the_zone_is_no_trade(self):
        for mult, words in ((0.99, "not 2% lower"), (0.9801, "not 2% lower"), (0.955, "beyond 4.5%"), (0.93, "beyond 4.5%")):
            r = self.check(flat(round(CLOSE * mult, 2)))
            self.assertIsNone(r["ticket"], mult)
            self.assertIn(words, r["rows"][0]["why"])
        self.assertIn("NO TRADE today", self.run_cmd("check", now=TRADE + " 09:17")[1])

    def test_the_clock_is_part_of_the_rule(self):
        first = round(CLOSE * 0.975, 2)
        self.put("1m", "GOOD.NS", minutes(TRADE, flat(first, 40), CLOSE))
        self.assertIn("opens at 9:15", self.run_cmd("check", now=TRADE + " 09:10")[1])
        self.assertIn("Too early", self.run_cmd("check", now=TRADE + " 09:15")[1])
        self.assertIn("PAPER TICKET", self.run_cmd("check", now=TRADE + " 09:16")[1])
        self.assertIn("PAPER TICKET", self.run_cmd("check", now=TRADE + " 09:30")[1])
        late = self.run_cmd("check", now=TRADE + " 09:31")[1]
        self.assertIn("after 9:30: NO TRADE", late)
        self.assertNotIn("TICKET (", late)
        self.assertIn("NSE is closed today", self.run_cmd("check", now="2026-12-12 09:17")[1])     # a Saturday

    def test_no_chasing_and_no_buying_at_the_stop(self):
        first = round(CLOSE * 0.97, 2)
        up = [(first, first * 1.01, first, first * 1.01), (first * 1.01, first * 1.01, first * 1.008, first * 1.008)]
        r = self.check(up, at="09:16")
        self.assertIsNone(r["ticket"])
        self.assertIn("do not chase", r["rows"][0]["why"])
        down = [(first, first, first * 0.965, first * 0.99)] + flat(first * 0.99, 2)
        r = self.check(down)
        self.assertIsNone(r["ticket"])
        self.assertIn("already traded at the stop", r["rows"][0]["why"])

    def test_an_adjusted_close_or_an_ex_date_is_not_a_dip(self):
        first = round(CLOSE * 0.975, 2)
        r = self.check(flat(first), prev=CLOSE * 0.97)                 # the exchange's previous close moved overnight
        self.assertEqual((r["ticket"], r["rows"][0]["verdict"]), (None, "skip"))
        ev = {"dividends": {"1": {"amount": 12.0, "date": ts(TRADE)}}}
        self.put("1d", "GOOD.NS", daily(GOOD, events=ev))
        r = self.check(flat(first))
        self.assertEqual((r["ticket"], r["rows"][0]["verdict"]), (None, "skip"))
        self.assertIn("the fall is the adjustment", r["rows"][0]["why"])

    def test_the_most_traded_stock_in_the_zone_is_the_pick(self):
        self.put("1d", "BIG.NS", daily(GOOD, vol=9e6))
        self.plan()
        first = round(CLOSE * 0.975, 2)
        self.put("1m", "BIG.NS", minutes(TRADE, flat(first), CLOSE))
        r = self.check(flat(first))
        self.assertEqual(r["ticket"]["symbol"], "BIG.NS")
        self.assertEqual([x["verdict"] for x in r["rows"]], ["buy", "buy"])
        self.put("1m", "BIG.NS", minutes(TRADE, flat(round(CLOSE * 0.99, 2)), CLOSE))     # BIG did not gap: next in line
        self.assertEqual(self.check(flat(first))["ticket"]["symbol"], "GOOD.NS")

    def test_a_share_dearer_than_the_budget_is_no_trade(self):
        r = self.check(flat(round(CLOSE * 0.975, 2)), extra=("--budget", "300"))
        self.assertIsNone(r["ticket"])
        self.assertIn("one share costs more", r["rows"][0]["why"])

    def test_the_gap_is_measured_from_the_exchange_close(self):
        w = {"close": 100.0}
        self.assertEqual(it.base_close(w, None), 100.0)
        self.assertEqual(it.base_close(w, 100.2), 100.2)
        self.assertIsNone(it.base_close(w, 100.5))                     # 0.5% apart: adjusted overnight
        self.assertEqual(it.base_close(dict(w, rebuilt=True), 100.8), 100.8)   # a rebuilt close may be 1% off
        self.assertIsNone(it.base_close(dict(w, rebuilt=True), 101.5))


class Result(Case):
    def day(self, path):
        """A full session of 1-minute bars: path(k) is the close of minute k."""
        bars, prev = [], path(0)
        for k in range(375):
            c = path(k)
            bars.append((prev, max(prev, c), min(prev, c), c))
            prev = c
        return bars

    def ticket(self, first):
        self.plan()
        self.put("1m", "GOOD.NS", minutes(TRADE, flat(first), CLOSE))
        self.run_cmd("check", now=TRADE + " 09:17")
        return self.ticket_file()

    def test_the_time_exit_at_3_10(self):
        first = round(CLOSE * 0.975, 2)
        t = self.ticket(first)
        self.put("1m", "GOOD.NS", minutes(TRADE, self.day(lambda k: first * (1 + 0.02 * min(k, 300) / 300)), CLOSE))
        kind, slot, px = it.walk(it.bars_of(it.load_raw(self.dir, "1m", "GOOD.NS"), 1)[TRADE], 2, t["stop"], 355)
        self.assertEqual((kind, slot), ("time", 355))
        self.assertAlmostEqual(px, first * 1.02 * (1 - 0.0015))
        out = self.run_cmd("result", now=TRADE + " 15:20")[1]
        self.assertIn("sold at 15:10, the time exit", out)
        net = t["qty"] * (px - t["paper_entry"]) - it.charges(t["qty"] * t["paper_entry"], t["qty"] * px)
        self.assertIn(sw.rupees(net, signed=True), out)
        self.assertIn("STILL OPEN at 11:00", self.run_cmd("result", now=TRADE + " 11:00")[1])

    def test_the_stop(self):
        first = round(CLOSE * 0.975, 2)
        t = self.ticket(first)
        self.put("1m", "GOOD.NS", minutes(TRADE, self.day(lambda k: first * (1 - 0.05 * min(k, 100) / 100)), CLOSE))
        bars = it.bars_of(it.load_raw(self.dir, "1m", "GOOD.NS"), 1)[TRADE]
        kind, slot, px = it.walk(bars, 2, t["stop"], 355)
        self.assertEqual(kind, "stop")
        self.assertLessEqual(px, t["stop"] * (1 - 0.002) + 1e-9)       # 0.2% worse, or the bar's open if lower
        self.assertGreater(px, t["stop"] * 0.99)
        out = self.run_cmd("result", now=TRADE + " 15:20")[1]
        self.assertIn("STOP hit at", out)
        self.assertIn("RESULT after", out)
        self.assertIn("-₹", out)

    def test_your_own_prices_replace_the_paper_ones(self):
        first = round(CLOSE * 0.975, 2)
        self.put("1m", "GOOD.NS", minutes(TRADE, self.day(lambda k: first), CLOSE))
        out = self.run_cmd("result", "--symbol", "GOOD", "--day", TRADE, "--first", str(first), "--buy", "400", "--sell", "410",
                           "--qty", "20", now=TRADE + " 15:20")[1]
        self.assertIn("your own prices", out)
        self.assertIn(sw.rupees(20 * 10 - it.charges(8000, 8200), signed=True), out)

    def test_no_ticket_is_said_plainly(self):
        code, out, err = self.run_cmd("result", now=TRADE + " 15:20")
        self.assertEqual(code, 1)
        self.assertIn("no ticket on file", err)


class Backtest(Case):
    """Eight sessions of hourly bars ending the day after the trade day; GOOD opens 2.5% down on the trade day."""

    def build(self, bars, close, market=UP, after=None, scale=1.0):
        days = sessions(AFTER, 8)
        after = close if after is None else after
        for sym, vol in (("GOOD.NS", 5e6), ("THIN.NS", 4e5)):
            self.put("1d", sym, daily(GOOD + [close, after], last=AFTER, vol=vol))
        self.put("1d", "LOCK.NS", daily(lock_closes() + [close * 1.05 / 1.005] * 2, last=AFTER, at_high=(-22,)))
        self.put("1d", "FLAT.NS", daily([100.0 + (k % 2) for k in range(304)], last=AFTER))
        self.put("1d", "^NSEI", daily(market + market[-1:] * 2, last=AFTER))
        closes = dict(zip(days, (GOOD + [close, after])[-8:]))
        s = scale
        for sym in ("GOOD.NS", "THIN.NS", "LOCK.NS"):
            k = 1.05 / 1.005 if sym == "LOCK.NS" else 1.0
            self.put("1h", sym, hours([(d, c * k * s) for d, c in closes.items()],
                                      trade=(TRADE, [tuple(x * k * s for x in b) for b in bars])))
        self.put("1h", "FLAT.NS", hours([(d, 100.0) for d in days]))
        docs = {x: it.load_raw(self.dir, "1d", x) for x in ("GOOD.NS", "THIN.NS", "LOCK.NS", "FLAT.NS", "^NSEI")}
        dd = it.daily_data(docs, AFTER)
        hh = {x: it.bars_of(it.load_raw(self.dir, "1h", x), 60) for x in docs if x != "^NSEI"}
        return dd, hh

    def day_bars(self, first, low1=None, end=1.02):
        b = [(first, first * 1.002, first * 0.996, first * 1.001)]
        for k in range(1, 6):
            p = first * (1 + (end - 1) * k / 6)
            b.append((p, p * 1.002, (low1 if low1 and k == 1 else p * 0.998), p))
        b.append((first * end, first * end * 1.001, first * end * 0.999, first * end))
        return b

    def test_one_trade_bought_at_the_first_price_and_sold_at_3_15(self):
        first = CLOSE * 0.975
        dd, hh = self.build(self.day_bars(first), first * 1.02)
        trades, days = it.run_backtest(dd, hh)
        self.assertEqual([(t["symbol"], t["day"], t["kind"], t["pick"]) for t in trades], [("GOOD.NS", TRADE, "time", True)])
        gross = (first * 1.02 * 0.9985 / (first * 1.0015) - 1) * 100
        self.assertAlmostEqual(trades[0]["gross"], gross)
        self.assertAlmostEqual(trades[0]["net"], gross - it.cost_pct(10000))
        self.assertAlmostEqual(trades[0]["gap"], -2.5)
        self.assertEqual(len(days), 8)

    def test_the_stop_and_a_dearer_buy(self):
        first = CLOSE * 0.975
        dd, hh = self.build(self.day_bars(first, low1=first * 0.96), first * 1.02)
        t = it.run_backtest(dd, hh, slip_in=0.5)[0][0]
        self.assertEqual((t["kind"], t["slot"]), ("stop", 1))
        self.assertAlmostEqual(t["gross"], (first * 0.97 * 0.998 / (first * 1.005) - 1) * 100)

    def test_the_market_filter_and_the_side_views(self):
        first = CLOSE * 0.975
        dd, hh = self.build(self.day_bars(first), first * 1.02, market=DOWN)
        self.assertEqual(it.run_backtest(dd, hh)[0], [])
        self.assertEqual(len(it.run_backtest(dd, hh, market=False)[0]), 1)
        self.assertEqual(sorted(t["symbol"] for t in it.run_backtest(dd, hh, setup="any", market=False)[0]), ["GOOD.NS"])

    def test_hourly_bars_on_another_price_scale_are_rescaled(self):
        first = CLOSE * 0.975
        dd, hh = self.build(self.day_bars(first), first * 1.02, scale=2.0)      # an unadjusted 1:2 split in the hourly bars
        t = it.run_backtest(dd, hh)[0][0]
        self.assertAlmostEqual(t["gap"], -2.5)
        self.assertAlmostEqual(t["first"], first * 2)

    def test_a_day_that_ends_at_a_lower_limit_is_carried_to_the_next_free_price(self):
        first, close = CLOSE * 0.975, CLOSE * 0.95                              # down 5% and the close IS the low
        bars = self.day_bars(first, end=close / first)
        bars[-1] = (bars[-1][0], bars[-1][0], close, close)
        dd, hh = self.build(bars, close, after=close * 0.97)
        S = dd["GOOD.NS"]
        S["l"][S["ix"][TRADE]] = close
        t = it.run_backtest(dd, hh)[0][0]
        self.assertEqual((t["kind"], t["stuck"]), ("stuck", AFTER))
        self.assertAlmostEqual(t["gross"], (close * 0.9985 / (first * 1.0015) - 1) * 100 - 0.5)   # the next day opens at this close

    def test_the_report_keeps_score_since_the_rule_was_fixed(self):
        first = CLOSE * 0.975
        self.build(self.day_bars(first), first * 1.02)
        code, out, _ = self.run_cmd("backtest", "--list", now=AFTER + " 16:00")
        self.assertEqual(code, 0)
        self.assertIn("GO LIVE? NO, stay on paper. Since 2026-12-09: 1 trade(s), 1 in profit", out)
        self.assertIn("since the rule was fixed", out)
        self.assertIn("GOOD", out)
        self.assertIn("3:15 exit", out)


class Bars(unittest.TestCase):
    def test_only_whole_bars_on_the_grid_count(self):
        rows = [(ts(TRADE), 10, 11, 9, 10.5, 5), (ts(TRADE, 10, 15), 10.5, 12, 10, 11, 5),
                (ts(TRADE, 10, 47), 11, 11, 11, 11, 5),              # a live, unfinished hour
                (ts(TRADE, 11, 15), None, None, None, None, None),   # a missing bar
                (ts(TRADE, 18, 15), 11, 11, 11, 11, 5)]              # an evening session
        b = it.bars_of(chart(rows), 60)
        self.assertEqual(sorted(b[TRADE]), [0, 1])
        self.assertEqual(b[TRADE][1], (10.5, 12.0, 10.0, 11.0))
        self.assertEqual(it.day_bars(chart(rows))[TRADE], [10.0, 12.0, 9.0, 11.0, 15.0])
        self.assertEqual(it.bars_of({"chart": {"result": None}}, 60), {})

    def test_the_header_closes(self):
        doc = minutes(TRADE, flat(98.0), 100.0)
        self.assertEqual(it.official_closes(doc, [SIGNAL, TRADE]), {TRADE: 98.0, SIGNAL: 100.0})
        self.assertEqual(it.prev_close_of(doc), 100.0)


class Docs(unittest.TestCase):
    def test_the_skill_page_states_the_rule_and_the_verdict(self):
        with open(os.path.join(ROOT, "trader-intraday", "SKILL.md"), encoding="utf-8") as fh:
            text = fh.read()
        low = " ".join(text.lower().split())
        self.assertTrue(text.startswith("---\nname: trader-intraday\n"))
        for words in ("2% to 4.5%", "9:16", "9:30", "3:10 pm", "3% under", "paper", "not financial advice",
                      "nothing here places an order", "no trade", "lower circuit", "not proven"):
            self.assertIn(words, low)
        r = it.RULE
        self.assertEqual((r["gap_top"], r["gap_floor"], r["stop"], r["chase"], r["entry_from"], r["entry_until"], r["exit_by"]),
                         (2.0, 4.5, 3.0, 0.5, (9, 16), (9, 30), (15, 10)))
        self.assertEqual(it.FROZEN, "2026-12-09")


if __name__ == "__main__":
    unittest.main()
