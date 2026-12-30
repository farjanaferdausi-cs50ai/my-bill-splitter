"""Command line: python -m splitter.cli <total> <person> [<person> ...]"""
import argparse

from .core import split_equal


def main():
    parser = argparse.ArgumentParser(description="Split a bill equally.")
    parser.add_argument("total", type=float, help="bill amount, e.g. 1200")
    parser.add_argument("people", nargs="*", help="names of the people sharing the bill")
    args = parser.parse_args()

    try:
        shares = split_equal(args.total, args.people)
    except ValueError as error:
        parser.error(str(error))

    for person, share in shares.items():
        print(f"{person:<10} pays {share:>10.2f}")


if __name__ == "__main__":
    main()
