#!/usr/bin/env python3
"""
capitalize_words.py - simple utility to capitalize a list of words.

Usage examples:
  python3 capitalize_words.py hello world
  echo -e "hello\nWORLD" | python3 capitalize_words.py --stdin --mode capitalize
  echo '["hello","world"]' | python3 capitalize_words.py --stdin --json --mode upper
"""

from typing import List
import argparse
import sys
import json


def capitalize_words(words: List[str], mode: str = "capitalize") -> List[str]:
    """Capitalize a list of words.

    Modes:
    - "capitalize": first character uppercase, rest lowercase (str.capitalize)
    - "upper": all letters uppercase
    - "title": title-case each word (str.title)
    """
    if mode not in {"capitalize", "upper", "title"}:
        raise ValueError(f"unknown mode: {mode!r}")
    if mode == "capitalize":
        return [w.capitalize() for w in words]
    if mode == "upper":
        return [w.upper() for w in words]
    return [w.title() for w in words]


def main():
    parser = argparse.ArgumentParser(description="Capitalize words.")
    parser.add_argument("words", nargs="*", help="Words to capitalize")
    parser.add_argument("--mode", choices=["capitalize", "upper", "title"], default="capitalize",
                        help="Capitalization mode (default: capitalize)")
    parser.add_argument("--stdin", action="store_true", help="Read newline-separated words from stdin")
    parser.add_argument("--json", action="store_true",
                        help="Input/Output as JSON list when used with --stdin or to output JSON")
    args = parser.parse_args()

    words = args.words
    if args.stdin:
        data = sys.stdin.read()
        if args.json:
            try:
                words = json.loads(data)
                if not isinstance(words, list):
                    raise ValueError
            except Exception:
                print("When --json is used, stdin must be a JSON array of strings.", file=sys.stderr)
                sys.exit(2)
        else:
            words = [line.rstrip("\n") for line in data.splitlines() if line.strip() != ""]
    if not words:
        parser.print_usage(sys.stderr)
        sys.exit(2)
    out = capitalize_words(words, mode=args.mode)
    if args.json:
        print(json.dumps(out))
    else:
        print("\n".join(out))


if __name__ == "__main__":
    main()
