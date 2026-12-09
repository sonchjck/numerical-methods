from full_range import count_iter


def sensitivity(p, new_p):
    n = count_iter(*p)
    new_n = count_iter(*new_p)

    input_change = max(
        abs(new - old) / max(abs(old), 1)
        for old, new in zip(p, new_p)
    )

    output_change = abs(new_n - n) / max(n, 1)
    return output_change / input_change


def print_task4_table():
    pairs = [
        ((3, 13, 0), (3, 13, 1)),
        ((3, 13, 2), (3, 13, 3)),
        ((5, 13, 0), (5, 13, 1)),
    ]

    print(f"{'p':>12} {'p′':>12} {'N(p)':>5} {'N(p′)':>6} {'S':>6}")

    for p, new_p in pairs:
        n = count_iter(*p)
        new_n = count_iter(*new_p)
        s = sensitivity(p, new_p)

        print(f"{str(p):>12} {str(new_p):>12} {n:>5} {new_n:>6} {s:>6g}")


if __name__ == "__main__":
    print()
    print("Task_4")
    print_task4_table()
