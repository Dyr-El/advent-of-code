"""Puzzle solution entry points."""

from fractions import Fraction


def part1(raw: str) -> int | str:
    mp = {}
    for line in raw.splitlines():
        words = line.split(" ")
        if words[2] == "at":
            mp[words[0]] = (int(words[3].split(",")[0]), int(words[3].split(",")[1]))
        elif words[2] == "between":
            mp[words[0]] = ["between", words[3], words[5]]
        elif words[-2] == "from":
            mp[words[0]] = [
                "from",
                (int(words[2].split(",")[0]), int(words[2].split(",")[1])),
                words[-1],
            ]
        else:
            raise ValueError(f"Unknown line: {line}")
    positions = {}
    while True:
        for k, v in mp.items():
            if isinstance(mp[k], tuple):
                if k not in positions:
                    positions[k] = v
            if v[0] == "between":
                if v[1] in positions and v[2] in positions:
                    x = (positions[v[1]][0] + positions[v[2]][0]) // 2
                    y = (positions[v[1]][1] + positions[v[2]][1]) // 2
                    positions[k] = (x, y)
            elif v[0] == "from":
                if v[2] in positions:
                    x = positions[v[2]][0] + v[1][0]
                    y = positions[v[2]][1] + v[1][1]
                    positions[k] = (x, y)
        if "SHOVEL" in positions:
            return f"{positions['SHOVEL'][0]},{positions['SHOVEL'][1]}"
    raise NotImplementedError


def find_x(mp, positions, x):
    if x in positions:
        print(f"{x} is at {positions[x]}")
        return
    if x not in mp:
        print(f"{x} is not in mp")
        return
    if mp[x][0] == "between":
        print(f"{x} is between {mp[x][1]} and {mp[x][2]}")
        find_x(mp, positions, mp[x][1])
        find_x(mp, positions, mp[x][2])
    elif mp[x][0] == "from":
        print(f"{x} is {mp[x][1]} from {mp[x][2]}")
        find_x(mp, positions, mp[x][2])
    elif isinstance(mp[x], tuple):
        print(f"{x} is at {mp[x]}")


def extract_equations(raw: str):
    mp = []
    for line in raw.splitlines():
        words = line.split(" ")
        if words[2] == "at":
            symbol = words[0]
            position = (int(words[3].split(",")[0]), int(words[3].split(",")[1]))
            mp.append(((position, Fraction(1, 1)), (symbol, Fraction(-1, 1))))
        elif words[2] == "between":
            symbol1, symbol2, symbol3 = words[0], words[3], words[5]
            mp.append(
                (
                    (symbol2, Fraction(1, 2)),
                    (symbol3, Fraction(1, 2)),
                    (symbol1, Fraction(-1, 1)),
                )
            )
        elif words[-2] == "from":
            symbol1, symbol2 = words[0], words[-1]
            delta = (int(words[2].split(",")[0]), int(words[2].split(",")[1]))
            mp.append(
                (
                    (delta, Fraction(1, 1)),
                    (symbol2, Fraction(1, 1)),
                    (symbol1, Fraction(-1, 1)),
                )
            )
        else:
            raise ValueError(f"Unknown line: {line}")
    return mp


def find_equation_with_symbol(equations, symbol):
    for idx, eq in enumerate(equations):
        if any(x[0] == symbol for x in eq):
            return idx, eq
    return None, None


def normalize_equation(eq):
    d = dict()
    for symbol, coeff in eq:
        if symbol in d:
            d[symbol] += coeff
            if d[symbol] == 0:
                del d[symbol]
        else:
            d[symbol] = coeff
    return [(symbol, coeff) for symbol, coeff in d.items() if coeff != 0]


def normalize_equations(equations):
    new_equations = []
    for eq in equations:
        new_eq = normalize_equation(eq)
        if new_eq:
            new_equations.append(new_eq)
    return new_equations


def part2(raw: str) -> int | str:
    equations = extract_equations(raw)
    idx, eq = find_equation_with_symbol(equations, "X")
    equations = [equations[idx]] + equations[:idx] + equations[idx + 1 :]
    while True:
        symbols_to_eliminate = [
            symbol
            for symbol, _ in equations[0]
            if isinstance(symbol, str) and symbol != "X"
        ]
        if symbols_to_eliminate == []:
            x, y = 0, 0
            for symbol, coeff in equations[0][:-1]:
                dx, dy = symbol
                x += dx * coeff
                y += dy * coeff
            return f"{x},{y}"
        elimintating_symbol = symbols_to_eliminate[0]
        idx, eq = find_equation_with_symbol(equations[1:], elimintating_symbol)
        idx += 1
        for symbol, coeff in eq:
            if symbol == elimintating_symbol:
                coeff_to_eliminate = coeff
                break
        coeff_to_eliminate = coeff_to_eliminate * -1
        substituted_equation = []
        for symbol, coeff in eq:
            if symbol == elimintating_symbol:
                continue
            substituted_equation.append((symbol, coeff / coeff_to_eliminate))
        new_equations = []
        for eq in equations:
            if any(symbol == elimintating_symbol for symbol, _ in eq):
                new_eq = []
                for symbol, coeff in eq:
                    if symbol == elimintating_symbol:
                        for sub_symbol, sub_coeff in substituted_equation:
                            new_eq.append((sub_symbol, coeff * sub_coeff))
                    else:
                        new_eq.append((symbol, coeff))
                new_equations.append(new_eq)
            else:
                new_equations.append(eq)
        equations = normalize_equations(new_equations)
