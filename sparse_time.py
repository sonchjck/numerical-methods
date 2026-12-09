from time import perf_counter
from sparse_check import count_sp_naive, count_sp_fastpow, count_sp_iter


def sparse_time_table():
    b_values = [10**3, 10**5, 10**7, 10**9, 10**12, 10**15]
    funcs = [count_sp_naive, count_sp_fastpow, count_sp_iter]

    previous = {}
    skipped = []

    print(f"{'b':>16} {'count_sp_naive':>22} "
          f"{'count_sp_fastpow':>22} {'count_sp_iter':>22}")

    for b in b_values:
        print(f"{b:>16}", end="")

        for func in funcs:
            if func != count_sp_fastpow and func in previous:
                old_b, old_time = previous[func]

                estimated_time = old_time * (b / old_b) * 3

                if estimated_time > 60:
                    print(f" {'не выполнять':>22}", end="")
                    skipped.append((b, func.__name__, estimated_time))
                    continue

            measurements = []

            for i in range(3):
                start = perf_counter()
                func(2, b, 1)
                elapsed = perf_counter() - start

                measurements.append(elapsed)

            average_time = sum(measurements) / len(measurements)
            previous[func] = (b, average_time)

            print(f" {average_time:>22.8f}", end="")

        print()

    if skipped:
        print("\nОценки времени с тройным запасом:")

        for b, name, estimated_time in skipped:
            print(f"b = {b}, {name}: примерно {estimated_time:.3g} с")


if __name__ == "__main__":
    print()
    print("Sparse_time")
    sparse_time_table()
