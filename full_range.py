from time import perf_counter


def count_naive(a: int, b: int, c: int) -> int:
    answer = 0

    for y in range(b):
        remains = 1

        for i in range(y):
            remains = (remains * a) % b

        if remains == c:
            answer += 1

    return answer


def count_fastpow(a: int, b: int, c: int) -> int:
    answer = 0

    for y in range(b):
        remainder = pow(a, y, b)

        if remainder == c:
            answer += 1

    return answer


def count_iter(a: int, b: int, c: int) -> int:
    answer = 0
    remainder = 1

    for y in range(b):
        if remainder == c:
            answer += 1

        remainder = (remainder * a) % b

    return answer


if __name__ == "__main__":
    p = [(2, 7, 4), (2, 7, 3), (3, 11, 1), (0, 7, 0), (0, 7, 1)]
    funcs = [count_naive, count_fastpow, count_iter]

    print("Check_table")
    print(f"{'a':>3} {'b':>3} {'c':>3} {'naive':>8} {'fastpow':>8} {'iter':>8}")

    for case in p:
        a, b, c = case
        print(f"{a:>3} {b:>3} {c:>3}", end="")

        for func in funcs:
            print(f" {func(*case):>8}", end="")

        print()

    print()
    print("Time_from_b")
    b_values = [100, 300, 1000, 3000, 10000]
    funcs = [count_naive, count_fastpow, count_iter]

    print(f"{'b':>7} {'naive':>18} {'fastpow':>18} {'iter':>18}")

    for b in b_values:
        print(f"{b:>7}", end="")

        for func in funcs:
            measurements = []

            for i in range(3):
                start = perf_counter()
                func(2, b, 1)
                time = perf_counter() - start

                measurements.append(time)

            print(f" {sum(measurements)/len(measurements):>18.8f}", end="")

        print()
