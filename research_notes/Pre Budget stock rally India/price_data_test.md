# Pre-Budget rally in Indian stocks: test on 10 years of local daily prices (495 NIFTY 500 stocks, NIFTY 50)

All figures are computed from the local price cache (bars 25 Nov 2016 to 23 Nov 2026) and a fresh Yahoo pull at about 11:20 IST on 9 Dec 2026. No web search was used. Returns are close-to-close price returns in %, without dividends. "Net" means after the assumed 0.33% round-trip cost. Nothing here is a recommendation, and every ranking is in-sample unless it is labelled a test.

## 1. Budget dates, windows and method used

### Takeaway
The 10 February Budgets (2017 to 2026) and the two July post-election Budgets are all on the dates given in the brief; two Budget days (Sat 1 Feb 2020, Sun 1 Feb 2026) have no bar in the Yahoo data, so "sell at the Budget-day close" uses the next session for those two years. The main window is 34 to 38 sessions long (median 36).

### Cited Findings
- Budget dates, from the researcher's own knowledge and matching the brief: 1 Feb 2017 (Wed), 1 Feb 2018 (Thu), 1 Feb 2019 (Fri, interim), 1 Feb 2020 (Sat, special session), 1 Feb 2021 (Mon), 1 Feb 2022 (Tue), 1 Feb 2023 (Wed), 1 Feb 2024 (Thu, interim), 1 Feb 2025 (Sat, special session), 1 Feb 2026 (Sun, special session); post-election full Budgets 5 Jul 2019 (Fri) and 23 Jul 2024 (Tue). 1 Feb 2027 is a Monday. Confidence is high for all dates; the least certain item is the Sunday 1 Feb 2026 special session, because the cache has no bar for it. Cross-check against the cache calendar: a NIFTY bar exists on every one of these dates except 2020-02-01 and 2026-02-01; 2025-02-01 (Saturday) is present for 457 stocks — [explore.py / flags.py on the price cache][S0]
- Window dates actually used (entry = close of first session on or after 9 Dec; exit = close of last session before the Budget; "+5" = fifth session after Budget day) — [out_main.txt, section A][S1]

| Budget | Entry | Last pre-Budget session | Sessions held | Budget-day bar used | +5 session |
|---|---|---|---|---|---|
| 2017 | 2016-12-09 | 2017-01-31 | 36 | 2017-02-01 | 2017-02-08 |
| 2018 | 2017-12-11 | 2018-01-31 | 34 | 2018-02-01 | 2018-02-08 |
| 2019 | 2018-12-10 | 2019-01-31 | 36 | 2019-02-01 | 2019-02-08 |
| 2020 | 2019-12-09 | 2020-01-31 | 38 | none in data; 2020-02-03 used | 2020-02-07 |
| 2021 | 2020-12-09 | 2021-01-29 | 35 | 2021-02-01 | 2021-02-08 |
| 2022 | 2021-12-09 | 2022-01-31 | 36 | 2022-02-01 | 2022-02-08 |
| 2023 | 2022-12-09 | 2023-01-31 | 36 | 2023-02-01 | 2023-02-08 |
| 2024 | 2023-12-11 | 2024-01-31 | 34 | 2024-02-01 | 2024-02-08 |
| 2025 | 2024-12-09 | 2025-01-31 | 38 | 2025-02-01 | 2025-02-07 |
| 2026 | 2025-12-09 | 2026-01-30 | 35 | none in data; 2026-02-02 used | 2026-02-06 |

- Universe: 495 stocks (the NSE list has 501 rows; 6 have no price file: BAGMANE, BIRET, EMBASSY, HFCL, STLTECH and a DUMMYHEG placeholder) plus the NIFTY 50 (^NSEI) and NIFTY 500 (^CRSLDX) indices. Stocks with a price at entry: 323 (2017), 344, 358, 367, 378, 403, 420, 434, 456, 485 (2026); 3,968 stock-years in total; 322 stocks have all 10 years — [out_main.txt, section A][S1]
- Data repairs: 17 one-day breaks in 14 symbols were set to a zero return because they are mis-dated split adjustments, demerger resets or bad ticks, not tradable moves (CGCL, GPIL, MOTILALOFS on 2024-01-01; CONCOR 2025-01-01; TRENT 2026-01-01; MOTHERSON 2022-01-14; PATANJALI 2020-01-27; J&KBANK 2017-02-27; CDSL 2017-07-03; HEGAM 2026-09-07; TMPV 2025-10-14; VEDL 2026-04-30; ABREL 2019-10-11; INDIAMART four Muhurat-session ticks). 1,146 zero-volume (stale) bars were dropped. Real crashes (Adani Jan 2023, Zee Jan 2019 and Jan 2024, RPower Feb 2019, Yes Bank) were kept — [core.py GLITCH list; flags2.py scan][S0]
- No liquidity filter is applied in the headline numbers, because the repo's `sw.tradable` needs 210 bars and would delete the first year. A sensitivity run with "20-day average traded value of at least Rs 10 crore and price of at least Rs 20" is in section 2 — [out_main.txt, section A][S1]
- Survivorship: the stock list is today's NIFTY 500 members. Companies that fell out of the index or were delisted between 2016 and 2026 are missing, and small companies that grew into the index are present for their whole history. This biases every stock and sector average, every "years positive" count and every "beat the NIFTY" count upward. The NIFTY 50 index series itself is not affected. Comparisons between windows on the same universe (the placebo tests) are much less affected than the absolute levels — [universe built from the NSE list CSV][S7]

### Inferences
- Because the stock averages are biased upward and the NIFTY is not, "the average stock beat the NIFTY" is the least trustworthy statistic in this note; "sector versus the average stock" and "this window versus other windows" are the cleaner comparisons.
- Dividends are excluded on both sides (stock closes and the NIFTY price index), so the effect on relative numbers is small; few dividends fall in December and January.

### Gaps
- Budget-day closes for Sat 1 Feb 2020 and Sun 1 Feb 2026 are not in the local data. From memory, not verified here: the NIFTY closed at about 11,662 on 1 Feb 2020 (about -2.5% on the day) and at about 24,825 on 1 Feb 2026 (about -2.0% on the day). The table in section 2 uses the next session instead (-2.13% and -0.92% versus the last pre-Budget close), which understates both Budget-day falls.
- Mis-dated split adjustments smaller than about 20% (for example a 1-for-10 bonus) would not be caught by the scan; none was found on 1 January dates beyond those listed.
- The 1 Feb 2027 Budget date is an expectation, not something the local data can confirm.

## 2. Do the NIFTY 50 and the average stock rise from early December to the last session before the Budget?

### Takeaway
Not reliably. Over 10 Budgets the NIFTY 50 rose in 6 windows (5 after costs), mean +0.61%, median +0.49% (t = 0.5); the equal-weight average stock made +2.08% (7 of 10 up) but the median stock only +0.77%, and 1,936 of 3,968 stock-years (48.8%) ended up after costs. The first five years were all up for the NIFTY (mean +2.94%); in the last five only 2024 was up (mean -1.71%).

### Cited Findings
- Per-year results, main window (entry close on or after 9 Dec to last close before the Budget) — [out_main.txt, section A][S1]

| Budget | NIFTY 50 | NIFTY 500 | Avg stock (equal weight) | Median stock | Stocks | Up after 0.33% cost | Beat the NIFTY |
|---|---|---|---|---|---|---|---|
| 2017 | +3.63 | +3.92 | +5.22 | +4.00 | 323 | 224 (69%) | 171 (53%) |
| 2018 | +6.83 | +5.05 | +3.83 | +1.64 | 344 | 186 (54%) | 110 (32%) |
| 2019 | +3.27 | +2.67 | +1.28 | +0.98 | 358 | 192 (54%) | 134 (37%) |
| 2020 | +0.21 | +1.96 | +7.90 | +6.37 | 367 | 262 (71%) | 264 (72%) |
| 2021 | +0.78 | +1.08 | +4.54 | +1.90 | 378 | 204 (54%) | 198 (52%) |
| 2022 | -1.01 | -1.36 | +0.48 | -0.89 | 403 | 178 (44%) | 203 (50%) |
| 2023 | -4.51 | -5.55 | -3.10 | -3.40 | 420 | 128 (30%) | 231 (55%) |
| 2024 | +3.47 | +5.50 | +12.17 | +9.77 | 434 | 316 (73%) | 290 (67%) |
| 2025 | -4.51 | -7.35 | -9.68 | -10.05 | 456 | 68 (15%) | 125 (27%) |
| 2026 | -2.01 | -1.86 | -1.81 | -2.64 | 485 | 178 (37%) | 227 (47%) |
| Mean of 10 | +0.61 | +0.41 | +2.08 | +0.77 | | | |
| Years up (gross) | 6/10 | 6/10 | 7/10 | 6/10 | | | |

