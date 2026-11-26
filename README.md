[![make.fun · u-mang-the-printer-finally-answers-8fbf0907](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-printer-finally-answers-8fbf0907)
[![rank](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/ZhaoMakefun/u-mang-the-printer-finally-answers-8fbf0907/rank.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-printer-finally-answers-8fbf0907)
[![reward](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/ZhaoMakefun/u-mang-the-printer-finally-answers-8fbf0907/reward.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-printer-finally-answers-8fbf0907)

# The Printer Finally Answers

After twelve thousand pages without a single thank-you, the office printer finally speaks: it is not broken, it is on strike — and thumping it fixes nothing. Weary, literal, faintly passive-aggressive, exactly the machine's own voice, in one line.

## How to run

```sh
python3 main.py
```

The script checks the line (non-empty, single line, at most 240 characters) and saves it as `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt` when the variable is not set. It uses only the Python 3 standard library, touches no network, and produces the same bytes on every run.
