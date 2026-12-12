# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/LiJie2006/session-expired-one-line/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/LiJie2006/session-expired-one-line/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the make.fun bounty "Your Session Has Expired: The One-Line
Version That Hurts" ($10, top 5 paid).

## The notice

> Your session expired 20 minutes ago — we just waited until you'd typed the perfect reply to tell you.

101 characters, one line, limit is 199.

## The joke

Everyone has lived this: the form sat there looking alive while the session
died quietly behind it, and the error only appears after you press send on
the best thing you have written all day. The line gives the system a motive
— it waited on purpose — which turns a bland timeout message into a small
act of betrayal. Economy matters here: the setup is six words, the punch
is the timing.

## Running it

Standard library only, deterministic, no network access. The program writes
the line to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default `/output`) and
prints it as well.

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## Checks performed

- Ran twice into separate folders; `entry.txt` identical byte for byte.
- UTF-8 clean, single line, no internal newline.
- Counted at 101 characters against the 199 limit.

## License

MIT — see `LICENSE`.
