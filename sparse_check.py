def count_sp_naive(a: int, b: int, c: int) -> int:
    answer = 0
    k = 500
    y_values = {i * (b - 1) // (k - 1) for i in range(k)}

    for y in y_values:
        remains = 1

        for i in range(y):
            remains = (remains * a) % b

        if remains == c:
            answer += 1

    return answer


def count_sp_fastpow(a: int, b: int, c: int) -> int:
    answer = 0
    k = 500
    y_values = {i * (b - 1) // (k - 1) for i in range(k)}

    for y in y_values:
        remainder = pow(a, y, b)

        if remainder == c:
            answer += 1

    return answer


def count_sp_iter(a: int, b: int, c: int) -> int:
    answer = 0
    remainder = 1
    k = 500
    y_values = {i * (b - 1) // (k - 1) for i in range(k)}

    for y in range(b):
        if y in y_values and remainder == c:
            answer += 1

        remainder = (remainder * a) % b

    return answer


def check_sparse_results():
    b_values = [100, 1000, 10000, 100000]
    cases = [(2, 1), (3, 0), (5, 4)]

    print(f"{'a':>3} {'b':>8} {'c':>3} "
          f"{'naive':>10} {'fastpow':>10} {'iter':>10}")

    for b in b_values:
        for a, c in cases:
            naive = count_sp_naive(a, b, c)
            fastpow = count_sp_fastpow(a, b, c)
            iterative = count_sp_iter(a, b, c)

            assert naive == fastpow == iterative, (a, b, c)

            print(f"{a:>3} {b:>8} {c:>3} "
                  f"{naive:>10} {fastpow:>10} {iterative:>10}")


if __name__ == "__main__":
    print()
    print("Sparse_check")
    check_sparse_results()
