from full_range import count_iter


def perturbations(a, b, c):
    n = count_iter(a, b, c)
    n_c_plus = count_iter(a, b, (c + 1) % b)
    n_c_minus = count_iter(a, b, (c - 1) % b)
    n_a_plus = count_iter((a + 1) % b, b, c)
    n_a_minus = count_iter((a - 1) % b, b, c)

    b_plus = b + 1
    n_b_plus = count_iter(a % b_plus, b_plus, c % b_plus)
    n_b_minus = '-'
    if b - 1 >= 2:
        b_minus = b - 1
        n_b_minus = count_iter(a % b_minus, b_minus,
                               c % b_minus)
    return (n, n_c_plus, n_c_minus, n_a_plus,
            n_a_minus, n_b_plus, n_b_minus)


def table_perturbations():
    a_values = [2, 3, 5]
    b_values = [7, 11, 13, 17]
    headers = ['a', 'b', 'c', 'N', 'N(c+)', 'N(c-)',
               'N(a+)', 'N(a-)', 'N(b+)', 'N(b-)']
    print(' '.join(f'{name:>6}' for name in headers))

    for b in b_values:
        for a in a_values:
            for c in range(b):
                counts = perturbations(a, b, c)
                row = (a, b, c) + counts
                print(' '.join(f'{value:>6}' for value in row))


if __name__ == "__main__":
    print()
    print("Table")
    table_perturbations()
