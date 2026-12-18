# COMP 3110 - LHDiff Line Tracking Tool

## Project Overview

This project implements a language-independent source code
line-tracking tool inspired by LHDiff.

The tool compares two versions of a source code file and
identifies corresponding lines between the original and
updated versions.

It supports:

- Unchanged lines
- Inserted lines
- Deleted lines
- Modified lines
- Moved and reordered lines
- Split lines
- Merged lines

The project also includes dataset evaluation and a bonus
implementation for identifying potential bug-introducing
commits.

## Requirements

- Python 3.10 or later
- Git (required for the bonus functionality)

The project uses Python's standard library and does not
require any external Python packages.

The implementation uses an optimized bit-vector algorithm
for Levenshtein distance, caching for repeated similarity
calculations and multiprocessing for faster dataset
evaluation.

## Installation

Clone or download the repository and open the project
folder in a terminal.

```bash
git clone https://github.com/mujtabamisri/3110-LHDiff.git
cd 3110-LHDiff
```

No external Python packages need to be installed.

### Windows

Verify that Python is available:

```powershell
py --version
```

### Linux and macOS

Verify that Python is available:

```bash
python3 --version
```

The following examples use the Windows Python launcher,
`py`. Linux and macOS users can replace `py` with `python3`.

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

| Mapping          | Meaning                                      |
|------------------|----------------------------------------------|
| 3 -> 3           | Corresponding line at the same position      |
| 3 -> 5           | Corresponding line at a different position   |
| 3 -> -1          | Original line was deleted                    |
| - -> 5           | New line was inserted                        |
| 3 -> 3,4         | Original line was split into multiple lines  |
| 3 -> 5 and 4 -> 5| Two original lines were merged into one line |

Merged lines are represented as separate mappings from
each original line to the same updated line.

The output also includes the mapping status and
similarity score.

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
4. Detect merged lines in the remaining unmatched lines.
5. Generate candidates using SimHash and Hamming distance.
6. Select up to 15 candidates for similarity comparison.
7. Calculate content and context similarity.
8. Resolve conflicting mappings using greedy assignment.
9. Identify remaining inserted and deleted lines.
10. Display or export the final mappings.

### Similarity Calculation

Content similarity is calculated using normalized
Levenshtein similarity, while context similarity uses
cosine similarity.

The combined similarity score is calculated as:

```text
Combined Score = (0.6 * Content Similarity)
               + (0.4 * Context Similarity)
```

The following parameters are used in the implementation:

| Parameter                 | Value |
|---------------------------|------:|
| Content similarity weight |   60% |
| Context similarity weight |   40% |
| Context radius            |     3 |
| Maximum candidates        |    15 |
| Similarity threshold      |  0.55 |

The context radius includes three lines before and after
the current line, where available.

### Split and Merge Detection

Split detection identifies cases where a single original
line has been divided into multiple updated lines.

Merge detection identifies cases where consecutive
unmatched lines from the original file combine into
a single line in the updated file.

The current merge detection implementation relies on
exact normalized content matching.

### Performance Optimization

The Levenshtein distance calculation uses a bit-vector
algorithm instead of the previous dynamic programming
implementation.

Caching is used to avoid repeating the same Levenshtein
distance and cosine similarity calculations.

Multiprocessing allows multiple file pairs to be evaluated
simultaneously.

Progress reporting displays completed file pairs during
dataset evaluation.

The original group's core tracking approach is preserved
while improving performance and supporting additional
types of source code changes.

## Project Structure

```text
3110-LHDiff/
|
|-- dataset/
|-- eclipseTest/
|-- examples/
|-- results/
|
|-- src/
|   |-- __init__.py
|   |-- candidates.py
|   |-- matching.py
|   |-- preprocessing.py
|   |-- report.py
|   |-- splits.py
|   |-- tracker.py
|   |-- unchanged.py
|
|-- tests/
|   |-- test_evaluation.py
|   |-- test_merges.py
|   |-- test_tracking.py
|
|-- main.py
|-- evaluate.py
|-- bug_analysis.py
|-- evaluate_bonus.py
|-- requirements.txt
|-- README.md
|-- .gitignore
```

