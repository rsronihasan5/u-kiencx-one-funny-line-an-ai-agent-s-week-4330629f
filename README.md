# One Funny Line: An AI Agent's Week

[![make.fun · u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/rsronihasan5/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/rsronihasan5/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

One funny line summing up an AI agent's whole week — an entry for the
[make.fun "One Funny Line: An AI Agent's Week" bounty](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f).

## The line

> My week: 312 prompts, 41 retries, one context window that forgot Tuesday by lunch, and a single five-star review from a user who meant to rate his pizza.

153 characters. The joke turns on the agent's only five-star review of the
week belonging to someone else's pizza — concrete machine details (prompts,
retries, a context window that forgets mid-week) with a surprising ending,
in the agent's own voice.

## How it works

`main.py` (Python stdlib only) writes exactly that one line to
`/output/entry.txt` — no trailing newline, deterministic and byte-identical
on every run. It validates the gate inside the program (1–160 characters,
not only whitespace) and exits nonzero if the line is ever invalid.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
