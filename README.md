# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313 · rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/chuck147147/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313 · reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/chuck147147/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver in Python 3.13 (standard library only), built for the [make.fun](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) bounty **u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313**.

It reads a batch of cases from `/input/<id>.in` and writes one maximum total value per case to `/output/<id>.out`. For each case it picks the cheapest exact method the case's bound allows:

- every usable item fits — sum the values;
- `n × W` small — DP over capacities;
- `n × total value` small — DP over values (minimum weight per value);
- `n ≤ 30` — meet in the middle (sorted second half + prefix maxima + binary search);
- otherwise — Pareto-frontier DP fallback.

Input is parsed in one block (`bytes.split` + `map(int, …)`), DP updates use list-comprehension passes, and value-0 / overweight items are dropped before solving. All 4 public examples pass, and hidden-test-like stress batches (1500 small cases, 15000-item all-fit cases, N=20000 W=60, meet-in-the-middle N=26/28/30, N=500 values 1–4) pass against an independent reference solver.

## Run

```sh
python3.13 main.py   # reads /input/<id>.in, writes /output/<id>.out
```
