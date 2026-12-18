"""Evaluate line tracking against XML reference mappings."""

import argparse
import csv
import json
import os
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
import xml.etree.ElementTree as ET

from src.preprocessing import read_lines
from src.tracker import track


# Collect file pairs and their expected mappings
def collect_pairs(root, include_unchecked=False):

    jobs = []
    skipped = []

    for xml in sorted(Path(root).rglob("*.xml")):

        tree = ET.parse(xml).getroot()
        pairs = []

        # Instructor-provided dataset
        if tree.tag == "TEST":

            stem = Path(tree.attrib["FILE"]).stem

            for version in tree.findall("VERSION"):

                n = int(version.attrib["NUMBER"])

                if n == 1:
                    continue

                if (
                    version.get("CHECKED") != "TRUE"
                    and not include_unchecked
                ):
                    skipped.append(
                        f"{xml.name}: version {n} unchecked"
                    )
                    continue

                expected = [
                    (
                        int(x.attrib["ORIG"]),
                        int(x.attrib["NEW"])
                    )
                    for x in version.findall("LOCATION")
                ]

                pairs.append((
                    xml.parent / f"{stem}_1.java",
                    xml.parent / f"{stem}_{n}.java",
                    expected
                ))

        # Our contributed dataset
        elif tree.tag == "mappings":

            expected = [
                (
                    int(x.attrib["old"]),
                    int(x.attrib["new"])
                )
                for x in tree.findall("mapping")
            ]

            pairs.append((
                xml.parent / tree.attrib["old"],
                xml.parent / tree.attrib["new"],
                expected
            ))

        else:
            raise ValueError(f"Unknown XML format: {xml}")

        for old, new, expected in pairs:

            jobs.append((
                str(xml.relative_to(root)),
                old,
                new,
                expected
            ))

    return jobs, skipped


# Evaluate one file pair
def evaluate_pair(job, threshold):

    pair, old, new, expected = job

    a = read_lines(old)
    b = read_lines(new)

    predictions = {
        row["old"]: row["new"] or [-1]
        for row in track(a, b, threshold)
        if row["old"] is not None
    }

    details = []

    for i, j in expected:

        if not 1 <= i <= len(a):
            raise ValueError(
                f"Invalid original line in {pair}: {i}"
            )

        if not (j == -1 or 1 <= j <= len(b)):
            raise ValueError(
                f"Invalid updated line in {pair}: {j}"
            )

        pred = predictions.get(i, [])
        correct = j in pred

        if correct:
            error = ""
        elif not pred:
            error = "missing"
        elif j == -1:
            error = "spurious"
        elif pred == [-1]:
            error = "eliminated"
        else:
            error = "wrong target"

        details.append({
            "pair": pair,
            "version": new.name,
            "old": i,
            "expected": j,
            "predicted": ",".join(map(str, pred)),
            "correct": correct,
            "error": error
        })

    return details


# Evaluate the complete dataset
def evaluate(root, threshold=0.55,
             include_unchecked=False,
             workers=1, progress=False):

    root = Path(root)

    jobs, skipped = collect_pairs(
        root, include_unchecked
    )

    if not jobs:
        raise ValueError("No file pairs found")

    if workers < 1:
        raise ValueError("Workers must be positive")

    workers = min(workers, len(jobs))
    results = [None] * len(jobs)

    def show_progress(done, index):

        if progress:
            print(
                f"[{done}/{len(jobs)}] "
                f"Completed {jobs[index][2].name}",
                file=sys.stderr,
                flush=True
            )

    if progress:
        print(
            f"Evaluating {len(jobs)} file pairs "
            f"using {workers} worker(s)...",
            file=sys.stderr,
            flush=True
        )

    # Sequential evaluation
    if workers == 1:

        for index, job in enumerate(jobs):

            results[index] = evaluate_pair(
                job, threshold
            )

            show_progress(index + 1, index)

    # Parallel evaluation using multiple CPU cores
    else:

        with ProcessPoolExecutor(
            max_workers=workers
        ) as executor:

            futures = {
                executor.submit(
                    evaluate_pair, job, threshold
                ): index
                for index, job in enumerate(jobs)
            }

            for done, future in enumerate(
                as_completed(futures), 1
            ):

                index = futures[future]
                results[index] = future.result()

                show_progress(done, index)

    # Preserve the original ordering of evaluation results
    details = [
        row
        for rows in results
        for row in rows
    ]

    if not details:
        raise ValueError("No reference mappings found")

    correct = sum(row["correct"] for row in details)
    total = len(details)

    summary = {
        "total": total,
        "correct": correct,
        "incorrect": total - correct,
        "accuracy": 100 * correct / total,
        "pairs": len({
            (row["pair"], row["version"])
            for row in details
        }),
        "skipped": skipped
    }

    return summary, details


def main():

    parser = argparse.ArgumentParser(
        description=__doc__
    )

    parser.add_argument(
        "--dataset", type=Path, required=True
    )

    parser.add_argument(
        "--threshold", type=float, default=0.55
    )

    parser.add_argument(
        "--include-unchecked", action="store_true"
    )

    parser.add_argument(
        "--export", type=Path
    )

    parser.add_argument(
        "--workers",
        type=int,
        default=min(4, os.cpu_count() or 1)
    )

    parser.add_argument(
        "--quiet", action="store_true"
    )

    args = parser.parse_args()

    if not 0 <= args.threshold <= 1:
        parser.error(
            "Threshold must be between 0 and 1"
        )

    if args.workers < 1:
        parser.error("Workers must be positive")

    if args.export and args.export.suffix.lower() != ".csv":
        parser.error("Export filename must end in .csv")

    summary, rows = evaluate(
        args.dataset,
        args.threshold,
        args.include_unchecked,
        args.workers,
        not args.quiet
    )

    print(json.dumps(summary, indent=2))

    if args.export:

        args.export.parent.mkdir(
            parents=True, exist_ok=True
        )

        with args.export.open(
            "w", newline="", encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file, fieldnames=list(rows[0])
            )

            writer.writeheader()
            writer.writerows(rows)

        args.export.with_suffix(".json").write_text(
            json.dumps(summary, indent=2),
            encoding="utf-8"
        )


if __name__ == "__main__":
    main()