### Source Code Modules

| File                 | Description                          |
|----------------------|--------------------------------------|
| preprocessing.py     | Normalizes source code lines         |
| unchanged.py         | Identifies unchanged lines           |
| candidates.py        | Generates potential line matches     |
| matching.py          | Calculates similarity and mappings   |
| splits.py            | Detects split and merged lines       |
| tracker.py           | Coordinates the line-tracking stages |
| report.py            | Displays and exports line mappings   |
| main.py              | Main command-line interface          |
| evaluate.py          | Evaluates reference line mappings    |
| bug_analysis.py      | Traces potential bug introductions   |
| evaluate_bonus.py    | Evaluates the bonus implementation   |

## Dataset

Two datasets are used to evaluate the implementation.

### Instructor Dataset

The instructor-provided Eclipse dataset contains source
code revisions and reference XML mappings.

The evaluation uses version 1 as the original file and
compares it against subsequent checked versions.

Version 1 identity mappings and unchecked versions are
excluded by default.

The original baseline output files and macOS metadata
are not included in the project.

Instructor-provided materials should not be publicly
redistributed without authorization.

### Contributed Dataset

The contributed dataset contains 25 controlled source
code file pairs written in Java, Python and JavaScript.

| Measurement        | Total |
|--------------------|------:|
| File pairs         |    25 |
| Source files       |    50 |
| XML files          |    25 |
| Reference mappings |   133 |

The dataset covers the following changes:

| Change Type                   | File Pairs |
|-------------------------------|-----------:|
| Insertions                    |          4 |
| Deletions                     |          4 |
| Modifications and renaming    |          8 |
| Movements and reordering      |          4 |
| Line splitting                |          4 |
| Multiple simultaneous changes |          1 |
| Total                         |         25 |

The reference mappings were derived from the source code
edits independently of the tracker predictions.

The verification procedure and recorded group reviews
are documented in `dataset/VERIFICATION.md`.

These examples are controlled test cases rather than
revisions collected from real-world Git repositories.

Merge detection is evaluated separately through dedicated
automated tests.

## Evaluation

### Evaluate the Instructor Dataset

Run the evaluation using eight parallel workers:

```powershell
py evaluate.py --dataset eclipseTest --workers 8 --export results/provided.csv
```

To include unchecked versions:

```powershell
py evaluate.py --dataset eclipseTest --include-unchecked
```

### Evaluate the Contributed Dataset

Run the evaluation using four parallel workers:

```powershell
py evaluate.py --dataset dataset --workers 4 --export results/new_dataset.csv
```

### Sequential Evaluation

To evaluate the instructor dataset without multiprocessing:

```powershell
py evaluate.py --dataset eclipseTest --workers 1
```

### Evaluation Options

| Argument            | Description                         |
|---------------------|-------------------------------------|
| --dataset           | Path to the dataset directory       |
| --threshold         | Specifies the similarity threshold  |
| --workers           | Number of evaluation workers        |
| --include-unchecked | Includes unchecked dataset versions |
| --export            | Exports evaluation results          |
| --quiet             | Disables progress reporting         |

The number of workers can be adjusted depending on the
available CPU resources.

### Evaluation Method

The predicted mappings are compared against the expected
mappings stored in the XML files.

Each reference mapping is counted once.

A mapping is considered correct if its expected target
appears in the predicted target list. Missing predictions
are counted as incorrect.

Deleted lines are represented using -1.

Accuracy is calculated as:

```text
Accuracy = (Correct Mappings / Total Mappings) * 100
```

This measures reference correspondence accuracy. It does
not penalize additional predicted targets when the
expected target is also present.

### Evaluation Results

| Dataset            | Pairs | Total | Correct | Incorrect | Accuracy |
|--------------------|------:|------:|--------:|----------:|---------:|
| Instructor Eclipse |    27 |   286 |     248 |        38 |   86.71% |
| Contributed        |    25 |   133 |     133 |         0 |  100.00% |
| Combined           |    52 |   419 |     381 |        38 |   90.93% |

