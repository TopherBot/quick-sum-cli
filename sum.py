#!/usr/bin/env python3
"""quick-sum-cli: sum numbers passed as command‑line arguments.

Usage:
    python3 sum.py 1 2 3.5
    # => 6.5
"""
import sys

def parse_number(token: str):
    """Convert a string token to a float.
    Raises ValueError if conversion fails.
    """
    return float(token)

def main(argv):
    if len(argv) < 2:
        print("Usage: quick-sum-cli <num1> <num2> [...]")
        sys.exit(1)
    try:
        numbers = [parse_number(tok) for tok in argv[1:]]
    except ValueError as e:
        print(f"Error: unable to parse '{e.args[0]}' as a number.")
        sys.exit(1)
    total = sum(numbers)
    # Trim trailing .0 for integer results
    if total.is_integer():
        total = int(total)
    print(total)

if __name__ == "__main__":
    main(sys.argv)
