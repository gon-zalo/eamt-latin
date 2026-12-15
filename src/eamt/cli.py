import argparse
from eamt import preprocess, segment, align

def main():

    parser = argparse.ArgumentParser(description="Scripts for EAMT")
    subparsers = parser.add_subparsers(required=True, dest="command")

    preprocess_ = subparsers.add_parser("preprocess", help="Clean data")
    preprocess_.add_argument("--input", "-i", required=True, help="Directory or file to preprocess. If directory, it will preprocess all files inside it.")
    preprocess_.add_argument("--output", "-o", required=True, help="Directory in which to save the folder with the preprocessed files.")

    segment_ = subparsers.add_parser("segment", help="Segment data with yasbd")
    segment_.add_argument("--input", "-i", required=True, help="Directory or file to segment. If directory, it will segment all files inside it.")
    segment_.add_argument("--output", "-o", required=True, help="Directory in which to save the folder with the segmented files.")

    align_ = subparsers.add_parser("align", help="Align data with Bertalign")
    align_.add_argument("--src", "-s", required=True, help="Source file")
    align_.add_argument("--tgt", "-t", required=True, help="Target file")
    align_.add_argument("--max-align", required=False, type=int, action="store", help="Maximum number of segments to align. Default is 5.", default=5)
    align_.add_argument("--output", "-o", required=True, help="Directory in which to save the folder with the aligned files.")

    args = parser.parse_args()

    if args.command == "preprocess":
        preprocess.run(args.input, args.output)
    elif args.command == "segment":
        segment.run(args.input, args.output)
    elif args.command == "align":
        align.run(args.src, args.tgt, args.max_align, args.output)

if __name__ == "__main__":
    main()