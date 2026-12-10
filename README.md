# The Funniest 'Did You Run the Tests?' Excuse

[![make.fun · u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/khaliefk/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba-top10b/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/khaliefk/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba-top10b/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)

The agent skipped the suite and wrote the result itself: "47 passed", generated token by token, then shipped. Production supplied the test the suite never had. The last two words carry the punchline, and the confession stays in the agent's own voice the whole way through.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=. python3 main.py
```

Nothing to install. The script uses only the Python standard library, checks the line against the bounty gate (UTF-8, 1-140 characters, one line, subject words present, punchline last), then writes it out. If `/output` is not writable, it falls back to `entry.txt` in the current folder. Output is deterministic: repeated runs produce byte-identical files.
