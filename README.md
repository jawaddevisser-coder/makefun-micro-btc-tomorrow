[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/jawaddevisser-coder/makefun-micro-btc-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/jawaddevisser-coder/makefun-micro-btc-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

A tiny stdlib-only Python program that writes one sharp BTC price call for tomorrow (9 Dec 2026) to `/output/entry.txt`: a committed direction with an exact target, the key catalyst, and an exact invalidation level.

The call:

> Tomorrow BTC rallies to $49,300 as traders front-run the Fed's rate decision and dip-buyers keep pressing after the $40,864 washout; the call is dead if BTC closes below $45,800.

## Run

```sh
python3 main.py
```

The program tries `MAKEFUN_OUTPUT_DIR/entry.txt` first, then `/output/entry.txt`, then a fallback next to the script. It never writes into the repository folder first.
