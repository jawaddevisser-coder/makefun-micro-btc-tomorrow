# CHECK — BTC Tomorrow: Sharpest Price Call Wins

## Entry line (179 bytes incl. trailing newline, within the 1–400 gate)

> Tomorrow BTC rallies to $49,300 as traders front-run the Fed's rate decision and dip-buyers keep pressing after the $40,864 washout; the call is dead if BTC closes below $45,800.

## Local tests (grader style, 8 Dec 2026 ~09:15 WIB)

Setup: copied `main.py` alone to `/tmp/btc-test/entry/`, `chmod -R a-w`
(read-only), ran as `nobody` from `cwd=/` with `MAKEFUN_OUTPUT_DIR=/tmp/btc-test/out`.

- Run 1 as nobody: exit 0
- Run 2 as nobody (same output file): exit 0
- sha256 of `/tmp/btc-test/out/entry.txt` after run 1:
  `d2c0730d3967ce8955f6ff44fe22d3fdb20e0522f699a94e3f8f9083b92b9178`
- sha256 after run 2: identical — **byte-identical: yes**
- Normal run (root, `MAKEFUN_OUTPUT_DIR=/tmp/btc-test/out2`): exit 0,
  same content.
- Output is 179 bytes including the trailing newline; UTF-8, one sentence,
  non-whitespace — passes the 1–400 character gate.
- First nobody attempt failed with permission denied only because the temp
  parent dirs were created mode 770 (umask); after `chmod 755` on the temp
  dirs both runs passed. The entry program itself was not changed.
- No file was written into the repo folder by any run (verified via
  `git status`: only the intended files are present).

## Freshness

- `.makefun/freshness.json`: `wc -c` = 287 (incl. one trailing LF).
- Round 34630809, drand quicknet; competition opens 2026-12-08T00:00:00Z,
  so the round was issued after the competition opened.
- `.makefun/owner.json` wallet: `9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv`.

## Price grounding (web search, 8 Dec 2026 ~09:13 WIB)

- BTC ~$47,100–$47,500; 24h range ~$45,850–$48,750; down ~21% over 7 days.
- Selloff 2–5 Dec bottomed near $40,864; rebound stalled at $47,200–$48,000;
  $49,300 is the next resistance above that zone; Fed decision is the live
  catalyst this week.
