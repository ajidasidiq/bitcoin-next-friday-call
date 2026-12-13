# Bitcoin Next Friday Call

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/ajidasidiq/bitcoin-next-friday-call/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/ajidasidiq/bitcoin-next-friday-call/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

One number, one reason: an entry for the make.fun bounty
[Bitcoin Next Friday: One Number, One Reason](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c).

## The call

> Bitcoin closes Friday, Dec. 18 at $46,850: spot ETF outflows resumed after the Fed's Dec. 9 hike, $197M left Friday, and thin holiday trading won't absorb it.

Bitcoin traded near $47,850 on Sunday, Dec. 13, 2026, still well below the
$50,000 level it lost after the Federal Reserve raised rates on Dec. 9.
U.S. spot Bitcoin ETFs took money in early that week, then turned back to
outflows on Dec. 10 and Dec. 11, with about $197M leaving on the Friday.
With trading thinning out ahead of the holidays, there is little fresh
buying to soak up more ETF selling, so the call is for a softer close the
following Friday rather than a recovery.

## Run it

```sh
python3 main.py
```

That writes the one-line call to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT, see [LICENSE](LICENSE).
