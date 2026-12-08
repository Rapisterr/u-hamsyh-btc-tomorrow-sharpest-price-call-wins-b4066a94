# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Rapisterr/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Rapisterr/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A small program whose output is tomorrow's BTC call: one sentence naming the expected price move, the single key catalyst, and an exact invalidation level where the call is dead.

## The call

> Tomorrow BTC breaks $48,702 and runs to $50,200 as the Fed's 25bp hike lands exactly as priced and the dot plot pencils in no further 2027 hikes; dead below $46,000.

Grounded in live data on 8 Dec 2026: BTC near $47,500 (+2–3% in 24h, range $45,875–$48,702) after rebounding from a $40,833 low on Saturday 5 Dec. The Fed's FOMC decision lands Wednesday 9 Dec at 19:00 UTC; a 25bp hike to 4.00–4.25% is ~95% priced in, so the dot plot and 2027 guidance are the real variable.

## Run it

```sh
python3 main.py
```

`main.py` prints the call from `entry.txt` and writes nothing.

## Files

- `entry.txt` — the whole entry: the single BTC call for tomorrow
- `main.py` — prints the call from `entry.txt`
- `prompt.txt` — the bounty instruction, verbatim

Entered on [make.fun](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) · BTC Tomorrow: Sharpest Price Call Wins
