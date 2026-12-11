"""Puzzle solution entry points."""


def parse_input(raw: str) -> list[list[str]]:
    """Parse the input into a list of lists of strings."""
    operations = []
    for line in raw.splitlines():
        items = line.split()
        if items[3] == "+":
            op = "+"
            operand = int(items[4])
        else:
            op = "-"
            operand = int(items[2])
        if len(items) > 5:
            condition = (items[7], int(items[8]))
        else:
            condition = None
        operations.append((op, operand, condition))
    return operations


def perform_operation(acc: int, op: int, cond, operand: int) -> int:
    """Perform the operation on the accumulator."""
    if cond is not None:
        cond_op, cond_val = cond
        if cond_op == "<":
            if not acc < cond_val:
                return acc
        elif cond_op == ">":
            if not acc > cond_val:
                return acc
    if op == "+":
        return acc + operand
    else:
        return operand - acc


def perform_operations(acc: int, ops: list[list[str]]) -> int:
    """Perform the operations on the accumulator."""
    for op, operand, condition in ops:
        acc = perform_operation(acc, op, condition, operand)
    return acc


def part1(raw: str) -> int | str:
    ops = parse_input(raw)
    return perform_operations(2026, ops)


def part2(raw: str) -> int | str:
    ops = parse_input(raw)
    acc = [(2026, 2026)]
    for idx, (op, operand, condition) in enumerate(reversed(ops)):
        new_acc = list()
        for low, high in acc:
            if op == "+":
                prev_low = low - operand
                prev_high = high - operand
            else:
                prev_low = operand - high
                prev_high = operand - low
            if condition is not None:
                cond_op, cond_val = condition
                if cond_op == "<":
                    if (
                        prev_high < cond_val
                    ):  # Entire interval is affected by the condition
                        new_acc.append((prev_low, prev_high))
                        if low >= cond_val:
                            new_acc.append((low, high))
                        elif low < cond_val <= high:
                            new_acc.append((cond_val, high))
                    elif prev_low >= cond_val:
                        if high >= cond_val:
                            new_acc.append((max(low, cond_val), high))
                    if prev_low < cond_val and prev_high >= cond_val:
                        new_acc.append((prev_low, cond_val - 1))
                        if high >= cond_val:
                            new_acc.append((max(cond_val, low), high))
                else:  #  cond_op == ">"
                    if (
                        prev_low > cond_val
                    ):  # Entire interval is affected by the condition
                        new_acc.append((prev_low, prev_high))
                        if high <= cond_val:
                            new_acc.append((low, high))
                        elif low <= cond_val < high:
                            new_acc.append((low, cond_val))
                    elif prev_high <= cond_val:
                        if low <= cond_val:
                            new_acc.append((low, min(high, cond_val)))
                    elif prev_low <= cond_val and prev_high > cond_val:
                        new_acc.append((cond_val + 1, prev_high))
                        if low <= cond_val:
                            new_acc.append((low, min(high, cond_val)))
            else:
                new_acc.append((prev_low, prev_high))
        new_acc.sort()
        if not new_acc:
            return 0
        new_new_acc = [new_acc[0]]
        for low, high in new_acc[1:]:
            last_low, last_high = new_new_acc[-1]
            if low <= last_high + 1:
                new_new_acc[-1] = (last_low, max(last_high, high))
            else:
                new_new_acc.append((low, high))
        new_acc = new_new_acc
        # for low, high in new_acc:
        #     for a in (low, high):
        #         if perform_operations(a, ops[-1 - idx :]) != 2026:
        #             print(f"Invalid accumulator value: {a}")
        #             raise ValueError(f"Invalid accumulator value: {a}")
        # print(f"Invalids: {invalids}")
        # input("Press Enter to continue...")
        acc = new_acc
    return sum(high - low + 1 for low, high in acc)
