
# 3110-LHDiff

Created for the final project of COMP-3110 at the University of Windsor.

This project implements a line tracking tool based on LHDiff. It compares two versions of a source file to identify unchanged, modified, added, deleted and split lines.

## Requirements

- Python 3
- No additional libraries are required for the main program.

## How to Run

Download or clone the repository and open a terminal in the project folder.

Run the program using the two example Java files provided:

```bash
python main.py examples/old.java examples/new.java
```

To compare other files, replace the two file paths with your own.

The output shows the original line number, corresponding new line number(s), type of change and similarity score.

## Similarity Threshold

The default similarity threshold is 0.55. It can be changed using the `--threshold` argument:

```bash
python main.py examples/old.java examples/new.java --threshold 0.7
```

A higher threshold makes the matching process more restrictive.

## Exporting Results

The results can be saved as a JSON or CSV file.

```bash
python main.py examples/old.java examples/new.java --export results/output.json
```

```bash
python main.py examples/old.java examples/new.java --export results/output.csv
```

## Running Tests

To run the unit tests:

```bash
python -m unittest discover -s tests -v
```

## Project Structure

- `src/` - Line tracking implementation.
- `examples/` - Sample files used for comparison.
- `tests/` - Unit tests.
- `results/` - Exported results.
- `main.py` - Entry point for running the program.
