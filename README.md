
# COMP 3110 - LHDiff Line Tracking Tool

## Project Overview

This project implements a language-independent source code line-tracking
tool inspired by LHDiff.

The tool compares two versions of a source code file and identifies
corresponding lines between the original and updated versions.

It supports:

- Unchanged lines
- Inserted lines
- Deleted lines
- Modified lines
- Moved and reordered lines
- Split lines

The project also includes dataset evaluation and a bonus implementation
for identifying potential bug-introducing commits.

## Requirements

- Python 3.10 or later
- Git (required for the bonus functionality)
- RapidFuzz (optional, improves performance)

The program also supports a pure Python implementation when RapidFuzz
is unavailable.

## Installation

Clone the repository and open the project folder in a terminal.

### Windows

```powershell
py -m pip install -r requirements.txt
```

### Linux and macOS

```bash
python3 -m pip install -r requirements.txt
```

The following examples use the Windows Python launcher, `py`.
Linux and macOS users can replace `py` with `python3`.

## Running the Program

Compare two versions of a source code file:

```powershell
py main.py examples/old.java examples/new.java
```

General usage:

```powershell
py main.py <old_file> <new_file>
```

### Understanding the Output

| Mapping  | Meaning                                     |
|----------|---------------------------------------------|
| 3 -> 3   | Corresponding line at the same position     |
| 3 -> 5   | Corresponding line at a different position  |
| 3 -> -1  | Original line was deleted                   |
| - -> 5   | New line was inserted                       |
| 3 -> 3,4 | Original line was split into multiple lines |

The output also includes the mapping status and similarity score.

### Similarity Threshold

The default similarity threshold is 0.55.

A different threshold can be specified between 0 and 1:

```powershell
py main.py examples/old.java examples/new.java --threshold 0.60
```

### Exporting Results

Export mappings to JSON:

```powershell
py main.py examples/old.java examples/new.java --export results/mapping.json
```

Export mappings to CSV:

```powershell
py main.py examples/old.java examples/new.java --export results/mapping.csv
```

## Implementation

The line-tracking process consists of the following stages:

1. Preprocess source code by normalizing whitespace.
2. Identify unchanged lines using SequenceMatcher.
3. Detect potential line splits.
4. Generate candidates using SimHash and Hamming distance.
5. Select up to 15 candidates for similarity comparison.
6. Calculate content and context similarity.
7. Resolve conflicting mappings using greedy assignment.
8. Identify remaining inserted and deleted lines.
9. Display or export the final mappings.

Content similarity is calculated using normalized Levenshtein
similarity, while context similarity uses cosine similarity.

The combined similarity score uses:

- Content similarity: 60%
- Context similarity: 40%

The original group's core tracking implementation is preserved.

## Project Structure

```text
3110-LHDiff/
|-- dataset/
|-- eclipseTest/
|-- examples/
|-- results/
|-- src/
|   |-- candidates.py
|   |-- matching.py
|   |-- preprocessing.py
|   |-- report.py
|   |-- splits.py
|   |-- tracker.py
|   |-- unchanged.py
|   |-- __init__.py
|-- tests/
|-- main.py
|-- evaluate.py
|-- bug_analysis.py
|-- evaluate_bonus.py
|-- requirements.txt
|-- START-HERE.txt
|-- README.md
|-- .gitignore
```

## Dataset

Two datasets are used to evaluate the implementation.

### Instructor Dataset

The instructor-provided Eclipse dataset contains source code
revisions and reference XML mappings.

The evaluation uses version 1 as the original file and compares
it against subsequent checked versions.

Version 1 identity mappings and unchecked versions are excluded
by default.

The original baseline output files and macOS metadata are not
included in the project.

Instructor-provided materials should not be publicly redistributed
without authorization.

### Contributed Dataset

The contributed dataset contains 25 controlled source code file
pairs written in Java, Python and JavaScript.

| Measurement        | Total |
|--------------------|------:|
| File pairs         | 25    |
| Source files       | 50    |
| XML files          | 25    |
| Reference mappings | 133   |

The dataset covers the following changes:

| Change type                   | File pairs |
|-------------------------------|-----------:|
| Insertions                    | 4          |
| Deletions                     | 4          |
| Modifications and renaming    | 8          |
| Movements and reordering      | 4          |
| Line splitting                | 4          |
| Multiple simultaneous changes | 1          |
| Total                         | 25         |

The reference mappings were derived from the source code edits
independently of the tracker predictions.

The verification procedure and recorded group reviews are
documented in `dataset/VERIFICATION.md`.

These examples are controlled test cases rather than revisions
collected from real-world Git repositories.

## Evaluation

### Evaluate the Instructor Dataset

```powershell
py evaluate.py --dataset eclipseTest --export results/provided.csv
```

To include unchecked versions:

```powershell
py evaluate.py --dataset eclipseTest --include-unchecked
```

