# Your Alarm Clock Writes Your Excuse Note

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/viseweb3/alarmexcuse-makefun-20261227/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/viseweb3/alarmexcuse-makefun-20261227/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)

Entry for the make.fun bounty above, by @oxcaleeev. `main.py` writes the
entry text to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default `/output`),
with no trailing newline.

> Dear boss: I rang at six, he negotiated like a hostage, and my snooze button—an enabler I never asked for—signed the treaty at 6:27.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The entry is 132 characters, inside the 200-character limit.

MIT licensed; see `LICENSE`.
