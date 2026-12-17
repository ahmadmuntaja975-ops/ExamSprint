"""Distribute integer study sessions by topic priority using largest remainders."""
import argparse
import json
from pathlib import Path
def analyze(weights, sessions):
    if sessions < 0 or min(weights.values()) < 0 or not sum(weights.values()):
        raise ValueError("Positive total weight required")
    quotas = {k: sessions * w / sum(weights.values()) for k, w in weights.items()}
    slots = {k: int(q) for k, q in quotas.items()}
    order = sorted(quotas, key=lambda k: slots[k] - quotas[k])
    for key in order[:sessions - sum(slots.values())]:
        slots[key] += 1
    return slots


EXAMPLE = {'weights': {'COAL': 5, 'OOP': 3, 'Stats': 2}, 'sessions': 7}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output == {"COAL":4,"OOP":2,"Stats":1}):
        raise AssertionError(output)
    print("Reference case passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Input JSON file")
    parser.add_argument("--test", action="store_true", help="Check reference case")
    parser.add_argument("--example", action="store_true", help="Print example input")
    args = parser.parse_args()
    if args.test:
        return self_test()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8")) if args.file else EXAMPLE
        value = data if args.example else analyze(**data)
        print(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