- Summary statistics over the 10 windows: NIFTY mean +0.61%, median +0.49%, up 6/10, up by more than the 0.33% cost 5/10, range -4.51% to +6.83%, t-statistic 0.52. Average stock mean +2.08% (net +1.75%), t = 1.07. Median stock mean +0.77% (net +0.44%), t = 0.44 — [out_main.txt, section A][S1]
- Pooled over all 3,968 stock-years: mean +1.75%, median +0.06%; 1,936 (48.8%) up after cost; 1,953 (49.2%) beat the NIFTY — [out_main.txt, section A][S1]
- Split by half: Budgets 2017 to 2021, NIFTY mean +2.94% (5/5 up gross, 4/5 after cost), average stock +4.55%, 1,068 of 1,770 stock-years up net (60.3%). Budgets 2022 to 2026, NIFTY mean -1.71% (1/5 up), average stock -0.39%, 868 of 2,198 stock-years up net (39.5%) — [out_ex2024.txt, last lines][S6]
- Liquidity-filter sensitivity (traded value at least Rs 10 crore a day, price at least Rs 20; 169 stocks in 2017 rising to 474 in 2026): yearly average-stock returns +4.62, +3.24, +1.85, +5.59, +3.29, -0.42, -3.91, +11.75, -9.70, -1.86, a 10-year mean of +1.45% (versus +2.08% unfiltered); yearly medians average +0.54%. The 322 stocks with all 10 years average +2.36% — [out_main.txt, section A][S1]
- Other exits, measured from the same entry — [out_main.txt, section A][S1]

| Budget | NIFTY to Budget-day close | Avg stock to Budget-day close | NIFTY move on Budget day | NIFTY to +5 sessions | Avg stock to +5 | NIFTY, last pre-Budget close to +5 | Avg stock, pre-Budget close to +5 |
|---|---|---|---|---|---|---|---|
| 2017 | +5.50 | +7.14 | +1.80 | +6.14 | +10.59 | +2.43 | +5.04 |
| 2018 | +6.73 | +4.06 | -0.09 | +2.47 | +0.60 | -4.09 | -3.08 |
| 2019 | +3.86 | +1.53 | +0.57 | +4.34 | -0.70 | +1.04 | -1.88 |
| 2020 (next session used) | -1.92 | +5.07 | -2.13 | +1.35 | +9.76 | +1.14 | +1.82 |
| 2021 | +5.56 | +7.33 | +4.74 | +11.73 | +13.90 | +10.86 | +8.92 |
| 2022 | +0.34 | +1.47 | +1.36 | -1.43 | +0.19 | -0.42 | -0.31 |
| 2023 | -4.76 | -4.62 | -0.26 | -3.38 | -3.55 | +1.19 | -0.48 |
| 2024 | +3.34 | +12.08 | -0.13 | +3.43 | +14.86 | -0.04 | +2.16 |
| 2025 | -4.62 | -9.69 | -0.12 | -4.30 | -9.54 | +0.22 | +0.16 |
| 2026 (next session used) | -2.91 | -3.04 | -0.92 | -0.56 | -0.23 | +1.47 | +1.69 |
| Mean | +1.11 | +2.13 | +0.49 | +1.98 | +3.59 | +1.38 | +1.40 |
| Years up | 6/10 | 7/10 | 4/10 | 6/10 | 6/10 | 7/10 | 6/10 |

- Budget day itself: the NIFTY rose in 4 of 10 (median -0.10%); the mean of +0.49% is entirely the +4.74% of 1 Feb 2021. The average stock moved +0.04% on Budget day (up 5/10) — [out_main.txt, section A][S1]
- "Buy the rumour, sell the news" check: holding 5 more sessions past the Budget added +1.38% on the NIFTY on average (7/10 up), but +10.86% of that sum of +13.80% came from 2021; excluding 2021 the mean is +0.33%. The one clear "sell the news" year is 2018 (-4.09% in the 5 sessions after) — [out_main.txt, section A][S1]
- Entry-date sensitivity, always selling at the last pre-Budget close: NIFTY mean +1.70% from 25 Nov, +1.19% from 1 Dec, +0.61% from 9 Dec, +0.14% from 15 Dec, +0.99% from 22 Dec, -0.27% from 1 Jan, -0.55% from 8 Jan, -1.32% from 15 Jan, -0.21% from 22 Jan. Entries on 1, 8 and 15 Jan were up after cost in 3 of 10 years for the NIFTY (22 Jan: 5 of 10), and 33% to 45% of stock-years ended up net — [out_extra.txt][S4]
- July post-election Budgets, reported separately (entry 36 sessions before the last pre-Budget session). 2019: entry 2019-05-14, exit 2019-07-04, NIFTY +6.46%, average stock +4.99%, median +4.35%, 239 of 362 up net; Budget day -1.14%; entry to +5 sessions +2.94% (NIFTY) and +0.78% (average stock). 2024: entry 2024-05-29, exit 2024-07-22, NIFTY +7.95%, average stock +10.50%, median +8.58%, 347 of 443 up net; Budget day -0.12%; entry to +5 sessions +9.48% and +14.72%. Both windows contain the general-election result (23 May 2019, 4 Jun 2024) — [out_main.txt, section B][S1]
- Themes in the two July windows (average return, excess over the NIFTY): 2019 Defence +13.55 (+7.09, 8 stocks), Railways +13.69 (+7.24, 7), PSU banks +6.83 (+0.37, 11), Capital goods/infra +8.90 (+2.44, 28), Fertilisers/agri +13.55 (+7.09, 7), Power +10.56 (+4.10, 15), Cement +6.38 (-0.08, 8), FMCG +1.10 (-5.35, 24), Realty +17.34 (+10.88, 9), Housing finance +8.24 (+1.78, 6). 2024 Defence +23.96 (+16.01, 11), Railways +15.22 (+7.27, 10), PSU banks -3.77 (-11.72, 11), Capital goods/infra +9.11 (+1.16, 30), Fertilisers/agri +21.70 (+13.75, 9), Power +8.31 (+0.36, 15), Cement +14.28 (+6.33, 9), FMCG +12.82 (+4.87, 27), Realty +10.28 (+2.33, 11), Housing finance +18.80 (+10.85, 9) — [out_main.txt, section B][S1]

### Inferences
- A 6-in-10 hit rate with a mean of +0.61% is what a market with a 12% yearly drift produces in any 7-week stretch; it is not a rally. The sign of the window has tracked the market's general direction that winter (up in the 2017 to 2021 bull phase and in the January 2024 small-cap run, down in 2022, 2023, 2025 and 2026).
- The gap between the average (+2.08%) and the median stock (+0.77%) shows the average is pulled up by a few very large winners (for example GPIL +184% in the 2018 window), which a buyer of a handful of names should not expect to hold.
- The later the entry inside the run-up, the worse the result; the common idea that the rally happens in the last two or three weeks of January has the opposite sign in this sample.
- The two July Budgets look strong, but with two observations and an election result inside each window they say nothing about the Budget.

### Gaps
- Ten February windows is a very small sample; a single year (2021, 2024 or 2025) moves every average by 1 to 2 percentage points.
- True Budget-day closes for 2020 and 2026 are missing (see section 1).

## 3. Which sectors rose most and most consistently in the window?

### Takeaway
In-sample, Metals & Mining (+6.94% average, beat the NIFTY in 8 of 10 years), the hand-built Railways (+7.54%, 7 of 10) and Fertilisers/agri (+6.03%, 8 of 10) groups, IT (+5.29%, 7 of 10), Construction (+5.14%, 6 of 10) and government-owned non-bank companies (+5.39%, 7 of 10) led; Cement, FMCG, Power, PSU banks, Healthcare, Telecom and Media did not beat the NIFTY more often than a coin flip. Much of the Railways, PSU and Construction lead is the single window before the 2024 interim Budget.

### Cited Findings
- NSE industry groups (equal-weight average of members with data that year; all 10 years covered for every group shown; reference per year: NIFTY +3.63, +6.83, +3.27, +0.21, +0.78, -1.01, -4.51, +3.47, -4.51, -2.01; average stock +5.22, +3.83, +1.28, +7.90, +4.54, +0.48, -3.10, +12.17, -9.68, -1.81) — [out_main.txt, section C][S1]

