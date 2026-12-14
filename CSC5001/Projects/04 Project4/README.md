# CSC5001 Coding Project 4 — Problem A (Courier Workload Balancing)

Student: Yuxuan LIU (226040546)

## Contents

| Path | What it is |
|---|---|
| `report.pdf` | the report |
| `A.py` | the solution; reads one instance from stdin, writes the makespan and the assignment |
| `data/` | the supplied instances (`A-sample-1.in`, `A-sample-2.in`, `A-practice.in`, `A-scale.in`) and their `.out` files |
| `my-test.in` | my own test instance (optimum 10, derived in the report) |
| `*.actual` | the outputs `A.py` produced on those inputs |
| `tools/check.py` | the checker shipped with the project, unchanged |
| `scale_experiment.py` | end-to-end timings, 5 repetitions, median |
| `measure_inproc.py` | solve-only timings inside a single process |

## Running

From this directory:

```
python A.py < data/A-sample-1.in > A-sample-1.actual
python tools/check.py data/A-sample-1.in A-sample-1.actual
```

The same pattern works for the other inputs; for `my-test.in` pass `--opt 10` to the checker.

## Environment

Python 3.12.7, standard library only (`sys`, `heapq`). No build step.
