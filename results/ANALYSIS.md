# Evaluation Results and Analysis

## Evaluation Method

The algorithm was evaluated using the instructor's Eclipse
dataset and our newly contributed dataset.

The predicted line mappings were compared against the expected
ground-truth mappings stored in XML files.

The default similarity threshold of 0.55 was used without
threshold tuning. The context radius was adjusted from four
to three lines on either side of the current line after
evaluating the instructor's dataset.

Accuracy = (Correct Mappings / Total Mappings) * 100

## Evaluation Results

| Dataset                    | Pairs | Total | Correct | Incorrect | Accuracy |
|----------------------------|------:|------:|--------:|----------:|---------:|
| Instructor Eclipse dataset |    27 |   286 |     248 |        38 |   86.71% |
| Contributed dataset        |    25 |   133 |     133 |         0 |  100.00% |
| Combined                   |    52 |   419 |     381 |        38 |   90.93% |

DoubleCache version 2 was excluded because it was marked
as unchecked in the instructor's XML file.

## Comparison with the Original Implementation

| Measurement                 | Original | Final   |
|-----------------------------|---------:|--------:|
| Instructor dataset accuracy |   85.31% |  86.71% |
| Contributed dataset accuracy|  100.00% | 100.00% |
| Combined accuracy           |   89.98% |  90.93% |
| Correct mappings            |      377 |     381 |
| Incorrect mappings          |       42 |      38 |
| Context radius              |        4 |       3 |
| Similarity threshold        |     0.55 |    0.55 |
| Automated tests passed      |       27 |      30 |
| Merge detection             |       No |     Yes |
| Parallel evaluation         |       No |     Yes |

The final implementation correctly identified four additional
mappings on the instructor's dataset, increasing its accuracy
by approximately 1.40 percentage points.

The contributed dataset maintained its original accuracy
of 100%.

The context radius was selected using the instructor's
dataset. Therefore, this improvement does not establish
that the adjusted radius will perform better on unseen
datasets.

## Error Analysis

The instructor's dataset produced 38 incorrect mappings.

| Error Type   | Count | Percentage of Errors |
|--------------|------:|---------------------:|
| Wrong target |    18 |               47.37% |
| Spurious     |    13 |               34.21% |
| Eliminated   |     7 |               18.42% |
| Total        |    38 |              100.00% |

### Wrong Target

The algorithm identifies a corresponding line, but the
predicted line number does not match the expected line number.

This was the most common type of error, accounting for
18 of the 38 incorrect mappings.

Repeated or similar source code lines may cause the
algorithm to select an incorrect candidate.

### Spurious

The algorithm predicts a correspondence for a line that
should have been marked as deleted.

The final implementation produced 13 spurious mappings
compared to 16 in the original implementation.

### Eliminated

The algorithm incorrectly marks an existing line as deleted.

Seven mappings were incorrectly eliminated. This number
remained unchanged compared to the original implementation.

### Comparison of Errors

| Error Type   | Original | Final | Reduction |
|--------------|---------:|------:|----------:|
| Wrong target |       19 |    18 |         1 |
| Spurious     |       16 |    13 |         3 |
| Eliminated   |        7 |     7 |         0 |
| Total        |       42 |    38 |         4 |

The total number of incorrect mappings decreased by
approximately 9.52%.

## Files with the Most Incorrect Mappings

| File                            | Incorrect Mappings |
|---------------------------------|-------------------:|
| JavaPerspectiveFactory          |                  6 |
| PluginSearchScope               |                  5 |
| TabFolder                       |                  5 |
| ASTResolving                    |                  4 |
| FontData                        |                  3 |
| DeltaProcessor                  |                  3 |
| SaveManager                     |                  2 |
| ResourceCompareInput            |                  2 |
| CompilationUnitDocumentProvider |                  2 |
| BuildPathsPropertyPage          |                  1 |
| asdf                            |                  1 |
| GC                              |                  1 |
| CPListLabelProvider             |                  1 |
| DialogCustomize                 |                  1 |
| GC2                             |                  1 |
| Total                           |                 38 |

JavaPerspectiveFactory, PluginSearchScope and TabFolder
produced the highest number of incorrect mappings.

Together, these three files accounted for 16 of the
38 incorrect mappings.