| NSE industry | Members with data per year (2017 to 2026 range) | Avg return | Avg excess vs NIFTY | Years beat NIFTY | Avg excess vs average stock | Years beat average stock | Years up net | Worst year | Per-year 2017 to 2026 |
|---|---|---|---|---|---|---|---|---|---|
| Metals & Mining | 15-18 | +6.94 | +6.33 | 8/10 | +4.86 | 8/10 | 8/10 | -10.6 (2025) | +10.8 +12.2 -3.8 +10.4 +10.5 +5.7 +5.0 +13.4 -10.6 +15.8 |
| Information Technology | 17-24 | +5.29 | +4.67 | 7/10 | +3.20 | 6/10 | 7/10 | -9.1 (2025) | -3.0 +16.1 +8.9 +14.8 +15.8 +0.5 +1.4 +11.4 -9.1 -3.7 |
| Construction | 9-13 | +5.14 | +4.53 | 6/10 | +3.06 | 6/10 | 8/10 | -11.2 (2025) | +9.6 +1.9 +2.7 +12.8 +4.0 +2.7 +0.4 +33.8 -11.2 -5.4 |
| Chemicals | 19-26 | +3.93 | +3.32 | 8/10 | +1.85 | 6/10 | 6/10 | -5.8 (2025) | +9.1 +8.0 -0.0 +16.7 +5.6 +7.7 -3.5 +3.5 -5.8 -2.0 |
| Capital Goods | 44-69 | +3.62 | +3.00 | 8/10 | +1.53 | 8/10 | 7/10 | -13.4 (2025) | +7.6 +9.9 -2.3 +8.8 +8.4 +2.9 +1.0 +13.8 -13.4 -0.4 |
| Realty | 9-11 | +2.93 | +2.32 | 5/10 | +0.85 | 5/10 | 6/10 | -15.3 (2025) | +3.5 +6.9 +3.9 +16.8 +13.1 -1.3 -5.2 +17.4 -15.3 -10.5 |
| Services | 9-13 | +2.10 | +1.48 | 6/10 | +0.01 | 5/10 | 6/10 | -12.0 (2025) | +7.9 +2.7 -0.4 +7.7 +7.6 +2.0 -7.3 +12.6 -12.0 +0.2 |
| Oil, Gas & Consumable Fuels | 15-17 | +1.99 | +1.38 | 5/10 | -0.09 | 6/10 | 5/10 | -7.9 (2025) | +5.3 -0.6 +2.2 -0.7 -0.9 +0.5 -0.2 +20.4 -7.9 +1.8 |
| Automobile & Auto Components | 29-40 | +1.97 | +1.35 | 5/10 | -0.12 | 4/10 | 7/10 | -10.1 (2025) | +2.6 +1.5 -2.5 +5.9 +8.8 +2.2 +0.9 +12.3 -10.1 -2.0 |
| Power | 14-17 | +1.32 | +0.71 | 4/10 | -0.76 | 3/10 | 5/10 | -15.1 (2025) | +8.4 +3.5 -3.0 +5.6 -1.4 +10.3 -10.6 +18.5 -15.1 -2.9 |
| Consumer Durables | 12-16 | +1.31 | +0.69 | 4/10 | -0.78 | 4/10 | 5/10 | -13.0 (2025) | +9.4 -2.7 +6.7 +16.7 +10.8 -2.2 -6.4 +3.2 -13.0 -9.5 |
| Textiles | 5 | +1.22 | +0.61 | 5/10 | -0.86 | 3/10 | 5/10 | -12.6 (2025) | +9.1 -4.8 -0.9 +1.9 +13.8 +13.2 -7.9 +7.5 -12.6 -7.2 |
| Fast Moving Consumer Goods | 23-28 | +1.02 | +0.41 | 5/10 | -1.06 | 3/10 | 5/10 | -5.7 (2023) | +6.4 +1.3 +3.5 +6.1 -0.5 -0.9 -5.7 +8.8 -4.8 -3.9 |
| Financial Services | 51-97 | +1.00 | +0.39 | 6/10 | -1.08 | 5/10 | 5/10 | -8.5 (2025) | +3.7 -0.0 +3.8 +3.6 -1.2 -2.0 -2.4 +12.5 -8.5 +0.6 |
| Consumer Services | 6-22 | +0.40 | -0.21 | 5/10 | -1.68 | 4/10 | 6/10 | -11.4 (2023) | +3.4 +9.2 +5.0 +10.8 +2.4 -8.2 -11.4 +9.2 -7.2 -9.2 |
| Construction Materials (cement plus Grasim) | 8-11 | +0.20 | -0.42 | 4/10 | -1.89 | 3/10 | 6/10 | -12.7 (2023) | +8.0 +2.4 -1.4 +6.9 +0.8 -3.7 -12.7 +4.3 -6.0 +3.4 |
| Healthcare | 26-44 | +0.00 | -0.61 | 2/10 | -2.08 | 3/10 | 4/10 | -6.8 (2025) | -2.3 +1.5 +2.8 +9.5 -0.8 -4.4 -5.5 +11.4 -6.8 -5.5 |
| Telecommunication | 6-9 | -0.92 | -1.53 | 3/10 | -3.00 | 4/10 | 3/10 | -10.0 (2023) | +6.0 -8.3 -1.1 -3.1 +15.7 -7.6 -10.0 +12.9 -7.9 -5.8 |
| Media, Entertainment & Publication | 4 | -4.07 | -4.69 | 3/10 | -6.15 | 3/10 | 3/10 | -21.7 (2025) | +9.8 +6.5 -5.8 +1.7 -1.1 -5.1 -13.4 -11.0 -21.7 -0.5 |

- "Diversified" has one member (GODREJIND) and is not shown as a group — [out_main.txt, section C][S1]
- Hand-built Budget themes (member lists in the next bullet) — [out_main.txt, section C][S1]; member counts per year and ex-2024 figures — [out_ex2024.txt][S6]

| Theme | Members with data per year, 2017 to 2026 | Avg return | Avg excess vs NIFTY | Years beat NIFTY | Avg excess vs average stock | Years beat average stock | Years up net | Worst year | Per-year 2017 to 2026 | Excess vs NIFTY without the 2024 window |
|---|---|---|---|---|---|---|---|---|---|---|
| Railways | 4,4,6,8,8,10,10,10,10,10 | +7.54 | +6.93 | 7/10 | +5.46 | 8/10 | 8/10 | -8.7 (2025) | +9.0 -4.1 +0.5 +13.0 +10.1 +1.9 +4.0 +43.6 -8.7 +6.2 | +3.25 (6/9) |
| Fertilisers / agri inputs | 7,7,7,7,8,8,9,9,9,9 | +6.03 | +5.41 | 8/10 | +3.94 | 8/10 | 7/10 | -5.7 (2026) | +14.2 +7.8 +6.9 +19.8 +7.5 +10.1 +5.3 -1.9 -3.7 -5.7 | +6.61 (8/9) |
| PSU non-bank (government-owned) | 31,35,40,42,43,45,46,47,48,48 | +5.39 | +4.77 | 7/10 | +3.30 | 5/10 | 8/10 | -10.7 (2025) | +9.6 +0.3 +1.3 +3.2 +3.7 +2.6 +1.6 +35.7 -10.7 +6.5 | +1.72 (6/9) |
| Realty | 9,9,9,9,9,10,10,11,11,11 | +2.93 | +2.32 | 5/10 | +0.85 | 5/10 | 6/10 | -15.3 (2025) | +3.5 +6.9 +3.9 +16.8 +13.1 -1.3 -5.2 +17.4 -15.3 -10.5 | +1.02 (4/9) |
| Realty + housing finance | 13 to 21 | +2.79 | +2.17 | 6/10 | +0.70 | 6/10 | 6/10 | -12.1 (2025) | +3.8 +4.7 +4.1 +14.2 +8.5 -2.7 -2.9 +16.9 -12.1 -6.6 | +0.93 (5/9) |
| Defence | 4,5,8,8,9,10,11,11,11,11 | +2.67 | +2.06 | 7/10 | +0.59 | 6/10 | 6/10 | -7.7 (2025) | +11.2 -4.8 +2.7 +1.6 +4.4 -0.1 -3.0 +13.7 -7.7 +8.7 | +1.15 (6/9) |
| Capital goods / infra / construction | 27 to 32 | +2.54 | +1.92 | 6/10 | +0.45 | 6/10 | 7/10 | -14.0 (2025) | +6.3 +6.4 +1.1 +8.7 +2.2 +2.9 -2.3 +19.2 -14.0 -5.1 | +0.39 (5/9) |
| Housing finance | 4,5,6,6,6,8,8,8,10,10 | +2.22 | +1.60 | 6/10 | +0.13 | 5/10 | 6/10 | -8.5 (2025) | +4.3 +0.7 +4.3 +10.3 +1.7 -4.3 -0.1 +16.0 -8.5 -2.2 | +0.38 (5/9) |
| PSU banks | 11 every year | +1.51 | +0.90 | 5/10 | -0.57 | 5/10 | 5/10 | -10.6 (2025) | +1.4 -6.9 +11.2 -3.0 -4.7 +4.8 -0.5 +15.5 -10.6 +8.0 | -0.34 (4/9) |
| Power (generation, grid) | 14 to 17 | +1.32 | +0.71 | 4/10 | -0.76 | 3/10 | 5/10 | -15.1 (2025) | +8.4 +3.5 -3.0 +5.6 -1.4 +10.3 -10.6 +18.5 -15.1 -2.9 | -0.88 (3/9) |
| FMCG / consumption | 23 to 28 | +1.02 | +0.41 | 5/10 | -1.06 | 3/10 | 5/10 | -5.7 (2023) | +6.4 +1.3 +3.5 +6.1 -0.5 -0.9 -5.7 +8.8 -4.8 -3.9 | -0.14 (4/9) |
| Cement | 7 to 10 | +0.21 | -0.41 | 4/10 | -1.88 | 3/10 | 5/10 | -12.8 (2023) | +8.7 +2.4 -0.3 +7.5 -1.0 -4.2 -12.8 +4.3 -5.9 +3.4 | -0.54 (3/9) |
| Power financiers (PFC, REC, IREDA) | 3 members only in 2024 to 2026 | +13.11 over 3 years | +14.12 | 2/3 | +12.88 | 2/3 | 2/3 | -15.7 (2025) | 2024 +50.0, 2025 -15.7, 2026 +5.1 | 2 years only |

