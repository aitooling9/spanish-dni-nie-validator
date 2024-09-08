"""Command line entry point: python -m dni_nie ..."""
import argparse
import json
import sys

from . import validate_spanish_id


def _text(value):
    """'-' reads stdin, '@path' reads a file, anything else is used as given."""
    if value is None:
        return None
    if value == "-":
        return sys.stdin.read()
    if value.startswith("@"):
        with open(value[1:], encoding="utf-8", newline="") as fh:
            return fh.read()
    return value


def _json(value):
    return json.loads(value)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="dni-nie", description='Spanish DNI and NIE validator')
    parser.add_argument('id', help='DNI or NIE')
    args = parser.parse_args(argv)

    result = validate_spanish_id(_text(args.id))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
