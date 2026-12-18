# Group Verification

The old and new source files were compared against their expected
XML mappings independently of the line-tracking algorithm's predictions.

|  Pair  | Reviewer |  Status  | Corrections |
|--------|----------|----------|-------------|
| pair01 | Mujtaba  | Verified | None        |
| pair02 | Mujtaba  | Verified | None        |
| pair03 | Mujtaba  | Verified | None        |
| pair04 | Mujtaba  | Verified | None        |
| pair05 | Mujtaba  | Verified | None        |
| pair06 | Ava      | Verified | None        |
| pair07 | Ava      | Verified | None        |
| pair08 | Ava      | Verified | None        |
| pair09 | Ava      | Verified | None        |
| pair10 | Ava      | Verified | None        |
| pair11 | Leo      | Verified | None        |
| pair12 | Leo      | Verified | None        |
| pair13 | Leo      | Verified | None        |
| pair14 | Leo      | Verified | None        |
| pair15 | Leo      | Verified | None        |
| pair16 | Mudasir  | Verified | None        |
| pair17 | Mudasir  | Verified | None        |
| pair18 | Mudasir  | Verified | None        |
| pair19 | Mudasir  | Verified | None        |
| pair20 | Mudasir  | Verified | None        |
| pair21 | Michell  | Verified | None        |
| pair22 | Michell  | Verified | None        |
| pair23 | Michell  | Verified | None        |
| pair24 | Michell  | Verified | None        |
| pair25 | Michell  | Verified | None        |

## Verification Summary

- Total file pairs: 25
- Total source files: 50
- Total XML files: 25
- Total ground-truth mappings reviewed: 133
- Correct ground-truth mappings: 133
- Corrections required: 0
- Programming languages: Java, Python and JavaScript
- Verification date: December 5, 2026

## Dataset Coverage

| Type of Change                | Number of Pairs |
|-------------------------------|----------------:|
| Insertions                    | 4               |
| Deletions                     | 4               |
| Modifications and renaming    | 8               |
| Movements and reordering      | 4               |
| Line splitting                | 4               |
| Multiple simultaneous changes | 1               |
| Total                         | 25              |

## Verification Method

Each old and new source file was displayed with line numbers
and compared with its corresponding XML file.

The following types of changes were checked:

- Unchanged lines
- Inserted lines
- Deleted lines
- Modified lines
- Moved and reordered lines
- Split lines
- Multiple simultaneous changes

Deleted lines were represented using -1. Split lines were
verified against their corresponding multiple new line numbers.

The verification was performed through direct source-code
comparison, with AI assistance, rather than relying on the
algorithm's predicted mappings.

No corrections to the expected XML mappings were required.

## Final Evaluation Results

Following the final implementation improvements, the evaluation
script and automated unit tests were executed again on
December 18, 2026.

| Measurement                 | Result |
|-----------------------------|-------:|
| Evaluated file pairs        |     25 |
| Total mappings              |    133 |
| Correct mappings            |    133 |
| Incorrect mappings          |      0 |
| Accuracy                    |   100% |
| Automated unit tests passed |  30/30 |

The contributed dataset maintained its original accuracy
of 100% after the implementation improvements, including
merge detection, optimized similarity calculations and
parallel evaluation.

## Dataset Limitations

The contributed dataset contains small, controlled source-code
examples designed to test different types of line changes.

The 100% accuracy shows that the algorithm successfully
identified all expected mappings in these examples. However,
it does not mean that the algorithm will achieve the same
accuracy on larger or more complex real-world source files.

The professor's Eclipse dataset provides a more challenging
evaluation, on which the original implementation achieved
85.31% accuracy and the final implementation achieved
86.71% accuracy.

The context radius was adjusted using the instructor dataset,
so this improvement does not establish better accuracy on
unseen datasets.
