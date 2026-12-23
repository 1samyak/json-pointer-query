"""Resolve RFC 6901 JSON Pointer strings in a loaded JSON document."""
import argparse
import json
import re
import sys

ARRAY_INDEX = re.compile(r"0|[1-9][0-9]*\Z")


def decode_token(token):
    """Decode ~0 and ~1, rejecting unsupported escape sequences."""
    if re.search(r"~(?![01])", token):
        raise ValueError("invalid pointer escape")
    return token.replace("~1", "/").replace("~0", "~")


def query(document, pointer):
    """Resolve a JSON Pointer (not its URI-fragment representation)."""
    if not isinstance(pointer, str):
        raise TypeError("pointer must be a string")
    if pointer == "":
        return document
    if not pointer.startswith("/"):
        raise ValueError("nonempty pointer must begin with /")
    for raw in pointer[1:].split("/"):
        token = decode_token(raw)
        if isinstance(document, dict):
            if token not in document:
                raise LookupError("object member not found")
            document = document[token]
        elif isinstance(document, list):
            if not ARRAY_INDEX.fullmatch(token):
                raise LookupError("invalid array index")
            # Avoid unbounded int conversion and reject out-of-range indices.
            if len(token) > len(str(len(document))) or int(token) >= len(document):
                raise LookupError("array index out of range")
            document = document[int(token)]
        else:
            raise LookupError("cannot traverse scalar")
    return document


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pointer")
    parser.add_argument("--file", help="JSON file; otherwise read stdin")
    args = parser.parse_args()
    try:
        if args.file:
            with open(args.file, encoding="utf-8") as source:
                document = json.load(source)
        else:
            document = json.load(sys.stdin)
        print(json.dumps(query(document, args.pointer), ensure_ascii=False, indent=2))
    except (ValueError, LookupError, OSError, UnicodeDecodeError) as exc:
        parser.exit(2, f"query failed: {type(exc).__name__}\n")


if __name__ == "__main__":
    main()
