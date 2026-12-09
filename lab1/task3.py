from full_range import count_iter


def neighbors(p):
    a, b, c = p
    result = [
        ('c+1', (a, b, (c + 1) % b)),
        ('c-1', (a, b, (c - 1) % b)),
        ('a+1', ((a + 1) % b, b, c)),
        ('a-1', ((a - 1) % b, b, c)),
    ]
    for step in (1, -1):
        new_b = b + step
        if new_b >= 2:
            name = 'b+1' if step == 1 else 'b-1'
            result.append((name, (a % new_b, new_b, c % new_b)))
    return result


def k_lab(p):
    n = count_iter(*p)
    best_s = 0
    best_name, best_p, best_n = '-', p, n

    for name, new_p in neighbors(p):
        input_change = max(
            abs(new - old) / max(abs(old), 1)
            for old, new in zip(p, new_p)
        )
        if input_change == 0:
            continue
        new_n = count_iter(*new_p)
        output_change = abs(new_n - n) / max(n, 1)
        s = output_change / input_change
        if s > best_s:
            best_s = s
            best_name, best_p, best_n = name, new_p, new_n

    return n, best_s, best_name, best_p, best_n


if __name__ == "__main__":
    print()
    print("K_lab")
    points = [
        (2, 7, 4), (2, 7, 3), (3, 11, 1), (3, 13, 0),
        (3, 13, 1), (3, 13, 2), (5, 13, 0), (2, 17, 0),
        (3, 17, 9), (2, 17, 1),
    ]

    print(f"{'p':>12} {'N':>3} {'k_lab':>9} "
          f"{'change':>7} {'new_p':>12} {'new_N':>6}")
    for p in points:
        n, k_laba, name, new_p, new_n = k_lab(p)
        print(f"{str(p):>12} {n:>3} {k_laba:>9.4f} "
              f"{name:>7} {str(new_p):>12} {new_n:>6}")
