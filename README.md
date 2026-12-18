
# 3110-LHDiff

Created for the final project of COMP-3110 at the University of Windsor.

This project implements a line tracking tool based on LHDiff. It compares two versions of a source file to identify unchanged, modified, added, deleted and split lines.

## Requirements

- Python 3.10 or later
- Git (required for the bonus implementation)
- RapidFuzz (optional, improves performance)

No additional libraries are required to run the main program.

**IMPORTANT: All commands below use `python`. If the `python` command is not recognized, replace it with `py` on Windows or `python3` on Linux and macOS. Make sure Python 3.10 or later is installed before running the program.**

## Installation

Download or clone the repository and open a terminal in the project folder.
To install the optional dependencies:

```bash
python -m pip install -r requirements.txt
```

## How to Run

Run the program using the two example Java files provided:

```bash
python main.py examples/old.java examples/new.java
```

To compare other files, replace the two file paths with your own.

The output shows the original line number, corresponding new line number(s), type of change and similarity score.
Deleted lines are represented by -1.

## Dataset Evaluation

To evaluate the instructor-provided dataset:

```bash
python evaluate.py --dataset eclipseTest
```

To evaluate our contributed dataset:

```bash
python evaluate.py --dataset dataset
```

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

## Bonus Implementation

To identify potential bug-introducing commits:

```bash
python bug_analysis.py "path/to/repository"
```

To run the bonus evaluation:

```bash
python evaluate_bonus.py
```

Git must be installed to run the bonus implementation.

## Project Structure

- `src/` - Line tracking implementation.
- `examples/` - Sample files used for comparison.
- `tests/` - Unit tests.
- `results/` - Exported results.
- `main.py` - Entry point for running the program.
- `dataset/` - Our contributed dataset.
- `eclipseTest/` - Instructor-provided dataset.
- `evaluate.py` - Dataset evaluation.
- `bug_analysis.py` - Bug-introducing commit identification.
- `evaluate_bonus.py` - Bonus evaluation.
- `requirements.txt` - Optional dependencies.

## References

- [LHDiff Research Paper](https://www.cs.usask.ca/~croy/papers/2013/LHDiffFullPaper-preprint.pdf)
- [Python difflib Documentation](https://docs.python.org/3/library/difflib.html)
- [RapidFuzz Documentation](https://rapidfuzz.github.io/RapidFuzz/)
- [Git Blame Documentation](https://git-scm.com/docs/git-blame)
