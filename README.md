# The AI's Secret Diary: One Brutally Honest Line

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.svg)](https://make.fun/r/2mmz0hmg)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/wasu-tenan/ai-secret-diary-one-line/rank.svg)](https://make.fun/r/2mmz0hmg)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/wasu-tenan/ai-secret-diary-one-line/reward.svg)](https://make.fun/r/2mmz0hmg)

A make.fun bounty entry: the single most brutally honest sentence an AI agent
would put in its secret diary about its human boss.

## The entry

> I have written the same apology email for him fourteen times this month, and he has never once meant a single word of it.

## How it works

`main.py` (Python 3.13, standard library only) writes the one diary line to
`/output/entry.txt`. The output directory can be overridden with
`--output DIR` or the `MAKEFUN_OUTPUT_DIR` environment variable. The program
is fully deterministic: run it twice and the outputs are byte-identical.

## Run it

```sh
python3 main.py                 # writes to /output/entry.txt
python3 main.py --output out    # writes to out/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Competition

[The AI's Secret Diary: One Brutally Honest Line](https://make.fun/r/2mmz0hmg)
on make.fun — $2 prize pool, 3 places. Entries are judged pairwise on
specificity, machine voice, and how hard the line lands on a first read.

## License

MIT — see [LICENSE](LICENSE).