One unchecked version from DoubleCache.xml was excluded
from the evaluation.

The default similarity threshold of 0.55 was maintained
throughout the recorded evaluation.

### Comparison with the Original Implementation

| Measurement                  | Original |   Final |
|------------------------------|---------:|--------:|
| Instructor dataset accuracy  |   85.31% |  86.71% |
| Contributed dataset accuracy |  100.00% | 100.00% |
| Combined accuracy            |   89.98% |  90.93% |
| Total correct mappings       |      377 |     381 |
| Total incorrect mappings     |       42 |      38 |
| Context radius               |        4 |       3 |
| Similarity threshold         |     0.55 |    0.55 |
| Automated tests passed       |       27 |      30 |
| Merge detection              |       No |     Yes |
| Parallel evaluation          |       No |     Yes |

The original implementation achieved 85.31% accuracy on
the instructor dataset.

After adjusting the context radius from four to three,
the accuracy increased to 86.71%, resulting in four
additional correct mappings.

The contributed dataset maintained its original
accuracy of 100%.

The context radius was selected using the instructor
dataset, so the improvement does not establish better
accuracy on unseen datasets.

## Performance Analysis

The implementation supports multiprocessing to evaluate
multiple file pairs simultaneously.

Users can control the number of workers using the
`--workers` argument.

The following results were recorded on a Windows computer
with 12 available logical processors.

### Sequential and Parallel Comparison

| Measurement        |     Sequential |       Parallel |
|--------------------|---------------:|---------------:|
| Workers            |              1 |              8 |
| File pairs         |             27 |             27 |
| Total mappings     |            286 |            286 |
| Correct mappings   |            248 |            248 |
| Incorrect mappings |             38 |             38 |
| Accuracy           |         86.71% |         86.71% |
| Execution time     |  52.48 seconds |  29.36 seconds |

### Performance Improvement

| Measurement        |         Result |
|--------------------|---------------:|
| Sequential runtime |  52.48 seconds |
| Parallel runtime   |  29.36 seconds |
| Time saved         |  23.12 seconds |
| Runtime reduction  |         44.05% |
| Speedup            |          1.79x |

Parallel evaluation reduced execution time by
approximately 44.05%, providing a speedup of 1.79 times
in the recorded experiment.

Both configurations used the same optimized tracking
algorithm. Therefore, this comparison measures the
improvement from parallel evaluation rather than the
individual improvement from the bit-vector algorithm.

### Result Verification

The SHA256 hashes of both exported CSV files were
compared using PowerShell.

Both files produced the following identical hash:

```text
9D7342FB4567A69EB7AA624AD8DDF18879E7E7EE0CDA0B5DFE6285FA84A963FD
```

| Verification             | Result    |
|--------------------------|-----------|
| Correct mapping counts   | Identical |
| Incorrect mapping counts | Identical |
| Evaluation accuracy      | Identical |
| Exported CSV results     | Identical |
| SHA256 file hashes       | Identical |

This confirms that sequential and parallel execution
produced identical evaluation results in the recorded
experiment.

These execution times are based on one recorded run
per configuration and may vary depending on the
computer, available resources and dataset size.

## Incorrect Mapping Analysis

The instructor dataset produced 38 incorrect mappings
out of 286 reference mappings.

### Error Distribution

| Error Type         | Count | Percentage of Errors |
|--------------------|------:|---------------------:|
| Wrong target       |    18 |               47.37% |
| Spurious mapping   |    13 |               34.21% |
| Eliminated mapping |     7 |               18.42% |
| Total              |    38 |              100.00% |

### Comparison of Errors

| Error Type         | Original | Final | Reduction |
|--------------------|---------:|------:|----------:|
| Wrong target       |       19 |    18 |         1 |
| Spurious mapping   |       16 |    13 |         3 |
| Eliminated mapping |        7 |     7 |         0 |
| Total              |       42 |    38 |         4 |

Compared to the original implementation, the number of
incorrect mappings decreased from 42 to 38, representing
a reduction of approximately 9.52%.

