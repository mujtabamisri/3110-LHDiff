# Evaluation Results and Analysis

## Evaluation Method

The algorithm was evaluated using the instructor's Eclipse
dataset and our newly contributed dataset.

The predicted line mappings were compared against the expected
ground-truth mappings stored in XML files.

The default similarity threshold of 0.55 was used without
threshold tuning.

Accuracy = (Correct Mappings / Total Mappings) * 100

## Evaluation Results

| Dataset                    | Pairs |   Total   | Correct | Incorrect | Accuracy |
|----------------------------|------:|----------:|--------:|----------:|---------:|
| Instructor Eclipse dataset | 27    | 286       | 244     | 42        | 85.31%   |
| Contributed dataset        | 25    | 133       | 133     | 0         | 100.00%  |
| Combined                   | 52    | 419       | 377     | 42        | 89.98%   |

DoubleCache version 2 was excluded because it was marked
as unchecked in the instructor's XML file.

## Error Analysis

The instructor's dataset produced 42 incorrect mappings.

|  Error Type  | Count | Percentage of Errors |
|--------------|------:|---------------------:|
| Wrong target | 19    | 45.24%               |
| Spurious     | 16    | 38.10%               |
| Eliminated   | 7     | 16.67%               |
| Total        | 42    | 100%                 |

### Wrong Target

The algorithm identifies a corresponding line, but the
predicted line number does not match the expected line number.

For example, in ASTResolving, old line 115 was expected
to map to new line 112, but the algorithm predicted line 114.

### Spurious

The algorithm predicts a correspondence for a line that
should have been marked as deleted.

For example, in asdf, old line 9 was expected to map
to -1, but the algorithm predicted line 7.

### Eliminated

The algorithm incorrectly marks an existing line as deleted.

For example, in ASTResolving, old line 117 was expected
to map to new line 118, but the algorithm predicted -1.

## Files with the Most Incorrect Mappings

|                File              | Incorrect Mappings |
|----------------------------------|-------------------:|
| PluginSearchScope                | 6                  |
| JavaPerspectiveFactory           | 5                  |
| TabFolder                        | 5                  |
| FontData                         | 4                  |
| ASTResolving                     | 4                  |
| ResourceCompareInput             | 3                  |
| DeltaProcessor                   | 3                  |
| BuildPathsPropertyPage           | 2                  |
| SaveManager                      | 2                  |
| CompilationUnitDocumentProvider  | 2                  |
| asdf                             | 1                  |
| ResourceInfo                     | 1                  |
| DialogCustomize                  | 1                  |
| CPListLabelProvider              | 1                  |
| GC2                              | 1                  |
| GC                               | 1                  |
| Total                            | 42                 |

## Contributed Dataset

The contributed dataset contains 25 file pairs and 133
expected line mappings across Java, Python and JavaScript.

It includes insertions, deletions, modifications, movements,
renaming, line splitting and multiple simultaneous changes.

The algorithm correctly identified all 133 expected mappings.

The contributed dataset contains small and controlled
source-code examples. These examples are generally simpler
than the real-world Eclipse source files.

Therefore, the 100% accuracy does not establish that the
algorithm will perform perfectly on larger or more complex
source-code changes.

## Limitations

Possible limitations of the algorithm include:

- Difficulty distinguishing repeated or similar lines.
- Difficulty identifying heavily modified lines.
- Incorrect matching of deleted lines.
- Limitations of greedy candidate assignment.
- Incorrect detection of line splits.
- Sensitivity to the similarity threshold.
- Difficulty handling complex simultaneous changes.

These are potential explanations for the observed errors.
Further inspection of individual source files is required
to establish the exact causes.

The evaluation counts each expected XML correspondence
individually. A correspondence is considered correct when
the expected target appears among the predicted targets.

Additional incorrect targets are not separately penalized
when the expected target is also present. Therefore, the
reported accuracy does not measure exact-set precision.

## Bonus Task Evaluation

The bonus implementation identifies potential bug-introducing
commits by tracing modified lines backward through Git history.

Five controlled scenarios were evaluated.

|       Scenario       |   LHDiff  | Git Blame |
|----------------------|-----------|-----------|
| Operator change      | Correct   | Correct   |
| Comparison change    | Correct   | Correct   |
| Line position change | Correct   | Correct   |
| Rename               | Incorrect | Incorrect |
| Constant change      | Correct   | Correct   |

| Technique | Total | Correct | Incorrect | Accuracy |
|-----------|------:|--------:|----------:|---------:|
| LHDiff    | 5     | 4       | 1         | 80%      |
| Git Blame | 5     | 4       | 1         | 80%      |

Both techniques failed in the rename scenario.

The results demonstrate that the bonus implementation can
identify potential bug-introducing commits in controlled
examples. However, the evaluation does not demonstrate
that LHDiff performs better than Git Blame.

A larger evaluation using real-world bug-fixing commits
would be required to establish its effectiveness.

## Automated Testing

All 27 automated unit tests passed successfully.

The tests cover insertions, deletions, modifications,
line movements, renaming, line splitting, whitespace
normalization, dataset evaluation and output formatting.

## Testing Environment

- Operating system: Windows
- Python version: 3.14.3
- RapidFuzz version: 3.14.7
- Automated unit tests: 27/27 passed
- Testing date: December 5, 2026

## Conclusion

The algorithm achieved 85.31% accuracy on the instructor's
dataset and 100% accuracy on the contributed dataset.

The results show that the technique can successfully track
different types of source-code changes, although complex
real-world modifications remain challenging.

The bonus implementation achieved 80% accuracy in five
controlled bug-introduction scenarios.