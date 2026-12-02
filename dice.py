"""dice-roller: бросает кубики по записи вроде 2d6+3.

Примеры:
    python dice.py 2d6+3
    python dice.py 4d6 d20 1d100
"""
import argparse
import random
import re
import sys

PATTERN = re.compile(r"^(\d*)d(\d+)([+-]\d+)?$", re.IGNORECASE)


def roll(expr, rng=random):
    """Возвращает (броски, модификатор, итог) или поднимает ValueError."""
    m = PATTERN.match(expr.strip())
    if not m:
        raise ValueError(f"не понял «{expr}», нужен формат вида 2d6+3")
    count = int(m.group(1) or 1)
    sides = int(m.group(2))
    mod = int(m.group(3) or 0)
    if not 1 <= count <= 100:
        raise ValueError("кубиков может быть от 1 до 100")
    if not 2 <= sides <= 1000:
        raise ValueError("граней может быть от 2 до 1000")
    rolls = [rng.randint(1, sides) for _ in range(count)]
    return rolls, mod, sum(rolls) + mod


def main():
    parser = argparse.ArgumentParser(description="Бросает кубики: 2d6+3, d20, 4d6")
    parser.add_argument("exprs", nargs="+", help="записи бросков")
    args = parser.parse_args()
    status = 0
    for expr in args.exprs:
        try:
            rolls, mod, total = roll(expr)
        except ValueError as e:
            print(f"{expr}: ошибка, {e}", file=sys.stderr)
            status = 1
            continue
        mod_text = f" {'+' if mod >= 0 else '-'} {abs(mod)}" if mod else ""
        print(f"{expr}: {' + '.join(map(str, rolls))}{mod_text} = {total}")
    sys.exit(status)


if __name__ == "__main__":
    main()