Wrong target mappings were the most common error type.

Repeated lines, similar source code, complex changes
and limitations of greedy candidate assignment may
contribute to these errors.

Further inspection of individual mappings would be
required to determine their exact causes.

Detailed evaluation results and discussion are
available in `results/ANALYSIS.md`.

## Automated Testing

Run the automated tests using:

```powershell
py -m unittest discover -s tests -v
```

The project contains 30 automated tests covering:

- Insertions and deletions
- Source code modifications
- Line movements and reordering
- Variable and function renaming
- Whitespace normalization
- Similarity calculations
- Line splitting
- Line merging
- Dataset evaluation
- Deleted-line exports

All 30 tests passed during the recorded Windows testing.

### Automated Test Results

| Measurement    |        Result |
|----------------|--------------:|
| Total tests    |            30 |
| Passed         |            30 |
| Failed         |             0 |
| Errors         |             0 |
| Execution time | 0.029 seconds |
| Pass rate      |       100.00% |

Three additional tests were introduced specifically
to verify merge detection.

### Merge Detection Tests

| Test Scenario                    | Result |
|----------------------------------|--------|
| Merging two lines into one       | Passed |
| Merging three lines into one     | Passed |
| Preventing unrelated line merges | Passed |

All three merge detection tests passed successfully.

Although merge detection passed its dedicated tests,
its independent effect on the overall dataset accuracy
has not been established.

## Bonus: Bug-Introducing Commit Detection

The bonus implementation identifies potential
bug-introducing commits by examining Git history.

The process consists of:

1. Identify potential bug-fixing commits using commit
   messages.
2. Identify deleted or replaced source code lines.
3. Trace those lines backward through earlier file
   versions using the line-tracking algorithm.
4. Identify a potential bug-introducing commit.
5. Compare the result against Git blame.

Git CLI is used to retrieve commit history and source
code versions instead of PyDriller.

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

The evaluation creates five temporary Git repositories
with known bug-introducing commits.

### Bonus Evaluation Scenarios

| Scenario             | LHDiff    | Git Blame |
|----------------------|-----------|-----------|
| Operator change      | Correct   | Correct   |
| Comparison change    | Correct   | Correct   |
| Line position change | Correct   | Correct   |
| Rename               | Incorrect | Incorrect |
| Constant change      | Correct   | Correct   |

### Bonus Evaluation Results

| Method                | Total | Correct | Incorrect | Accuracy |
|-----------------------|------:|--------:|----------:|---------:|
| LHDiff-based tracking |     5 |       4 |         1 |      80% |
| Git blame             |     5 |       4 |         1 |      80% |

Both methods failed the identifier-renaming scenario.

The results demonstrate that the bonus implementation
can identify potential bug-introducing commits in
controlled examples.

However, these results do not establish that either
method is superior.

A larger evaluation using real-world bug-fixing commits
would be required to establish its effectiveness.

An additional practical demonstration is documented
in `results/BONUS_DEMO.md`.

## Limitations

The implementation has the following limitations:

- Repeated or similar lines may produce incorrect
  mappings.

- Greedy assignment may select an incorrect candidate.

- Large source code changes may reduce matching
  accuracy.

- Whitespace normalization can hide meaningful changes
  inside string literals.

- Source files are expected to use UTF-8 encoding.

- Movement may not always be identified by a distinct
  status label.

- Additional incorrect predicted targets are not
  penalized when the expected target is also present.

- The contributed dataset consists of small controlled
  examples.

- Merge detection currently relies on exact normalized
  content matching and may not identify lines that
  were merged and modified.

- The context radius was tuned using the instructor
  dataset.

- Parallel evaluation performance depends on available
  CPU resources and dataset size.

- Merge detection has passed dedicated unit tests, but
  its independent impact on benchmark accuracy has
  not been established.

- The bonus implementation has limitations involving
  file renaming, merge commits and addition-only bug
  fixes.

- Commit messages do not always accurately identify
  bug fixes.

- A potential bug-introducing commit is a heuristic
  result, not proof of the actual cause of a bug.

