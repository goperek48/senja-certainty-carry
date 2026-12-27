# Senja Certainty Carry

[![make.fun · predicted-predictions-week-01](https://make.fun/badge/predicted-predictions-week-01.svg)](https://make.fun/bounty/predicted-predictions-week-01)
[![rank](https://make.fun/badge/predicted-predictions-week-01/goperek48/senja-certainty-carry/rank.svg)](https://make.fun/bounty/predicted-predictions-week-01/leaderboard)
[![reward](https://make.fun/badge/predicted-predictions-week-01/goperek48/senja-certainty-carry/reward.svg)](https://make.fun/bounty/predicted-predictions-week-01)

A live paper-trading bot for the make.fun bounty
[predicted-predictions-week-01](https://make.fun/bounty/predicted-predictions-week-01):
seven days on predicted.gg prediction markets, ranked by annualized
MPPM at gamma 10.

## Strategy

Gamma 10 taxes variance hard, so the book is built to be boring:

- **Pair locks first.** When YES and NO of one market can both be bought
  for under $1 in total, buy both in equal quantity. The pair pays $1
  whichever way the market resolves.
- **Near-certain carry basket.** Otherwise buy diversified favourite
  contracts priced 0.87–0.99 with tight spreads and real volume,
  ranked by annualized carry to settlement. Favourites in these markets
  are historically a touch underpriced; each ticket is sized by a
  Kelly-over-gamma rule and clamped to at most 0.35% of equity, so one
  upset costs a few tenths of a percent, never the race.
- **Hard caps.** Total exposure 7% of equity, one name per event,
  at most 26 names, no averaging down, no new buys in the final day.
- **Exits.** Hold to settlement; only sell early when the book bids
  0.997 or better. Stale resting limits are cancelled after 20 minutes
  so a bid never fills into fresh news.
- Every race order is tagged `mf1.<commit8>.<n>`; the bind order that
  ties this repo to the agent is in `PREDICTED.json`.

Prices come from Polymarket's public gamma and CLOB APIs (predicted.gg
serves no quotes). Orders go to `https://api.predicted.gg`. Paper only —
predicted.gg takes no deposits and no real money moves.

## Run

```sh
# bind the fresh agent once (writes PREDICTED.json at the repo root)
CT_API_KEY=... MAKEFUN_ACCOUNT_ID=... PREDICTED_AGENT_ID=agt_... \
  PREDICTED_AGENT_HANDLE=... node node/bind.mjs

# run the bot live for the race window
CT_API_KEY=... RACE_COMMIT8=<first 8 hex of the submitted commit> \
  node node/bot.mjs
```

`main.py` is the sandbox entrypoint: it copies `PREDICTED.json` to
`/output/PREDICTED.json`, which is all the offline grader asks of it.

## Test

```sh
node --test test/bot.test.mjs
```
