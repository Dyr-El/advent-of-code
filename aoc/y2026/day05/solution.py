"""Puzzle solution entry points."""

from collections import deque
from itertools import product


def replace_digits(s: str, a: str, b: str) -> str:
    """Replace all occurrences of digit a with digit b in string s."""
    return int(s.replace(a, b))


def create_button_functions(buttons):
    buttonfunctions = {}
    for button in buttons:
        button = button.strip("[]")
        if button.startswith("*"):
            buttonfunctions[f"[{button}]"] = lambda x, n=int(button[1:]): x * n
        elif button.startswith("/"):
            buttonfunctions[f"[{button}]"] = lambda x, n=int(button[1:]): x // n
        elif button == "bksp":
            buttonfunctions[f"[{button}]"] = lambda x: x // 10
        elif button == "oct":
            buttonfunctions[f"[{button}]"] = lambda x: int(oct(x)[2:])
        elif "->" in button:
            start, end = map(int, button.split("->"))
            buttonfunctions[f"[{button}]"] = lambda x, s=start, e=end: replace_digits(
                str(x), str(s), str(e)
            )
        else:
            buttonfunctions[f"[{button}]"] = lambda x, n=int(button): int(
                str(x) + str(n)
            )
    return buttonfunctions


def bread_th_first_search(buttonfunctions, max_length=None):
    results = set([0])
    remaining = deque([0])
    while remaining:
        x = remaining.popleft()
        for f in buttonfunctions:
            new_x = buttonfunctions[f](x)
            if max_length is not None and len(str(new_x)) >= max_length:
                continue
            if new_x not in results:
                results.add(new_x)
                remaining.append(new_x)
    return results


def part1(raw: str) -> int | str:
    buttons = raw.split()
    buttonfunctions = create_button_functions(buttons)
    results = set([0])
    for i in range(1, 4):
        for b in product(buttonfunctions, repeat=i):
            x = 0
            for f in b:
                x = buttonfunctions[f](x)
            if x not in results:
                results.add(x)
    return sum(results)


def part2(raw: str) -> int | str:
    buttons = raw.split()
    buttonfunctions = create_button_functions(buttons)
    results = bread_th_first_search(buttonfunctions, max_length=5)
    return sum(results)
