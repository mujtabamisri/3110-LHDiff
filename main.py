
import argparse
from pathlib import Path
from src.preprocessing import read_lines
from src.tracker import track
from src.report import print_report, export


def main():
    # Set up command-line arguments
    parser = argparse.ArgumentParser(
        description='Language-independent source line tracker'
    )

    parser.add_argument('old', help='Original source file')
    parser.add_argument('new', help='Updated source file')

    # Default similarity threshold is 0.55
    parser.add_argument('--threshold', type=float, default=0.55)

    # Optional JSON or CSV output file
    parser.add_argument('--export', help='Output .json or .csv file')

    args = parser.parse_args()

    # Validate the similarity threshold
    if not 0 <= args.threshold <= 1:
        parser.error('--threshold must be between 0 and 1')

    # Check that both input files exist
    for path in (args.old, args.new):
        if not Path(path).is_file():
            parser.error(f'Input file not found or not a file: {path}')

    # Validate the export file
    if args.export:
        target = Path(args.export)

        if target.suffix.lower() not in ('.json', '.csv'):
            parser.error('Export filename must end in .json or .csv')

        # Prevent accidental overwriting of input files
        if target.resolve() in (
            Path(args.old).resolve(),
            Path(args.new).resolve()
        ):
            parser.error('Export file cannot overwrite an input file')

    # Read the original and updated source files
    try:
        old_lines = read_lines(args.old)
        new_lines = read_lines(args.new)
    except (OSError, UnicodeError) as error:
        parser.error(f'Unable to read input files: {error}')

    # Track line mappings between the two versions
    rows = track(old_lines, new_lines, args.threshold)

    # Display the results
    print_report(rows)

    # Export results if requested
    if args.export:
        try:
            export(rows, args.export)
        except (OSError, ValueError) as error:
            parser.error(f'Unable to export results: {error}')

        print(f'Exported to {args.export}')


if __name__ == '__main__':
    main()
