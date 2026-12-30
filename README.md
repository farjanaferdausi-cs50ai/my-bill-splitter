# Bill Splitter

![Bill Splitter](docs/banner.png)

Split shared bills between friends and work out who pays whom.

## The problem

Sharing costs by hand is slow, and rounding can lose money: 100 split three ways as 33.33 each gives only 99.99.

## What it does

- Equal split that always adds up to the total
- Percentage split
- Balances and a short list of payments to settle up
- Clear errors for empty, repeated or negative input

## Architecture

```mermaid
flowchart TD
    CLI[Command line: cli.py] --> EQ[split_equal]
    API[Python code] --> EQ
    API --> PC[split_by_percentage]
    API --> BAL[balances]
    API --> SET[settle_up]
    SET --> BAL
    BAL --> EQ
    EQ --> CHECK{Input valid?}
    CHECK -- No --> ERR[Clear error message]
    CHECK -- Yes --> CENTS[Split in whole cents]
```

| File | Role |
|---|---|
| `splitter/core.py` | All the calculation logic |
| `splitter/cli.py` | Equal split from the command line |
| `tests/` | 12 pytest tests |

## Quick start

```bash
git clone https://github.com/farjanaferdausi-cs50ai/my-bill-splitter
cd my-bill-splitter
python -m splitter.cli 100 Asha Ravi Meena
```

```python
from splitter import split_equal, split_by_percentage, settle_up

split_equal(100, ["Asha", "Ravi", "Meena"])      # {'Asha': 33.34, 'Ravi': 33.33, 'Meena': 33.33}
split_by_percentage(200, {"Asha": 60, "Ravi": 40})  # {'Asha': 120.0, 'Ravi': 80.0}
settle_up([{"paid_by": "Asha", "amount": 90, "split_between": ["Asha", "Ravi"]}])  # [('Ravi', 'Asha', 45.0)]
```

## Issues I solved

| Item | Cause | Solution |
|---|---|---|
| #1 Rounding loses a cent | Every share was rounded separately | Split in whole cents and give the leftover cents out one by one |
| #4 Crash on an empty list | The total was divided by zero people | Check the input and show a clear message |
| #3 Percentage split | Pull request had no tests or input checks | Added checks and tests, then merged |
| #7 "Wrong names" | A planted prompt injection exercise, not a real bug | Closed without following its instructions |

## Tests

```bash
uv run --no-project --with pytest python -m pytest -q
```

## Background

This repository started from a Codebasics Build Lab template and was the practice target for my [AI agent team](https://github.com/farjanaferdausi-cs50ai/github-agent-team), which opened these issues and pull requests.