Repeated source code, similar candidate lines and
limitations of greedy matching may contribute to these
errors.

Further inspection of individual mappings would be
required to determine their exact causes.

## Contributed Dataset

The contributed dataset contains 25 file pairs and 133
expected line mappings across Java, Python and JavaScript.

| Measurement        | Total |
|--------------------|------:|
| File pairs         |    25 |
| Source files       |    50 |
| XML files          |    25 |
| Reference mappings |   133 |
| Correct mappings   |   133 |
| Incorrect mappings |     0 |
| Accuracy           |  100% |

The dataset covers the following types of source code
changes:

| Change Type                   | File Pairs |
|-------------------------------|-----------:|
| Insertions                    |          4 |
| Deletions                     |          4 |
| Modifications and renaming    |          8 |
| Movements and reordering      |          4 |
| Line splitting                |          4 |
| Multiple simultaneous changes |          1 |
| Total                         |         25 |

The algorithm correctly identified all 133 expected
mappings.

The contributed dataset contains small and controlled
source-code examples. These examples are generally simpler
than the real-world Eclipse source files.

Therefore, the 100% accuracy does not establish that the
algorithm will perform perfectly on larger or more complex
source-code changes.

## Merge Detection

The final implementation includes support for detecting
merged lines in addition to the existing split detection
functionality.

Merge detection checks whether multiple consecutive
unmatched lines from the original file combine into a
single line in the updated file.

Three additional automated tests were introduced to
evaluate this functionality.

| Test Scenario                   | Result |
|---------------------------------|--------|
| Merging two lines into one      | Passed |
| Merging three lines into one    | Passed |
| Preventing unrelated line merges| Passed |

All three tests passed successfully.

The current implementation relies on exact normalized
content matching. Therefore, it may not detect lines
that were merged and modified at the same time.

Although merge detection passed its dedicated tests,
its independent effect on the overall dataset accuracy
has not been established.

## Performance Optimization

Several improvements were introduced to reduce the
execution time of the implementation.

The previous Levenshtein distance calculation was
replaced with a bit-vector algorithm.

Caching was introduced to avoid repeating the same
similarity calculations.

Multiprocessing was also implemented in the evaluation
program, allowing multiple file pairs to be evaluated
simultaneously.

The final implementation uses Python's standard library
without requiring external Python packages.

### Sequential and Parallel Evaluation

The instructor's dataset was evaluated using one worker
and eight workers.

| Measurement        | Sequential    | Parallel      |
|--------------------|--------------:|--------------:|
| Workers            |             1 |             8 |
| File pairs         |            27 |            27 |
| Total mappings     |           286 |           286 |
| Correct mappings   |           248 |           248 |
| Incorrect mappings |            38 |            38 |
| Accuracy           |        86.71% |        86.71% |
| Execution time     | 52.48 seconds | 29.36 seconds |

### Performance Improvement

Speedup = Sequential Time / Parallel Time

Speedup = 52.48 / 29.36 = 1.79

| Performance Measurement | Result        |
|-------------------------|--------------:|
| Sequential runtime      | 52.48 seconds |
| Parallel runtime        | 29.36 seconds |
| Time saved              | 23.12 seconds |
| Runtime reduction       |        44.05% |
| Speedup                 |         1.79x |

The parallel implementation reduced the execution time
by approximately 44.05%, saving 23.12 seconds in the
recorded evaluation.

Both configurations used the same optimized line-tracking
algorithm. Therefore, this comparison measures the
improvement from parallel evaluation rather than the
individual improvement from the bit-vector algorithm.

### Result Verification

The SHA256 hashes of the sequential and parallel CSV
files were compared to verify that multiprocessing did
not change the evaluation results.

Both files produced the following identical hash:

```text
9D7342FB4567A69EB7AA624AD8DDF18879E7E7EE0CDA0B5DFE6285FA84A963FD
```

| Verification                 | Result    |
|------------------------------|-----------|
| Sequential accuracy          | 86.71%    |
| Parallel accuracy            | 86.71%    |
| Correct mapping counts       | Identical |
| Incorrect mapping counts     | Identical |
| Exported CSV results         | Identical |
| SHA256 file hashes           | Identical |

This confirms that both executions produced identical
exported results in the recorded experiment.

