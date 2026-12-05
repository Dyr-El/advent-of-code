"""Puzzle solution entry points."""

from collections import deque
from itertools import product


def replace_digits(s: str, a: str, b: str) -> str:
    """Replace all occurrences of digit a with digit b in string s."""
    return int(s.replace(a, b))


def create_button_functions(buttons):
    button_functions = {}
    for button in buttons:
        button_content = button.strip("[]")
        if button_content.startswith("*"):
            button_functions[button] = lambda x, n=int(button_content[1:]): x * n
        elif button_content.startswith("/"):
            button_functions[button] = lambda x, n=int(button_content[1:]): x // n
        elif button_content == "bksp":
            button_functions[button] = lambda x: x // 10
        elif button_content == "oct":
            button_functions[button] = lambda x: int(oct(x)[2:])
        elif "->" in button_content:
            start, end = map(int, button_content.split("->"))
            button_functions[button] = lambda x, s=start, e=end: replace_digits(
                str(x), str(s), str(e)
            )
        else:
            button_functions[button] = lambda x, n=int(button_content): int(
                str(x) + str(n)
            )
    return button_functions


def bread_th_first_search(button_functions, max_length=None):
    results = set([0])
    remaining = deque([0])
    while remaining:
        x = remaining.popleft()
        for f in button_functions:
            new_x = button_functions[f](x)
            if max_length is not None and len(str(new_x)) >= max_length:
                continue
            if new_x not in results:
                results.add(new_x)
                remaining.append(new_x)
    return results


def part1(raw: str) -> int | str:
    buttons = raw.split()
    button_functions = create_button_functions(buttons)
    results = set([0])
    for i in range(1, 4):
        for b in product(button_functions, repeat=i):
            x = 0
            for f in b:
                x = button_functions[f](x)
            if x not in results:
                results.add(x)
    return sum(results)


def part2(raw: str) -> int | str:
    buttons = raw.split()
    buttonfunctions = create_button_functions(buttons)
    results = bread_th_first_search(buttonfunctions, max_length=5)
    return sum(results)
