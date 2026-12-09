from task3 import k_lab


def mini_research():
    zero_count = 0
    multiple_count = 0
    max_k = -1
    max_point = None
    stable_point = None
    n_counts = [0] * 51

    for b in range(2, 51):
        for a in range(b):
            for c in range(b):
                p = (a, b, c)
                n, k, _, _, _ = k_lab(p)

                n_counts[n] += 1

                if n == 0:
                    zero_count += 1
                elif n >= 2:
                    multiple_count += 1

                if k > max_k:
                    max_k = k
                    max_point = p

                if stable_point is None and b >= 3 and k == 0:
                    stable_point = p

    print(f"Точек с N = 0: {zero_count}")
    print(f"Точек с N >= 2: {multiple_count}")
    print(f"Максимальная k_lab: {max_k}")
    print(f"Точка максимума: {max_point}")
    print(f"Пример устойчивой точки: {stable_point}")

    print()
    print("N\tКоличество точек")

    for n, count in enumerate(n_counts):
        print(f"{n}\t{count}")


def change_N_table():
    print(f"{'b':>3} {'Всего точек':>12} {'Точек с изменением N':>22} {'Доля':>12}")

    for b in range(2, 51):
        changed_count = 0

        for a in range(b):
            for c in range(b):
                p = (a, b, c)
                _, k, _, _, _ = k_lab(p)

                if k > 0:
                    changed_count += 1

        total_count = b * b
        share = changed_count / total_count
        share_text = f"{share:.8f}"

        print(f"{b:>3} {total_count:>12} {changed_count:>22} {share_text:>12}")


if __name__ == "__main__":
    print()
    print("Mini_research")
    mini_research()

    print()
    print("N_change")
    change_N_table()
