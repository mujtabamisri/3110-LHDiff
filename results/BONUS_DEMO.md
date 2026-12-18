
# Bonus Task - Identification of Bug-Introducing Changes

## Objective

The objective of this demonstration is to determine whether
the developed line-tracking tool can identify a potential
bug-introducing commit by analyzing a bug-fixing commit.

The demonstration uses a controlled Git repository containing
three commits with a known bug-introducing change.

## Demonstration Scenario

A Java calculator function contains an incorrect mathematical
operator. An intermediate commit adds a comment, changing
the position of the buggy line. A final commit fixes the bug.

## Commit History

| Commit | Description                  | Buggy line |
|--------|------------------------------|------------|
| 1      | Add calculator function      | Line 3     |
| 2      | Add calculator documentation | Line 4     |
| 3      | Fix calculator bug           | Fixed      |

## Commit 1 - Bug Introduction

```java
public class Calculator {
    public int calculateTotal(int price, int quantity) {
        return price - quantity;
    }
}
```

The subtraction operator is incorrect because the total
purchase price should be calculated using multiplication.

## Commit 2 - Intermediate Change

```java
public class Calculator {
    // Calculate the total purchase price
    public int calculateTotal(int price, int quantity) {
        return price - quantity;
    }
}
```

The comment moves the buggy statement from line 3 to line 4.

The bug remains unchanged.

## Commit 3 - Bug Fix

```java
public class Calculator {
    // Calculate the total purchase price
    public int calculateTotal(int price, int quantity) {
        return price * quantity;
    }
}
```

The incorrect subtraction operator is replaced with
the multiplication operator.

## Reproducing the Demonstration

Run the following PowerShell commands from the main
LHDiff project folder.

### Step 1 - Create a Temporary Git Repository

```powershell
$repo = Join-Path $env:TEMP ("LHDiffDemo-" + (Get-Date -Format yyyyMMddHHmmss))

New-Item -ItemType Directory -Path $repo | Out-Null

git -C "$repo" init
git -C "$repo" config user.name "LHDiff Test"
git -C "$repo" config user.email "test@example.com"
```

### Step 2 - Create the Bug-Introducing Commit

```powershell
@'
public class Calculator {
    public int calculateTotal(int price, int quantity) {
        return price - quantity;
    }
}
'@ | Set-Content -Encoding ascii "$repo\Calculator.java"

git -C "$repo" add Calculator.java
git -C "$repo" commit -m "Add calculator function"

$origin = git -C "$repo" rev-parse HEAD
```

### Step 3 - Create the Intermediate Commit

```powershell
@'
public class Calculator {
    // Calculate the total purchase price
    public int calculateTotal(int price, int quantity) {
        return price - quantity;
    }
}
'@ | Set-Content -Encoding ascii "$repo\Calculator.java"

git -C "$repo" add Calculator.java
git -C "$repo" commit -m "Add calculator documentation"
```

### Step 4 - Create the Bug-Fixing Commit

```powershell
@'
public class Calculator {
    // Calculate the total purchase price
    public int calculateTotal(int price, int quantity) {
        return price * quantity;
    }
}
'@ | Set-Content -Encoding ascii "$repo\Calculator.java"

git -C "$repo" add Calculator.java
git -C "$repo" commit -m "Fix calculator bug"
```

### Step 5 - Run the Bug Analysis

```powershell
py bug_analysis.py "$repo" --export results/bug_analysis.json
```

### Step 6 - Verify the Expected Commit

```powershell
Write-Host "Expected bug-introducing commit: $origin"

Get-Content results/bug_analysis.json
```

The candidate commit should match the expected
bug-introducing commit stored in $origin.

Commit hashes may differ between executions because
Git generates hashes using commit content and metadata.

## Recorded Demonstration Results

The original demonstration was performed on December 5, 2026.

| Measurement                  | Result          |
|------------------------------|-----------------|
| Source file                  | Calculator.java |
| Original buggy line          | Line 3          |
| Buggy line after comment     | Line 4          |
| Bug-fixing commit detected   | Yes             |
| Bug-introducing commit found | Yes             |
| LHDiff prediction correct    | Yes             |
| Git blame prediction correct | Yes             |

### Recorded Commit Hashes

Bug-introducing commit:

85f06e094e523e48e82f6e543b9a623d374264c6

Intermediate commit:

80cdac209279cde616f751aebfa90cc21d59d121

Bug-fixing commit:

f49114dd649c34e6e7be13cc2fd60cdaa0c078f4

### Recorded Predictions

Expected bug-introducing commit:

85f06e094e523e48e82f6e543b9a623d374264c6

LHDiff candidate:

85f06e094e523e48e82f6e543b9a623d374264c6

Git blame candidate:

85f06e094e523e48e82f6e543b9a623d374264c6

Both methods correctly identified the expected commit.

## Automated Bonus Evaluation

A separate automated evaluation was performed using
five controlled Git histories.

Run the evaluation using:

```powershell
py evaluate_bonus.py
```

| Method                | Correct | Incorrect | Total | Accuracy |
|-----------------------|--------:|----------:|------:|---------:|
| LHDiff-based tracking |       4 |         1 |     5 |   80.00% |
| Git blame             |       4 |         1 |     5 |   80.00% |

Both methods failed the identifier-renaming scenario.

The practical demonstration described above is separate
from the five automated evaluation scenarios.

## Limitations

- Commit messages may not always identify bug fixes correctly.
- Similar source code lines may produce incorrect mappings.
- Identifier renaming can interrupt backward line tracking.
- File renaming and merge commits are not fully supported.
- Addition-only bug fixes may not be detected.
- Controlled examples do not represent every real-world
  bug-fixing situation.
- Identifying a potential bug-introducing commit does not
  prove that the commit caused the bug.

## Conclusion

The practical demonstration shows that the line-tracking
implementation can trace a buggy statement backward through
an intermediate source code change and identify its original
bug-introducing commit.

The automated evaluation achieved 80% accuracy across five
controlled scenarios.

Git blame achieved the same accuracy. Therefore, the results
do not establish that the LHDiff-based approach performs
better than Git blame.