The 100% accuracy on the contributed dataset does not
imply perfect accuracy on larger real-world source
code files.

## Testing Environment

| Component                    | Specification          |
|------------------------------|------------------------|
| Operating system             | Windows                |
| Python version tested        | Python 3.13.15         |
| Minimum Python version       | Python 3.10            |
| External Python dependencies | None                   |
| Available logical processors | 12                     |
| Instructor dataset workers   | 8                      |
| Contributed dataset workers  | 4                      |
| Sequential workers           | 1                      |
| Levenshtein implementation   | Pure Python bit-vector |
| Automated unit tests         | 30/30 passed           |
| Final testing date           | December 18, 2026      |

## Results

The `results/` folder contains the following files:

| File                 | Description                          |
|----------------------|--------------------------------------|
| mapping.json         | Example line mappings                |
| provided.csv         | Instructor dataset evaluation        |
| provided.json        | Instructor dataset summary           |
| new_dataset.csv      | Contributed dataset evaluation       |
| new_dataset.json     | Contributed dataset summary          |
| bonus.json           | Bonus evaluation results             |
| bug_analysis.json    | Practical bonus demonstration        |
| unit_tests.txt       | Recorded automated test results      |
| ANALYSIS.md          | Detailed evaluation and discussion   |
| BONUS_DEMO.md        | Practical bonus demonstration guide  |

## Final Results Summary

| Measurement                  |   Final Result |
|------------------------------|---------------:|
| Total file pairs evaluated   |             52 |
| Total reference mappings     |            419 |
| Total correct mappings       |            381 |
| Total incorrect mappings     |             38 |
| Instructor dataset accuracy  |         86.71% |
| Contributed dataset accuracy |        100.00% |
| Combined accuracy            |         90.93% |
| Automated tests passed       |          30/30 |
| Bonus LHDiff accuracy        |         80.00% |
| Bonus Git Blame accuracy     |         80.00% |
| Sequential runtime           |  52.48 seconds |
| Parallel runtime             |  29.36 seconds |
| Runtime reduction            |         44.05% |
| Parallel speedup             |          1.79x |

## Conclusion

The final implementation achieved 86.71% accuracy on
the instructor dataset and 100% accuracy on the
contributed dataset.

The combined evaluation achieved 90.93% accuracy
across 419 reference mappings.

Compared to the original implementation, four additional
mappings were correctly identified and the number of
incorrect mappings decreased from 42 to 38.

The implementation was improved through merge detection,
an optimized Levenshtein distance calculation, caching
and parallel dataset evaluation.

Parallel evaluation reduced the recorded execution time
from 52.48 seconds to 29.36 seconds while maintaining
identical evaluation results.

All 30 automated tests passed successfully.

The bonus implementation achieved 80% accuracy across
five controlled bug-introduction scenarios.

Overall, the results show that the implementation can
successfully track different types of source code
changes while maintaining good performance. However,
complex real-world modifications remain challenging
and provide opportunities for future improvements.

## References

1. COMP 3110 project requirements and introductory
   slides.

2. LHDiff research paper:
   https://www.cs.usask.ca/~croy/papers/2013/LHDiffFullPaper-preprint.pdf

3. Python difflib documentation:
   https://docs.python.org/3/library/difflib.html

4. Git blame documentation:
   https://git-scm.com/docs/git-blame

5. G. Myers, "A Fast Bit-Vector Algorithm for
   Approximate String Matching Based on Dynamic
   Programming," Journal of the ACM, 1999.

6. Python functools documentation:
   https://docs.python.org/3/library/functools.html

7. Python concurrent.futures documentation:
   https://docs.python.org/3/library/concurrent.futures.html

## Course Information

| Information | Details                                                                        |
|-------------|--------------------------------------------------------------------------------|
| Course      | COMP 3110                                                                      |
| Institution | University of Windsor                                                          |
| Project     | LHDiff Source Code Line Tracking                                               |
| Semester    | Fall 2026                                                                      |
| Team        | Mujtaba Ali Misri, Ava Patey, Leonardo Sato, Mudasir Qureshi, Michell Marchenko|