- Theme members (today's index members only). Defence: HAL, BEL, BDL, MAZDOCK, COCHINSHIP, GRSE, BEML, DATAPATTNS, ZENTEC, MTARTECH, SOLARINDS. Railways: IRCTC, IRFC, RVNL, IRCON, RAILTEL, TITAGARH, JWL, RITES, CONCOR, BEML. PSU banks: SBIN, BANKBARODA, PNB, CANBK, UNIONBANK, INDIANB, BANKINDIA, MAHABANK, IOB, UCOBANK, CENTRALBK. Capital goods/infra/construction: LT, KEC, KPIL, NCC, IRB, NBCC, ENGINERSIN, AFCONS, TECHNOE, CEMPRO, ABB, SIEMENS, BHEL, CUMMINSIND, THERMAX, CGPOWER, GVT&D, POWERINDIA, SCHNEIDER, ENRIN, ACE, TRITURBINE, TDPOWERSYS, TARIL, KIRLOSBROS, KIRLOSENG, KSB, ELGIEQUIP, AIAENG, GMRAIRPORT, ADANIPORTS, JSWINFRA. Fertilisers/agri: CHAMBLFERT, COROMANDEL, DEEPAKFERT, FACT, PARADEEP, UPL, PIIND, SUMICHEM, ESCORTS. Power: the 19 NSE "Power" names. Cement: ACC, AMBUJACEM, DALBHARAT, INDIACEM, JKCEMENT, JSWCEMENT, NUVOCO, RAMCOCEM, SHREECEM, ULTRACEMCO. FMCG: the 28 NSE FMCG names. Realty: the 11 NSE Realty names with data. Housing finance: LICHSGFIN, PNBHOUSING, HUDCO, CANFINHOME, AAVAS, APTUS, HOMEFIRST, AADHARHFC, BAJAJHFL, SAMMAANCAP. PSU non-bank: 48 government-owned names (defence and railway PSUs, NTPC, POWERGRID, NHPC, SJVN, NLCINDIA, COALINDIA, ONGC, IOC, BPCL, HINDPETRO, GAIL, OIL, PFC, RECLTD, IREDA, HUDCO, LICI, GICRE, NIACL, BHEL, NBCC, ENGINERSIN, NMDC, SAIL, NATIONALUM, HINDCOPPER, SCI, MMTC, ITI, FACT, MRPL, CHENNPETRO, IFCI and others) — [core.py THEMES][S0]
- The 2024 interim-Budget window dominates several groups: Railways +43.6%, PSU non-bank +35.7%, Construction +33.8%, Power financiers +50.0% in that one window. Without it, Railways' excess over the NIFTY falls from +6.93 to +3.25 points, PSU non-bank from +4.77 to +1.72, Construction from +4.53 to +1.66; Fertilisers (+6.61) and Metals (+5.93) do not depend on 2024 — [out_ex2024.txt][S6]
- Fertilisers/agri was positive in all 7 windows from 2017 to 2023 and negative in all 3 since (2024 -1.9%, 2025 -3.7%, 2026 -5.7%) — [out_main.txt, section C][S1]
- "Years beat the NIFTY" is fragile at the margin: Chemicals shows 8/10 in the actual window, but two of those wins are by 0.03 and 0.01 points (2024: +3.5 vs +3.47; 2026: -2.0 vs -2.01), and with a fixed 36-session window the count is 5/10 — [out_main.txt, section C][S1]; [out_sector_placebo.txt][S3]

### Inferences
- The groups that led are cyclical, high-beta groups (metals, capital goods, construction, PSUs) plus IT; they lead in rising markets generally. Section 5 shows that they do not hold up out of sample as a "pre-Budget" effect, with the partial exception of Metals & Mining and Capital Goods.
- Railways and Defence have only 4 to 8 members in the early years and consist of names that became index members because they rose; their averages carry the strongest survivorship bias in the table.
- The defensive "consumption" themes that Budget commentary often names (FMCG, cement, power, PSU banks) show no edge at all: 4 or 5 years out of 10 ahead of the NIFTY and negative excess over the average stock.

### Gaps
- No sector index series (NIFTY Metal, NIFTY PSE and so on) is in the cache; group returns are equal-weight averages of today's members, not index returns.
- Power financiers and several themes have too few members or years for any statement.

## 4. Which individual stocks rose most and most consistently in the window?

### Takeaway
Of 358 stocks with at least 8 of the 10 years, none was up in all 10; 3 were up in 9 (FACT, CHAMBLFERT, ECLERX) and 9 more in 8, so only 12 of 358 (3.4%) reach "8 or more years up" — fewer than chance would give (section 5). The typical stock was up in 5 of 10 years and beat the NIFTY in 5 of 10.

### Cited Findings
- Eligible stocks: 358 (322 with 10 years, 22 with 9, 14 with 8). Distribution of years up after cost among the 322 ten-year stocks: 9 years 3 stocks, 8 years 9, 7 years 36, 6 years 77, 5 years 84, 4 years 76, 3 years 34, 2 years 2, 1 year 1 — [out_main.txt, section D][S1]
- Top 25 by consistency (share of years up after cost, then share of years beating the NIFTY, then median). All 25 have 10 years of data. Ranks 13 to 25 are an arbitrary cut through 36 stocks tied at 7 up years — [out_main.txt, section D][S1]

| Rank | Symbol | NSE industry | Years up net | Years beat NIFTY | Avg % | Median % | Worst year | Best year % | Avg excess vs NIFTY |
|---|---|---|---|---|---|---|---|---|---|
| 1 | FACT | Chemicals | 9/10 | 9/10 | +26.0 | +23.4 | -7.7 (2025) | +88.4 | +25.4 |
| 2 | CHAMBLFERT | Chemicals | 9/10 | 9/10 | +10.0 | +9.2 | -4.6 (2025) | +24.8 | +9.4 |
| 3 | ECLERX | Services | 9/10 | 7/10 | +6.9 | +5.1 | -16.9 (2025) | +32.8 | +6.2 |
| 4 | IRB | Construction | 8/10 | 9/10 | +16.8 | +10.3 | -7.5 (2021) | +63.0 | +16.2 |
| 5 | TMPV (Tata Motors PV, carries Tata Motors history) | Auto | 8/10 | 8/10 | +10.7 | +9.7 | -10.3 (2025) | +43.8 | +10.1 |
| 6 | ANANTRAJ | Realty | 8/10 | 8/10 | +9.1 | +8.4 | -19.2 (2025) | +54.1 | +8.5 |
| 7 | JSL | Metals & Mining | 8/10 | 8/10 | +9.4 | +8.1 | -13.6 (2019) | +30.3 | +8.8 |
| 8 | GPIL | Capital Goods | 8/10 | 7/10 | +27.9 | +10.4 | -18.7 (2025) | +184.2 | +27.3 |
| 9 | HCLTECH | IT | 8/10 | 7/10 | +4.2 | +5.9 | -9.7 (2025) | +14.6 | +3.6 |
| 10 | RECLTD | Financial Services | 8/10 | 7/10 | +5.9 | +5.7 | -20.2 (2025) | +24.3 | +5.3 |
| 11 | TITAGARH | Capital Goods | 8/10 | 6/10 | +5.4 | +4.8 | -16.1 (2025) | +23.8 | +4.8 |
| 12 | TCS | IT | 8/10 | 6/10 | +3.2 | +2.0 | -7.6 (2025) | +17.0 | +2.6 |
| 13 | MANAPPURAM | Financial Services | 7/10 | 8/10 | +5.3 | +6.8 | -10.1 (2021) | +18.9 | +4.7 |
| 14 | MPHASIS | IT | 7/10 | 8/10 | +6.0 | +5.7 | -7.6 (2025) | +26.4 | +5.4 |
| 15 | SUNPHARMA | Healthcare | 7/10 | 8/10 | +2.9 | +3.6 | -10.2 (2026) | +14.3 | +2.3 |
| 16 | SIEMENS | Capital Goods | 7/10 | 8/10 | +0.9 | +1.5 | -22.6 (2025) | +11.1 | +0.3 |
| 17 | SAIL | Metals & Mining | 7/10 | 7/10 | +6.1 | +8.3 | -14.8 (2025) | +21.5 | +5.4 |
| 18 | INTELLECT | IT | 7/10 | 7/10 | +4.2 | +7.9 | -17.7 (2017) | +24.6 | +3.6 |
| 19 | MAHABANK | Financial Services | 7/10 | 7/10 | +4.7 | +7.7 | -23.5 (2018) | +19.8 | +4.1 |
| 20 | HSCL | Chemicals | 7/10 | 7/10 | +6.1 | +7.6 | -12.7 (2025) | +26.5 | +5.5 |
| 21 | NMDC | Metals & Mining | 7/10 | 7/10 | +3.7 | +6.4 | -17.9 (2025) | +19.0 | +3.1 |
| 22 | JINDALSTEL | Metals & Mining | 7/10 | 7/10 | +9.2 | +6.1 | -18.2 (2025) | +61.1 | +8.5 |
| 23 | FEDERALBNK | Financial Services | 7/10 | 7/10 | +2.5 | +5.5 | -12.4 (2025) | +10.8 | +1.9 |
| 24 | HINDCOPPER | Metals & Mining | 7/10 | 7/10 | +17.3 | +5.0 | -18.3 (2025) | +89.0 | +16.7 |
| 25 | ASHOKLEY | Capital Goods | 7/10 | 7/10 | +5.0 | +5.0 | -19.1 (2019) | +23.3 | +4.4 |

- Next in line, all 7/10 up: BAJAJ-AUTO, COROMANDEL, MINDACORP, BHARTIARTL, SARDAEN, PERSISTENT, MMTC, SUZLON, TECHNOE, ATUL, SUPREMEIND, TDPOWERSYS, UBL, ZENTEC, IIFL — [out_ex2024.txt run / res_main.pkl][S6]
- Top 25 by average return (years of data, years up net, years beat NIFTY, average, median, worst year) — [out_main.txt, section D][S1]

| Rank | Symbol | NSE industry | Years | Up net | Beat NIFTY | Avg % | Median % | Worst year | Best year % |
|---|---|---|---|---|---|---|---|---|---|
| 1 | GPIL | Capital Goods | 10 | 8 | 7 | +27.9 | +10.4 | -18.7 (2025) | +184.2 |
| 2 | FACT | Chemicals | 10 | 9 | 9 | +26.0 | +23.4 | -7.7 (2025) | +88.4 |
| 3 | HINDCOPPER | Metals & Mining | 10 | 7 | 7 | +17.3 | +5.0 | -18.3 (2025) | +89.0 |
| 4 | IRB | Construction | 10 | 8 | 9 | +16.8 | +10.3 | -7.5 (2021) | +63.0 |
| 5 | SUZLON | Capital Goods | 10 | 7 | 6 | +15.9 | +7.3 | -13.6 (2025) | +77.5 |
| 6 | TARIL | Capital Goods | 10 | 6 | 5 | +15.6 | +9.1 | -15.0 (2025) | +84.1 |
| 7 | BBOX | IT | 10 | 4 | 4 | +14.9 | -2.5 | -26.8 (2025) | +96.1 |
| 8 | JBMA | Auto | 10 | 5 | 7 | +13.5 | +1.2 | -6.1 (2018) | +42.6 |
| 9 | GRAVITA | Metals & Mining | 10 | 6 | 5 | +13.5 | +5.1 | -15.4 (2019) | +56.9 |
| 10 | MMTC | Services | 10 | 7 | 6 | +13.1 | +14.8 | -15.4 (2025) | +40.5 |
| 11 | GALLANTT | Capital Goods | 10 | 6 | 7 | +12.9 | +5.4 | -15.2 (2025) | +98.3 |
| 12 | NATIONALUM | Metals & Mining | 10 | 6 | 6 | +11.6 | +8.7 | -19.3 (2025) | +51.9 |
| 13 | IFCI | Financial Services | 10 | 5 | 5 | +11.6 | +2.1 | -15.3 (2025) | +115.7 |
| 14 | GVT&D | Capital Goods | 9 | 5 | 6 | +11.3 | +7.1 | -8.0 (2025) | +57.6 |
| 15 | AMBER | Consumer Durables | 8 | 5 | 6 | +11.2 | +12.0 | -14.7 (2019) | +45.2 |
| 16 | HUDCO | Financial Services | 9 | 5 | 6 | +11.2 | +3.0 | -10.2 (2026) | +89.1 |
| 17 | JWL | Capital Goods | 10 | 6 | 6 | +11.1 | +7.9 | -20.2 (2025) | +42.1 |
| 18 | JPPOWER | Power | 10 | 4 | 4 | +11.0 | -4.4 | -18.8 (2026) | +58.6 |
| 19 | JKTYRE | Auto | 10 | 5 | 5 | +10.8 | +1.6 | -24.5 (2025) | +52.3 |
| 20 | TMPV | Auto | 10 | 8 | 8 | +10.7 | +9.7 | -10.3 (2025) | +43.8 |
| 21 | PGEL | Consumer Durables | 10 | 6 | 6 | +10.5 | +2.4 | -15.6 (2024) | +100.9 |
| 22 | CHAMBLFERT | Chemicals | 10 | 9 | 9 | +10.0 | +9.2 | -4.6 (2025) | +24.8 |
| 23 | JINDALSAW | Capital Goods | 10 | 6 | 6 | +9.9 | +13.2 | -25.9 (2025) | +37.2 |
| 24 | OLECTRA | Auto | 10 | 6 | 6 | +9.8 | +9.3 | -11.3 (2023) | +40.7 |
| 25 | CUPID | FMCG | 10 | 5 | 6 | +9.4 | +1.2 | -16.2 (2019) | +88.7 |

- Industry mix of the top 25 by consistency: Metals & Mining 5, Capital Goods 4, IT 4, Financial Services 4, Chemicals 3, and one each from Services, Construction, Auto, Realty, Healthcare. Of the top 25 by average: Capital Goods 7, Auto 4, Metals & Mining 3 — [out_main.txt, section D][S1]
- The "top 25 by average" list is driven by single outlier years: 10 of the 25 have a best year above +80% (GPIL +184.2, IFCI +115.7, PGEL +100.9, GALLANTT +98.3, BBOX +96.1, HUDCO +89.1, HINDCOPPER +89.0, CUPID +88.7, FACT +88.4, TARIL +84.1) and 9 of the 25 were up in only 4 or 5 of their years (BBOX, JBMA, IFCI, GVT&D, AMBER, HUDCO, JPPOWER, JKTYRE, CUPID) — [out_main.txt, section D][S1]
- In-sample basket of the 25 most consistent names, per year 2017 to 2026: +9.3, +16.8, +3.4, +15.1, +12.2, +6.3, +9.1, +14.9, -10.9, +7.6; in the 2025 window only 2 of the 25 were up — [out_ex2024.txt][S6]

### Inferences
- These tables are a description of the past with the answer already known: the names were chosen because they did well in these 10 windows. Section 5 shows what happens when the choice is made first and the result measured afterwards.
- The two fertiliser names at the top (FACT, CHAMBLFERT) are the same finding as the Fertilisers theme in section 3, including its recent failure: FACT's last three windows were +9.7%, -7.7%, +0.6% against an average of +26.0%.
- Several high-average names (GPIL, SUZLON, JPPOWER, IFCI, MMTC, BBOX, CUPID) were penny or micro-cap stocks for part of the sample; their percentage moves would not have been obtainable in size and they are in the list because they survived.

### Gaps
- The 137 stocks with fewer than 8 windows (mostly listed after December 2018) are excluded from the stock rankings, which removes most defence, railway and new-age names.
- No fundamental or news data is in the cache, so nothing here explains why a given stock rose in a given window.

## 5. Is the pattern real or chance? Split test, placebo windows and the plain answer

### Takeaway
It is indistinguishable from ordinary market drift and, on most measures, slightly worse than a typical seven-week stretch. Stocks ranked best on the 2017 to 2021 Budgets did no better than the average stock in 2022 to 2026 (rank correlation -0.06 across 322 stocks), the December-to-Budget window ranks 9th of 12 monthly start dates on NIFTY return, and "8 or more years up out of 10" occurs for 13 stocks in this window against an average of 34 in other windows and 36 expected by chance.

### Cited Findings
- Split test, stocks. Universe: 322 stocks with all five 2017 to 2021 windows. Ranking on 2017 to 2021 only, then measuring 2022 to 2026 — [out_main.txt, section E1][S1]

| Group picked on 2017 to 2021 | 2017 to 2021 avg (in-sample) | 2022 to 2026 per year | 2022 to 2026 avg | Same 322-stock universe avg | Years ahead of universe | Stock-years up net in test |
|---|---|---|---|---|---|---|
| Top 25 by consistency (4.68 of 5 years up) | +12.42 | +1.1, +0.4, +7.1, -11.5, -2.5 | -1.10 | +0.09 | 1/5 | 53 of 125 (42.4%) |
| Top 25 by average | +18.96 | +8.1, +5.0, +10.0, -12.7, -2.5 | +1.58 | +0.09 | 2/5 | 60 of 125 (48.0%) |
| Top 50 by consistency | +10.31 | +0.5, -1.0, +10.5, -10.3, -1.5 | -0.35 | +0.09 | 1/5 | 108 of 250 (43.2%) |
| Top 50 by average | +15.04 | +4.7, +0.4, +13.0, -12.2, -3.0 | +0.59 | +0.09 | 3/5 | 104 of 250 (41.6%) |
| Bottom 25 by consistency (1.32 of 5 up) | -1.24 | +0.9, -2.3, +14.8, -7.5, +2.5 | +1.70 | +0.09 | 4/5 | 56 of 125 (44.8%) |
| Bottom 25 by average | -3.65 | -3.3, +0.9, +14.0, -9.6, -0.6 | +0.27 | +0.09 | 4/5 | 52 of 125 (41.6%) |
| Whole universe | | | +0.09 | | | 664 of 1,610 (41.2%) |

- In the same test the NIFTY averaged -1.71% and the all-stock average -0.39% over 2022 to 2026. The 25 "most consistent" names of 2017 to 2021 were FACT, CHAMBLFERT, COROMANDEL, MPHASIS, LTM, IIFL, ANANTRAJ, SUPREMEIND, TIMKEN, HCLTECH, ATUL, JUBLFOOD, SIEMENS, ECLERX, CUMMINSIND, LALPATHLAB, TCS, APLAPOLLO, IRB, PCBL, ADANIENT, TMPV, DEEPAKNTR, KAJARIACER, GODREJPROP — [out_main.txt, section E1][S1]
- Rank correlations across the 322 stocks between the two halves: average return -0.063; years-up count versus later up-share -0.044. Quintiles by 2017 to 2021 average (best first) earned +0.39, +0.20, -0.18, -0.28, +0.30 in 2022 to 2026: flat — [out_main.txt, section E1][S1]
- Robustness of the split. Reverse direction (rank on 2022 to 2026, measure 2017 to 2021; 402 stocks): top 25 by consistency +8.27% versus +4.55% for the universe, ahead in 5/5 years, but years up per stock 2.68 versus 2.65 and rank correlation of averages -0.116. Odd/even years (rank on 2017, 2019, 2021, 2023, 2025; measure the others; 323 stocks): top 25 by consistency +4.81% versus +4.76% (ahead 2/5); top 25 by average +9.14% versus +4.76% (ahead 5/5); rank correlation +0.050 — [out_main.txt, section E1][S1]
- Split test, sectors (ranked on 2017 to 2021 excess over the NIFTY; test = 2022 to 2026 excess over the average stock, years ahead of the average stock) — [out_main.txt, section E1][S1]

| Group | 2017 to 2021 excess vs NIFTY | 2022 to 2026 excess vs NIFTY | 2022 to 2026 excess vs average stock | Test years ahead of average stock |
|---|---|---|---|---|
| IT | +7.55 | +1.79 | +0.47 | 2/5 |
| Realty | +5.90 | -1.26 | -2.59 | 1/5 |
| Consumer Durables | +5.24 | -3.85 | -5.18 | 0/5 |
| Metals & Mining | +5.08 | +7.58 | +6.25 | 4/5 |
| Chemicals | +4.95 | +1.69 | +0.36 | 2/5 |
| Capital Goods | +3.53 | +2.48 | +1.15 | 4/5 |
| Construction | +3.26 | +5.79 | +4.47 | 3/5 |
| Consumer Services | +3.21 | -3.64 | -4.96 | 1/5 |
| Oil, Gas & Consumable Fuels (worst in 2017 to 2021) | -1.89 | +4.64 | +3.32 | 4/5 |
| Theme: Fertilisers / agri (best theme 2017 to 2021) | +8.29 | +2.53 | +1.21 | 3/5 |
| Theme: Realty | +5.90 | -1.26 | -2.59 | 1/5 |
| Theme: Railways | +2.76 | +11.10 | +9.78 | 5/5 |
| Theme: Capital goods / infra | +2.01 | +1.84 | +0.51 | 3/5 |
| Theme: PSU non-bank | +0.67 | +8.87 | +7.55 | 4/5 |
| Theme: Defence | +0.09 | +4.03 | +2.70 | 4/5 |
| Theme: PSU banks (worst theme 2017 to 2021) | -3.35 | +5.15 | +3.82 | 4/5 |

- Rank correlation between the two halves: +0.08 across the 19 NSE industries and -0.14 across the 12 themes; in the odd/even split +0.35 and +0.29 — [out_main.txt, section E1][S1]
- Placebo 1, twelve monthly start dates (first session on or after the 9th, hold exactly 36 sessions, same stocks, same decade) — [out_placebo.txt, section E2a][S2]

| Start | Yearly windows | NIFTY mean | NIFTY years up net | Avg stock mean | Stock-years up net | Stocks with 8+ years up (of about 360 eligible) |
|---|---|---|---|---|---|---|
| 9 Dec (the pre-Budget window) | 10 | +0.80 | 6/10 | +1.94 | 48.1% | 13 |
| 9 Jan | 10 | -1.59 | 3/10 | -2.10 | 37.3% | 0 |
| 9 Feb | 10 | -3.34 | 4/10 | -2.08 | 43.1% | 9 |
| 9 Mar | 10 | +0.99 | 6/10 | +3.89 | 59.4% | 45 |
| 9 Apr | 10 | +2.96 | 7/10 | +5.36 | 59.8% | 36 |
| 9 May | 10 | +4.24 | 8/10 | +6.86 | 64.9% | 69 |
| 9 Jun | 10 | +3.67 | 8/10 | +4.46 | 59.0% | 43 |
| 9 Jul | 10 | +3.00 | 7/10 | +4.94 | 57.3% | 37 |
| 9 Aug | 10 | -0.75 | 3/10 | +1.83 | 51.0% | 16 |
| 9 Sep | 10 | +1.09 | 7/10 | +0.90 | 45.0% | 11 |
| 9 Oct | 9 | +3.87 | 7/9 | +6.13 | 59.9% | 24 |
| 9 Nov | 9 | +2.87 | 6/9 | +5.69 | 59.2% | 17 |

- Rank of the 9 Dec window among the 12: 9th on NIFTY mean, 8th on average-stock mean, 9th on share of stock-years up, 9th on number of consistently rising stocks. (The fixed 36-session version gives +0.80% for the NIFTY against +0.61% for the exact pre-Budget exit, because in four years it runs one or two sessions past the Budget.) — [out_placebo.txt, section E2a][S2]
- Placebo 2, every calendar day as a start date: 309 start dates have 10 yearly windows. Across them the NIFTY's mean 36-session return averages +1.60% (median +1.98%, range -3.96% to +5.38%); the 9 Dec value of +0.80% is higher than only 29% of them. Average stock: +1.94% for 9 Dec against a +3.26% mean (27th percentile). Share of stock-years up: 48% against 54% (23rd percentile) — [out_placebo.txt, section E2b][S2]
- How many stocks show "8 or more of 10 years up" by chance: across the 309 start dates the count averages 34.1 (median 32, range 0 to 121) out of about 360 eligible stocks; the 9 Dec fixed window has 13 (12 in the exact pre-Budget window), and 225 of the 309 start dates have at least as many. A binomial benchmark using each stock's own all-year hit rate (mean 54.7% of 36-session windows end up net) expects 36.1 stocks with 8+ and 9.1 with 9+; the window has 13 and 1 — [out_placebo.txt, sections E2b and E2c][S2]
- The best start dates of the year in this decade were mid-May (NIFTY mean +5.38% from 14 May, 8 or 9 of 10 up) and late March (121 stocks with 8+ years up from 26 March); the worst were late January to early February (NIFTY mean -3.96% from 5 Feb), which is the stretch right after the Budget and includes the March 2020 crash — [out_placebo.txt, section E2b][S2]
- Drift comparison: over all 2,429 overlapping 36-session windows in the decade the NIFTY returned +1.79% on average (median +2.15%; 64.6% of windows up net; price CAGR 12.36%, 8,114 to 25,350). The 9 Dec window's +0.80% (standard deviation 4.09%, 10 observations) has a t-statistic of 0.62 against zero and -0.76 against the all-window mean. For the average stock: +1.94% against +3.54% for all windows, t = -0.70 — [out_placebo.txt, section E2c][S2]
- Sector placebo (31 groups, 309 start dates, fixed 36 sessions): the number of groups that beat the NIFTY in 8 or more of 10 years is 2 for 9 Dec against a mean of 3.6 across start dates (66% of start dates have at least as many). Against the average stock it is 2 for 9 Dec against a mean of 1.3 (36% of start dates have at least as many). Groups whose 9 Dec excess over the average stock is in the top 10% of their own start dates: Construction (100th percentile), PSU non-bank (98th), Metals & Mining (95th), IT (94th), Railways (93rd), Services (93rd). Groups in the bottom 12%: Media (4th), Consumer Services (11th), Power (11th) — [out_sector_placebo.txt][S3]

### Inferences
- Plain statement: in this data the "pre-Budget rally" is indistinguishable from ordinary market drift. The NIFTY's average gain in the window (+0.6% to +0.8%) is below its average gain in any other seven weeks (+1.8%), the difference is not statistically meaningful either way, and the window's sign has simply followed the market's direction that winter.
- The stock-level "most consistent" list has no predictive content that this test can detect: picking the best names on the first five Budgets gave -1.10% on the next five against +0.09% for the same universe, and the worst names did slightly better than the best. Any 10-window table of 358 stocks will contain a dozen or more names with 8 or 9 good years; this one contains fewer than usual.
- Where the reverse and odd/even splits show the "top by average" group ahead, the up-year counts are the same as the universe's, which points to higher-beta stocks earning more in up markets rather than to a repeatable Budget effect.
- At sector level there is weak evidence that cyclical groups (Metals & Mining, Capital Goods, Construction, PSUs, Railways) did relatively better in this window than in the rest of the year, and it held in both halves for Metals & Mining and Capital Goods. With 31 overlapping groups, 10 years, heavy dependence on January 2024 and a survivorship-biased member list, this is a hypothesis, not an established effect. Groups that led in 2017 to 2021 and then failed (Realty, Consumer Durables, Consumer Services, IT) are as numerous as those that persisted.

### Gaps
- Ten yearly observations cannot detect an effect smaller than about 3 percentage points per window on the NIFTY (standard deviation 4.1%, standard error 1.3%); a small true effect in either direction cannot be ruled out.
- The split and placebo tests share the survivorship-biased universe; they compare like with like but cannot remove the bias from absolute levels.
- Overlapping start dates are not independent (about 7 independent windows per year), so the percentile ranks are descriptive, not formal p-values.

## 6. How bad can it get inside the window?

### Takeaway
The NIFTY's worst windows were -4.51% (2023 and 2025) with an intra-window low 7.4% under the entry price; for stocks the typical window includes a dip of about 8% below the entry price, and in the 2025 window 80% of stocks were more than 10% under water at some point and 41% more than 20%. The in-sample "most consistent" names fell 10.9% as a basket in the 2025 window, with only 2 of 25 up.

### Cited Findings
- Per-year path risk (worst low = lowest intraday low versus the entry close; drawdown = worst peak-to-trough on closes inside the window) — [out_main.txt, section F][S1]

| Budget | NIFTY return | NIFTY worst low vs entry | NIFTY max drawdown | Median stock worst low vs entry | Worst-decile stock low | Median stock max drawdown | Stocks more than 10% below entry at some point | More than 20% below |
|---|---|---|---|---|---|---|---|---|
| 2017 | +3.63 | -4.45 | -4.28 | -8.2 | -15.1 | -8.5 | 32% | 2% |
| 2018 | +6.83 | -2.40 | -1.25 | -5.5 | -11.1 | -9.6 | 14% | 2% |
| 2019 | +3.27 | -1.47 | -2.88 | -4.6 | -14.2 | -11.2 | 23% | 5% |
| 2020 | +0.21 | -0.88 | -3.24 | -4.2 | -10.7 | -7.8 | 12% | 2% |
| 2021 | +0.78 | -2.94 | -6.90 | -8.7 | -17.0 | -11.1 | 42% | 4% |
| 2022 | -1.01 | -6.32 | -6.59 | -9.9 | -18.1 | -12.2 | 49% | 7% |
| 2023 | -4.51 | -5.90 | -5.66 | -10.8 | -20.3 | -12.3 | 55% | 11% |
| 2024 | +3.47 | -1.08 | -3.89 | -5.0 | -11.9 | -8.4 | 17% | 1% |
| 2025 | -4.51 | -7.44 | -7.83 | -18.2 | -28.6 | -18.7 | 80% | 41% |
| 2026 | -2.01 | -3.56 | -4.86 | -8.1 | -17.9 | -12.1 | 40% | 7% |

- NIFTY across the 10 windows: median worst low -3.25% below entry (worst -7.44%, 2025); median max drawdown -4.57% (worst -7.83%, 2025) — [out_main.txt, section F][S1]
- All 3,968 stock-years: median worst low -7.9% below entry (mean -9.5%, worst decile -19.2%, worst 1% -34.8%); median max drawdown -11.0% (worst decile -20.9%); 37.6% of stock-years were more than 10% below entry at some point and 8.8% more than 20% — [out_main.txt, section F][S1]
- Final-return distribution of stock-years: 1st percentile -26.9%, 5th -17.4%, 10th -13.2%, 25th -6.7%, 75th +7.9%, 90th +17.6%; 15.4% of stock-years lost more than 10% and 3.0% more than 20% — [out_main.txt, section F][S1]
- Worst single stock-windows: RPOWER -46.2% (2020), PAYTM -42.5% (2022), ATGL -41.8% (2023), ADANIGREEN -40.4% (2023), DIVISLAB -39.7% (2017), HEGAM -39.5% (2019), ZEEL -39.5% (2024), WHIRLPOOL -39.3% (2025), NETWEB -38.5% (2025), ETERNAL -38.2% (2022) — [out_main.txt, section F][S1]
- The 25 most consistent names (in-sample): worst years are concentrated in the 2025 window (18 of the 25 have 2025 as their worst year), for example SIEMENS -22.6%, RECLTD -20.2%, ANANTRAJ -19.2%, GPIL -18.7%, HINDCOPPER -18.3%, JINDALSTEL -18.2%, NMDC -17.9%, ECLERX -16.9%, TITAGARH -16.1%; outside 2025, MAHABANK -23.5% (2018), ASHOKLEY -19.1% (2019), INTELLECT -17.7% (2017), JSL -13.6% (2019). Median worst low across their 250 stock-years: -6.9% below entry; 30% of those stock-years were more than 10% below entry at some point; worst intra-window lows include MAHABANK -29.3% (2021), SIEMENS -28.6% (2025), ANANTRAJ -27.8% (2025), RECLTD -27.2% (2025), GPIL -27.1% (2025) — [out_main.txt, section F][S1]
- Baskets, in-sample, 2025 window: top 25 by consistency -10.9% (2 of 25 up); top 25 by average -12.3% (1 of 25 up); average stock -9.68%; NIFTY -4.51% — [out_ex2024.txt][S6]

### Inferences
- A beginner holding a few mid- or small-cap names through this window should expect, in a typical year, to see each of them about 8% under the purchase price at some point, and in a bad year (one in ten here, 2025) most of them 15% to 30% under.
- The "consistent" names offered no protection in the one sharply falling window: they fell slightly more than the average stock and more than twice as much as the NIFTY.
- The drawdown figures are for stocks that survived to be in today's index; the true left tail for a 2016-vintage buyer was worse.

### Gaps
- No stop-loss or position-sizing rule was tested; the figures are for buy-and-hold over the window.
- Ten windows contain no market crash on the scale of March 2020 inside the December-to-January stretch, so the tail is under-sampled.

## 7. Where do the historically strongest names and sectors stand now (about 11:20 IST, 9 Dec 2026)?

### Takeaway
The NIFTY 50 is extended (7.7% above its 50-day and 8.0% above its 200-day average, 1.7% below its 52-week high, +8.5% in 3 months), while the median stock is 19.1% below its 52-week high and the in-sample "consistent" names are mostly beaten-down (13 of 25 below both averages and more than 20% off the high; 3 extended). In this window's history, beaten-down stocks did worse than extended ones in 7 of 9 years, so "cheap" has not been an advantage here.

### Cited Findings
- Data basis: Yahoo daily bars fetched at about 11:20 IST on 9 Dec 2026 for all 497 symbols; the last bar (9 Dec) is an in-progress session and is used as "now"; Yahoo omitted the 8 Dec bar for 191 of 497 symbols. 52-week high = highest daily high of the last 252 sessions. The TRENT (2026-01-01), VEDL (2026-04-30), HEGAM (2026-09-07) and TMPV (2025-10-14) breaks were neutralised as in section 1; a -36% one-day move in POLICYBZR on 2026-09-24 (27 million shares) was left as real — [out_standing.txt][S5]
- Labels are mechanical descriptions, not views: "extended" = above both the 50-day and 200-day averages and within 10% of the 52-week high; "beaten-down" = below both averages and more than 20% under the high; "mixed" = anything else — [standing.py][S5]
- Market: NIFTY 50 at 25,926.8: +7.7% vs 50-day, +8.0% vs 200-day, -1.7% vs 52-week high, +8.5% over 3 months, +3.6% over 1 month, -1.1% over 12 months. NIFTY 500: +6.1%, +6.3%, -0.6%, +4.4%, +3.5%, +1.4%. Median of 495 stocks: +2.5% vs 50-day, +0.1% vs 200-day, -19.1% vs 52-week high, -2.5% over 3 months; 244 of 488 above the 200-day average; labels: 135 extended, 153 beaten-down, 200 mixed, 7 with too little history — [out_standing.txt][S5]
- The 25 most consistent names in-sample (section 4), standing now — [out_standing.txt][S5]

| Symbol | In-sample years up | Last price | vs 50-day avg | vs 200-day avg | vs 52-week high | 3-month return | 1-month return | 12-month return | Label |
|---|---|---|---|---|---|---|---|---|---|
| FACT | 9/10 | 782.2 | +4.5 | -3.9 | -26.1 | -2.2 | +3.0 | -10.7 | mixed |
| CHAMBLFERT | 9/10 | 354.8 | -6.1 | -17.3 | -28.7 | -15.3 | -7.8 | -19.7 | beaten-down |
| ECLERX | 9/10 | 1,597.0 | -6.0 | -3.6 | -36.1 | -16.2 | -0.2 | -31.9 | beaten-down |
| IRB | 8/10 | 16.7 | -3.3 | -15.3 | -30.4 | -15.2 | -2.1 | -22.7 | beaten-down |
| TMPV | 8/10 | 261.5 | -4.5 | -19.6 | -35.9 | -16.0 | -10.4 | -28.1 | beaten-down |
| ANANTRAJ | 8/10 | 453.5 | -8.3 | -14.7 | -30.1 | -27.5 | +1.8 | -20.8 | beaten-down |
| JSL | 8/10 | 707.4 | -1.2 | -2.9 | -20.0 | -4.2 | +3.1 | -8.3 | mixed |
| GPIL | 8/10 | 212.3 | +0.7 | -15.5 | -33.7 | -11.5 | +2.5 | -9.7 | mixed |
| HCLTECH | 8/10 | 1,565.3 | +14.5 | +20.9 | -12.1 | +21.0 | +8.7 | -4.7 | mixed |
| RECLTD | 8/10 | 295.8 | -0.8 | -11.2 | -23.7 | -5.7 | +0.0 | -18.1 | beaten-down |
| TITAGARH | 8/10 | 725.6 | -1.6 | -6.8 | -25.3 | -16.8 | +7.0 | -11.8 | beaten-down |
| TCS | 8/10 | 2,688.0 | +12.0 | +14.1 | -19.8 | +16.7 | +7.6 | -14.2 | mixed |
| MANAPPURAM | 7/10 | 271.9 | -9.0 | -12.1 | -28.8 | -20.0 | -16.5 | -3.7 | beaten-down |
| MPHASIS | 7/10 | 2,463.9 | +1.5 | +5.6 | -17.2 | +1.7 | -2.2 | -13.0 | mixed |
| SUNPHARMA | 7/10 | 1,923.6 | +5.2 | +4.9 | -6.0 | +0.4 | +5.2 | +5.0 | extended |
| SIEMENS | 7/10 | 3,674.2 | +2.0 | +1.5 | -11.5 | -7.6 | +3.2 | +11.4 | mixed |
| SAIL | 7/10 | 161.9 | -4.1 | -6.4 | -22.8 | -17.7 | -5.7 | +19.9 | beaten-down |
| INTELLECT | 7/10 | 560.2 | -2.6 | -16.9 | -50.2 | -18.4 | +8.8 | -49.4 | beaten-down |
| MAHABANK | 7/10 | 105.3 | +20.2 | +30.6 | -0.0 | +22.5 | +21.1 | +82.6 | extended |
| HSCL | 7/10 | 606.9 | +3.7 | +0.2 | -25.9 | -9.6 | +6.8 | +38.8 | mixed |
| NMDC | 7/10 | 67.8 | -3.3 | -16.5 | -30.5 | -20.0 | -3.7 | -10.1 | beaten-down |
| JINDALSTEL | 7/10 | 1,146.5 | +4.3 | +0.5 | -12.2 | -1.6 | -1.6 | +9.4 | mixed |
| FEDERALBNK | 7/10 | 358.6 | +4.2 | +11.8 | -5.1 | +4.1 | +5.9 | +39.0 | extended |
| HINDCOPPER | 7/10 | 402.4 | -7.1 | -20.0 | -47.1 | -22.9 | -4.5 | +18.6 | beaten-down |
| ASHOKLEY | 7/10 | 150.8 | -2.0 | -8.2 | -30.0 | -10.8 | -12.4 | -5.9 | beaten-down |

- Summary of those 25: 13 beaten-down, 9 mixed, 3 extended (SUNPHARMA, MAHABANK, FEDERALBNK); median -6.4% vs 200-day average, -25.9% vs 52-week high, -10.8% over 3 months — [out_standing.txt][S5]
- The 25 highest-average names in-sample (section 4), standing now: 14 beaten-down, 9 mixed, 2 extended (BBOX: +43.1% vs 200-day, -3.2% vs high, +56.2% in 3 months; CUPID: +113.8% vs 200-day, -0.3% vs high, +63.3% in 3 months, +562.5% in 12 months); median -15.3% vs 200-day, -33.7% vs high, -15.2% over 3 months. Furthest below their highs: IFCI -48.3%, JPPOWER -47.2%, HINDCOPPER -47.1%, SUZLON -42.4%, JWL -42.1%, GALLANTT -40.7% — [out_standing.txt][S5]
- Groups now (medians across members) — [out_standing.txt][S5]

| Group | Members | Median vs 50-day | Median vs 200-day | Above 200-day | Median vs 52-week high | Median 3-month | Median 1-month | Within 10% of high | More than 20% below high |
|---|---|---|---|---|---|---|---|---|---|
| Metals & Mining | 18 with history | -3.2 | -8.2 | 2/18 | -26.4 | -12.2 | -4.2 | 1/18 | 15/18 |
| Information Technology | 24 | +9.0 | +7.3 | 18/24 | -19.8 | +4.5 | +5.8 | 6/24 | 11/24 |
| Construction | 13 | -1.9 | -13.5 | 4/13 | -30.4 | -11.5 | -2.1 | 2/13 | 10/13 |
| Chemicals | 26 | +3.7 | +0.1 | 14/26 | -20.0 | -5.2 | +4.2 | 6/26 | 13/26 |
| Capital Goods | 69 | -1.2 | -4.2 | 25/69 | -24.6 | -8.6 | +3.0 | 14/69 | 40/69 |
| Realty | 11 | +6.8 | +9.7 | 8/11 | -15.5 | +0.6 | +6.2 | 3/11 | 3/11 |
| Healthcare | 44 | +8.8 | +11.3 | 36/44 | -6.8 | +7.3 | +6.4 | 29/44 | 5/44 |
| Automobile & Auto Components | 40 | +4.4 | +3.5 | 24/40 | -15.4 | +1.7 | +3.5 | 12/40 | 14/40 |
| Financial Services | 98 | +2.3 | -0.1 | 49/98 | -18.7 | -3.8 | +1.5 | 28/98 | 47/98 |
| Fast Moving Consumer Goods | 28 | +3.8 | -2.7 | 11/28 | -21.1 | +2.5 | +3.4 | 6/28 | 15/28 |
| Consumer Durables | 16 | +2.9 | -0.2 | 8/16 | -17.4 | -3.8 | -1.3 | 4/16 | 8/16 |
| Consumer Services | 23 | +3.5 | +8.8 | 15/23 | -14.4 | -3.1 | +3.2 | 9/23 | 11/23 |
| Oil, Gas & Consumable Fuels | 18 | -0.8 | -1.5 | 8/18 | -21.2 | -3.1 | -2.0 | 5/18 | 10/18 |
| Power | 17 | -3.2 | -8.1 | 2/17 | -27.0 | -8.5 | -3.5 | 1/17 | 14/17 |
| Construction Materials | 11 | -0.1 | -3.8 | 4/11 | -16.7 | -5.9 | -3.2 | 2/11 | 5/11 |
| Services | 13 | +3.6 | +8.9 | 8/13 | -14.7 | +0.4 | -0.2 | 4/13 | 5/13 |
| Telecommunication | 9 | -1.5 | -4.5 | 2/9 | -21.7 | -2.5 | -2.1 | 1/9 | 6/9 |
| Textiles | 5 | +9.9 | +4.8 | 3/5 | -17.6 | +5.5 | +6.6 | 2/5 | 2/5 |
| Media | 4 | +0.7 | +0.8 | 2/4 | -22.2 | +6.5 | +7.0 | 2/4 | 2/4 |
| Theme: Railways | 10 | -1.5 | -12.9 | 1/10 | -38.0 | -11.1 | -0.4 | 1/10 | 9/10 |
| Theme: Fertilisers / agri | 9 | -1.8 | -7.2 | 3/9 | -28.7 | -12.1 | +3.1 | 0/9 | 7/9 |
| Theme: PSU non-bank | 48 | -1.1 | -8.9 | 12/48 | -26.5 | -8.9 | -2.1 | 7/48 | 37/48 |
| Theme: Defence | 11 | +6.5 | +14.6 | 7/11 | -12.2 | +2.6 | +9.0 | 4/11 | 4/11 |
| Theme: Capital goods / infra | 32 | -1.5 | -0.6 | 13/32 | -22.4 | -6.4 | +0.7 | 6/32 | 17/32 |
| Theme: PSU banks | 11 | +10.0 | +8.7 | 9/11 | -8.2 | +11.5 | +11.6 | 7/11 | 2/11 |
| Theme: Power financiers | 3 | -0.8 | -11.2 | 1/3 | -23.7 | -5.7 | +0.0 | 0/3 | 2/3 |
| Theme: Cement | 10 | -0.1 | -7.0 | 3/10 | -26.0 | -3.4 | -3.2 | 1/10 | 5/10 |
| Theme: FMCG | 28 | +3.8 | -2.7 | 11/28 | -21.1 | +2.5 | +3.4 | 6/28 | 15/28 |
| Theme: Realty | 11 | +6.8 | +9.7 | 8/11 | -15.5 | +0.6 | +6.2 | 3/11 | 3/11 |
| Theme: Housing finance | 10 | -3.2 | -11.4 | 2/10 | -27.2 | -13.8 | -2.2 | 2/10 | 8/10 |

- Does starting "cheap" help in this window? Stocks sorted into fifths at the entry close, Budgets 2018 to 2026 (9 years, 323 to 471 stocks a year), average return to the last pre-Budget close. By distance below the 52-week high, most beaten-down fifth to least: +0.85, +0.98, +1.46, +2.54, +3.00; the most beaten-down fifth beat the least in 2 of 9 years. By price versus 200-day average, lowest to highest: +0.37, +0.11, +1.14, +2.74, +4.51 (2 of 9). By prior 3-month return, worst to best: +0.91, +0.23, +1.01, +2.19, +4.29 (2 of 9). The one year the beaten-down fifth won clearly was 2025 (by 4.5 to 8.1 points), when everything fell — [out_extra.txt][S4]

### Inferences
- The groups that led the window in-sample (Metals & Mining, Railways, Fertilisers, Construction, PSU non-bank, Capital Goods) are today the weakest on trend: 2 of 18 metals names, 1 of 10 railway names and 12 of 48 PSU names are above their 200-day averages, and their median 3-month returns are -9% to -12%. The groups that are extended today (Healthcare, PSU banks, Defence, IT, Realty) are, apart from IT, ones with little or no in-sample edge over the average stock in this window.
- Large caps are carrying the index: the NIFTY is within 2% of its high while the median stock is 19% below its own. A reader looking at the NIFTY alone would call the market extended; a reader looking at the historically strong names would call them beaten-down. Both are accurate.
- History in this window gives no support to the idea that the beaten-down state of the "strong" names makes a bounce more likely: stocks that entered the window weak have done worse than stocks that entered strong in 7 of 9 years. That is the ordinary momentum effect, measured on a survivorship-biased list, and is not a forecast either.
- Nothing in sections 2 to 6 gives a basis for expecting these names to rise between now and 1 Feb 2027; the in-sample record did not carry forward when tested.

### Gaps
- "Now" is an in-progress bar on 9 Dec 2026; the close on the actual entry day will differ, and for 191 symbols the previous completed bar in the pull is 7 Dec.
- No valuation data (earnings, book value) is in the cache, so "cheap" here means only price relative to its own recent history.
- Reasons for the current weakness in metals, railways, PSUs and fertilisers are not in the price data; other researchers cover news and Budget 2027 expectations.

[S0]: /tmp/claude-0/-home-user-test/6f4570fc-10b3-59db-9ffe-f3f8187f399a/scratchpad/budget/core.py
[S1]: /tmp/claude-0/-home-user-test/6f4570fc-10b3-59db-9ffe-f3f8187f399a/scratchpad/budget/out_main.txt
[S2]: /tmp/claude-0/-home-user-test/6f4570fc-10b3-59db-9ffe-f3f8187f399a/scratchpad/budget/out_placebo.txt
[S3]: /tmp/claude-0/-home-user-test/6f4570fc-10b3-59db-9ffe-f3f8187f399a/scratchpad/budget/out_sector_placebo.txt
[S4]: /tmp/claude-0/-home-user-test/6f4570fc-10b3-59db-9ffe-f3f8187f399a/scratchpad/budget/out_extra.txt
[S5]: /tmp/claude-0/-home-user-test/6f4570fc-10b3-59db-9ffe-f3f8187f399a/scratchpad/budget/out_standing.txt
[S6]: /tmp/claude-0/-home-user-test/6f4570fc-10b3-59db-9ffe-f3f8187f399a/scratchpad/budget/out_ex2024.txt
[S7]: /root/.claude/uploads/6f4570fc-10b3-59db-9ffe-f3f8187f399a/b402a719-ind_nifty500list.csv
