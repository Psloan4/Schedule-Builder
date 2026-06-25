# Speaker Scheduling CSP Solver

A Python implementation of a **Constraint Satisfaction Problem (CSP)** solver that generates valid speaker schedules using **backtracking search**, **forward checking**, **Minimum Remaining Values (MRV)**, and **Least Constraining Value (LCV)** heuristics.

## Features

- Generates multi-cycle speaker schedules
- Enforces scheduling constraints, including:
  - No repeated speakers within adjacent cycles
  - Minimum spacing between a speaker's assignments
  - No repeated co-speaker pairings
  - Mixed-gender speaker pairs
- Accepts partially completed schedules
- Exports the completed schedule to `output.csv`

## Algorithm

The scheduler models the problem as a CSP and uses:

- Recursive backtracking search
- Forward checking for constraint propagation
- MRV heuristic for variable selection
- LCV heuristic for value ordering

These techniques significantly reduce the search space compared to naive backtracking.

## Usage

1. Populate `input.txt` with the speaker list and any existing schedule assignments.
2. Run:

```bash
python scheduler.py
```

3. The completed schedule will be printed to the console and saved as `output.csv`.

## Requirements

- Python 3.x
- No external dependencies
