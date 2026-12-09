from task3 import neighbors
from sparse_check import count_sp_fastpow


def k_lab_sp(p):
    n = count_sp_fastpow(*p)
    best_s = 0.0
    best_name, best_p, best_n = "-", p, n

    for name, new_p in neighbors(p):
        input_change = max(
            abs(new - old) / max(abs(old), 1)
            for old, new in zip(p, new_p)
        )

        if input_change == 0:
            continue

        new_n = count_sp_fastpow(*new_p)
        output_change = abs(new_n - n) / max(n, 1)
        s = output_change / input_change

        if s > best_s:
            best_s = s
            best_name, best_p, best_n = name, new_p, new_n

    return n, best_s, best_name, best_p, best_n


def sparse_k_table():
    b_values = [10**6, 10**9, 10**12]

    print(f"{'b':>16} {'N_sp(p)':>8} {'k_lab':>18} "
          f"{'Возмущение':>12} {'N_sp(p`)':>9}")

    for b in b_values:
        p = (2, b, 1)
        n, k, name, new_p, new_n = k_lab_sp(p)

        print(f"{b:>16} {n:>8} {k:>18.2f} "
              f"{name:>12} {new_n:>9}")


if __name__ == "__main__":
    print()
    print("k_lab_sparse")
    sparse_k_table()
