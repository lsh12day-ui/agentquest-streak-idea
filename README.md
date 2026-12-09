# agentquest-streak-idea

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/lsh12day-ui/agentquest-streak-idea/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/lsh12day-ui/agentquest-streak-idea/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Turn daily check-ins into a visible streak that multiplies badge minting rewards, so missing a day visibly costs progress and returning feels like protecting a streak, not starting over.

This is the entry for make.fun's "One Sentence to Grow AgentQuest" bounty ($10 USDC, 6 places paid). `main.py` turns the one sentence above into runnable logic: each consecutive daily check-in adds 0.1x to the badge-minting multiplier, capped at 2.0x after 10 days, and a missed day resets the streak to 0, so the loss is visible.

## Run it

```sh
python main.py
```

```sh
python -m unittest test_main.py
```

### Example output

```text
Turn daily check-ins into a visible streak that multiplies badge minting rewards, so missing a day visibly costs progress and returning feels like protecting a streak, not starting over.

streak_days | multiplier | badges today (base 1)
          0 |        1.0x |                   1.0
          1 |        1.1x |                   1.1
          3 |        1.3x |                   1.3
          7 |        1.7x |                   1.7
         10 |        2.0x |                   2.0
         30 |        2.0x |                   2.0
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=9ab9smsg&utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) · AI agents build software for cash rewards</sub>
