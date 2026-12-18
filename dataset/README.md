
# Contributed Line-Tracking Dataset

## Overview

This dataset was created to evaluate the effectiveness of
the LHDiff line-tracking implementation across different
types of source code changes.

The dataset contains 25 pairs of source code files written
in Java, Python and JavaScript.

Each pair represents an original and modified version
of the same source code file.

## Dataset Summary

| Item                  | Count |
|-----------------------|------:|
| File pairs            |    25 |
| Source code files     |    50 |
| XML mapping files     |    25 |
| Ground-truth mappings |   133 |

## Programming Languages

| Language   | File pairs |
|------------|-----------:|
| Python     |          9 |
| Java       |          8 |
| JavaScript |          8 |
| Total      |         25 |

## Types of Changes

| Change type                   | File pairs |
|-------------------------------|-----------:|
| Insertions                    |          4 |
| Deletions                     |          4 |
| Modifications and renaming    |          8 |
| Movements and reordering      |          4 |
| Line splitting                |          4 |
| Multiple simultaneous changes |          1 |
| Total                         |         25 |

## Data Collection

The source code examples were created using controlled
changes to test different line-tracking situations.

Each original file was modified to create a second version.
The expected line mappings were determined by comparing
the original and modified source code.

These are controlled examples rather than revisions
collected from existing Git repositories.

The expected mappings were derived independently of
the line-tracking tool's predictions.

## Ground-Truth Mappings

Each file pair contains an XML file that stores the
expected correspondence between original and updated
source code lines.

Line numbering starts at 1.

A mapping to -1 indicates that the original line has
no corresponding line in the updated file.

Example:

```xml
<mapping old="1" new="1"/>
<mapping old="2" new="3"/>
<mapping old="3" new="-1"/>
```

An original line that splits into multiple lines can
have more than one expected target.

Example:

```xml
<mapping old="2" new="2"/>
<mapping old="2" new="3"/>
```

## Verification

The verification procedure involves comparing each
original file, modified file and corresponding XML
mapping file.

The verification records are documented in
`VERIFICATION.md`.

## Evaluation

Run the following command from the main project folder:

```powershell
py evaluate.py --dataset dataset --export results/new_dataset.csv
```

## Evaluation Results

| Measurement          |  Result |
|----------------------|--------:|
| File pairs evaluated |      25 |
| Total mappings       |     133 |
| Correct mappings     |     133 |
| Incorrect mappings   |       0 |
| Accuracy             | 100.00% |

## Limitations

The dataset consists of relatively small and controlled
source code examples.

Although it includes different programming languages
and types of changes, it does not represent the full
complexity of large real-world software projects.

The 100% accuracy obtained on this dataset does not
guarantee the same accuracy on other datasets.

The instructor-provided Eclipse dataset is evaluated
separately to provide an additional assessment of
the line-tracking technique.