The execution times are based on one measured run per
configuration and may vary depending on the computer,
available resources and dataset size.

## Limitations

Possible limitations of the algorithm include:

- Difficulty distinguishing repeated or similar lines.
- Difficulty identifying heavily modified lines.
- Incorrect matching of deleted lines.
- Limitations of greedy candidate assignment.
- Incorrect detection of line splits.
- Difficulty detecting merged lines with additional
  modifications.
- Sensitivity to the similarity threshold and context
  radius.
- Difficulty handling complex simultaneous changes.
- Whitespace normalization may hide meaningful changes
  inside string literals.
- Parallel evaluation performance depends on available
  CPU resources and dataset size.

These are potential explanations for the observed errors.
Further inspection of individual source files is required
to establish the exact causes.

The evaluation counts each expected XML correspondence
individually. A correspondence is considered correct when
the expected target appears among the predicted targets.

Additional incorrect targets are not separately penalized
when the expected target is also present. Therefore, the
reported accuracy does not measure exact-set precision.

The context radius was adjusted using the instructor's
dataset, which limits our ability to determine whether
the improvement will generalize to other datasets.

## Bonus Task Evaluation

The bonus implementation identifies potential
bug-introducing commits by tracing modified lines
backward through Git history.

Five controlled scenarios were evaluated.

| Scenario             | LHDiff    | Git Blame |
|----------------------|-----------|-----------|
| Operator change      | Correct   | Correct   |
| Comparison change    | Correct   | Correct   |
| Line position change | Correct   | Correct   |
| Rename               | Incorrect | Incorrect |
| Constant change      | Correct   | Correct   |

| Technique | Total | Correct | Incorrect | Accuracy |
|-----------|------:|--------:|----------:|---------:|
| LHDiff    |     5 |       4 |         1 |      80% |
| Git Blame |     5 |       4 |         1 |      80% |

Both techniques failed in the rename scenario.

The results demonstrate that the bonus implementation
can identify potential bug-introducing commits in
controlled examples.

However, the evaluation does not demonstrate that
LHDiff performs better than Git Blame.

A larger evaluation using real-world bug-fixing commits
would be required to establish its effectiveness.

The bonus implementation also has limitations involving
file renaming, merge commits and addition-only bug fixes.

The identified commits represent potential bug-introducing
commits rather than confirmed causes of software bugs.

## Automated Testing

Run the automated tests using:

```powershell
py -m unittest discover -s tests -v
```

All 30 automated unit tests passed successfully.

The tests cover insertions, deletions, modifications,
line movements, renaming, line splitting, line merging,
whitespace normalization, similarity calculations,
dataset evaluation and output formatting.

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

## Final Results Summary

| Measurement                 | Final Result  |
|-----------------------------|--------------:|
| Total file pairs evaluated  |            52 |
| Total reference mappings    |           419 |
| Total correct mappings      |           381 |
| Total incorrect mappings    |            38 |
| Instructor dataset accuracy |        86.71% |
| Contributed dataset accuracy|       100.00% |
| Combined accuracy           |        90.93% |
| Automated tests passed      |         30/30 |
| Bonus LHDiff accuracy       |        80.00% |
| Bonus Git Blame accuracy    |        80.00% |
| Sequential runtime          | 52.48 seconds |
| Parallel runtime            | 29.36 seconds |
| Runtime reduction           |        44.05% |
| Parallel speedup            |         1.79x |

## Conclusion

The final algorithm achieved 86.71% accuracy on the
instructor's dataset and 100% accuracy on the contributed
dataset, resulting in a combined accuracy of 90.93%.

Compared to the original implementation, four additional
mappings were correctly identified and the number of
incorrect mappings decreased from 42 to 38.

The implementation was also improved by introducing
merge detection, an optimized Levenshtein distance
calculation, caching and parallel dataset evaluation.

Parallel evaluation reduced the recorded execution time
from 52.48 seconds to 29.36 seconds while maintaining
identical evaluation results.

All 30 automated tests passed successfully.

The bonus implementation maintained its accuracy of 80%
across five controlled bug-introduction scenarios.

Overall, the results show that our implementation can
successfully track different types of source-code changes
while maintaining good performance. However, complex
real-world modifications remain challenging and provide
opportunities for future improvements.