### Evaluate the Contributed Dataset

```powershell
py evaluate.py --dataset dataset --export results/new_dataset.csv
```

### Evaluation Method

The predicted mappings are compared against the expected
mappings stored in the XML files.

Each reference mapping is counted once.

A mapping is considered correct if its expected target appears
in the predicted target list. Missing predictions are counted
as incorrect.

Deleted lines are represented using -1.

Accuracy is calculated as:

```text
Accuracy = (Correct mappings / Total mappings) * 100
```

This measures reference correspondence accuracy. It does not
penalize additional predicted targets when the expected target
is also present.

### Evaluation Results

| Dataset            | Pairs | Total | Correct | Incorrect | Accuracy |
|--------------------|------:|------:|--------:|----------:|---------:|
| Instructor Eclipse | 27    | 286   | 244     | 42        | 85.31%   |
| Contributed        | 25    | 133   | 133     | 0         | 100.00%  |
| Combined           | 52    | 419   | 377     | 42        | 89.98%   |

### Incorrect Mapping Analysis

The instructor dataset produced 42 incorrect mappings.

| Error type         | Count |
|--------------------|------:|
| Wrong target       | 19    |
| Spurious mapping   | 16    |
| Eliminated mapping | 7     |
| Total              | 42    |

Detailed evaluation results and discussion are available in
`results/ANALYSIS.md`.

## Automated Testing

Run the automated tests using:

```powershell
py -m unittest discover -s tests -v
```

The project contains 27 automated tests covering line tracking,
similarity calculations, dataset structure and deleted-line exports.

All 27 tests passed during the recorded Windows testing.

## Bonus: Bug-Introducing Commit Detection

The bonus implementation identifies potential bug-introducing
commits by examining Git history.

The process consists of:

1. Identify potential bug-fixing commits using commit messages.
2. Identify deleted or replaced source code lines.
3. Trace those lines backward through earlier file versions
   using the line-tracking algorithm.
4. Identify a potential bug-introducing commit.
5. Compare the result against Git blame.

Git CLI is used to retrieve commit history and source code
versions instead of PyDriller.

### Running the Bonus Implementation

```powershell
py bug_analysis.py "C:\path\to\git-repository"
```

Export the results:

```powershell
py bug_analysis.py "C:\path\to\git-repository" --export results/bug_analysis.json
```

### Evaluating the Bonus

```powershell
py evaluate_bonus.py
```

The evaluation creates five temporary Git repositories with
known bug-introducing commits.

| Method                | Correct | Total | Accuracy |
|-----------------------|--------:|------:|---------:|
| LHDiff-based tracking | 4       | 5     | 80%      |
| Git blame             | 4       | 5     | 80%      |

Both methods failed the identifier-renaming scenario.

These results do not establish that either method is superior.

An additional practical demonstration is documented in
`results/BONUS_DEMO.md`.

## Limitations

- Repeated or similar lines may produce incorrect mappings.
- Greedy assignment may select an incorrect candidate.
- Large source code changes may reduce matching accuracy.
- Whitespace normalization can hide meaningful changes inside
  string literals.
- Source files are expected to use UTF-8 encoding.
- Movement may not always be identified by a distinct status label.
- Additional predicted split targets are not penalized by the
  current evaluation metric.
- The contributed dataset consists of small controlled examples.
- The bonus implementation has limitations involving file
  renaming, merge commits and addition-only bug fixes.
- Commit messages do not always accurately identify bug fixes.
- A potential bug-introducing commit is a heuristic result,
  not proof of the actual cause of a bug.

The 100% accuracy on the contributed dataset does not imply
perfect accuracy on larger real-world source code files.

## Results

The `results/` folder contains:

- `mapping.json` - Example line mappings.
- `provided.csv` - Instructor dataset evaluation details.
- `provided.json` - Instructor dataset evaluation summary.
- `new_dataset.csv` - Contributed dataset evaluation details.
- `new_dataset.json` - Contributed dataset evaluation summary.
- `bonus.json` - Bonus evaluation results.
- `bug_analysis.json` - Practical bonus demonstration results.
- `unit_tests.txt` - Recorded automated test results.
- `ANALYSIS.md` - Evaluation discussion.
- `BONUS_DEMO.md` - Practical bonus demonstration.

## References

1. COMP 3110 project requirements and introductory slides.
2. LHDiff research paper:
   https://www.cs.usask.ca/~croy/papers/2013/LHDiffFullPaper-preprint.pdf
3. Python difflib documentation:
   https://docs.python.org/3/library/difflib.html
4. Git blame documentation:
   https://git-scm.com/docs/git-blame
5. RapidFuzz documentation:
   https://rapidfuzz.github.io/RapidFuzz/

## Course Information

- Course: COMP 3110
- Institution: University of Windsor
- Project: LHDiff Source Code Line Tracking
- Semester: Fall 2026
