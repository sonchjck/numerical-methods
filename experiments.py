import math
from IPython.display import display
from methods import grid_search, dichotomy, golden_search, fibonacci_search, brent_search
from functions import functions, accuracies, errors

import matplotlib.pyplot as plt


def f(x):
    return (x - 0.37) ** 2
    

result = dichotomy(f, -2, 2, 0.0001, 1000)

lengths = []

for record in result["history"]:
    length = record["b"] - record["a"]
    lengths.append(length)

ratios = []

for i in range(len(lengths) - 1):
    ratio = lengths[i + 1] / lengths[i]
    ratios.append(ratio)

plt.figure(figsize=(12, 4))

plt.subplot(1, 2, 1)
plt.plot(range(len(lengths)), lengths, color="blue")
plt.title("Дихотомия: длина отрезка")
plt.xlabel("Количество сокращений")
plt.ylabel("Длина отрезка")

plt.subplot(1, 2, 2)
plt.plot(range(len(ratios)), ratios, color="orange")
plt.title("Дихотомия: отношение длин")
plt.xlabel("Номер сокращения")
plt.ylabel("Следующая длина / предыдущая длина")

plt.show()

result = golden_search(f, -2, 2, 0.0001, 1000)

lengths = []

for record in result["history"]:
    length = record["b"] - record["a"]
    lengths.append(length)

ratios = []

for i in range(len(lengths) - 1):
    ratio = lengths[i + 1] / lengths[i]
    ratios.append(ratio)

plt.figure(figsize=(12, 4))

plt.subplot(1, 2, 1)
plt.plot(range(len(lengths)), lengths, color="blue")
plt.title("Золотое сечение: длина отрезка")
plt.xlabel("Количество сокращений")
plt.ylabel("Длина отрезка")

plt.subplot(1, 2, 2)
plt.plot(range(len(ratios)), ratios, color="orange")
plt.ylim(0, 1)
plt.title("Золотое сечение: отношение длин")
plt.xlabel("Номер сокращения")
plt.ylabel("Следующая длина / предыдущая длина")

plt.show()

result = fibonacci_search(f, -2, 2, 0.0001, 1000)

lengths = []

for record in result["history"]:
    length = record["b"] - record["a"]
    lengths.append(length)

ratios = []

for i in range(len(lengths) - 1):
    ratio = lengths[i + 1] / lengths[i]
    ratios.append(ratio)

plt.figure(figsize=(12, 4))

plt.subplot(1, 2, 1)
plt.plot(range(len(lengths)), lengths, color="blue")
plt.title("Поиск фибоначчи: длина отрезка")
plt.xlabel("Количество сокращений")
plt.ylabel("Длина отрезка")

plt.subplot(1, 2, 2)
plt.plot(range(len(ratios)), ratios, color="orange")
plt.ylim(0, 1)
plt.title("Поиск фибоначчи: отношение длин")
plt.xlabel("Номер сокращения")
plt.ylabel("Следующая длина / предыдущая длина")

plt.show()

def f0(x):
    return 1


def f_boundary(x):
    return (x - 2) ** 2


methods = {
    "Сеточный поиск": grid_search,
    "Дихотомия": dichotomy,
    "Золотое сечение": golden_search,
    "Фибоначчи": fibonacci_search
}

print("Постоянная функция")
for name, method in methods.items():
    result = method(f0, -2, 2, 0.0001, 100000)

    print(name)
    print(f"x = {result['x']:.8f}")
    print(f"f(x) = {result['fx']:.4g}")
    print("Причина остановки:", result["reason"])
print()

print("Функция (x-2)^2")
for name, method in methods.items():
    result = method(f_boundary, -2, 2, 0.0001, 100000)

    print(name)
    print(f"x = {result['x']:.8f}")
    print(f"f(x) = {result['fx']:.4g}")
    print("Причина остановки:", result["reason"])

import pandas as pd

rows_accuracy = []

for eps_x in accuracies:
    for func_name, f in functions.items():
        for method_name, method in methods.items():

            nodes = math.ceil(4 / eps_x) + 1

            if method == grid_search and nodes > 100000:
                rows_accuracy.append({
                    "Функция": func_name,
                    "Метод": method_name,
                    "eps_x": eps_x,
                    "Причина": f"Превышен лимит ({nodes} узлов)"
                })
                continue

            result = method(f, -2, 2, eps_x, 100000)

            left, right = result["interval"]
            Ex, Ef = errors(func_name, result["x"], result["fx"])

            rows_accuracy.append({
                "Функция": func_name,
                "Метод": method_name,
                "eps_x": eps_x,
                "Nf": result["nf"],
                "L": right - left,
                "x": result["x"],
                "Ex": Ex,
                "Ef": Ef,
                "Причина": result["reason"]
            })

df_accuracy = pd.DataFrame(rows_accuracy)

for eps_x in accuracies:
    print(f"Результаты при eps_x = {eps_x}")
    display(df_accuracy[df_accuracy["eps_x"] == eps_x])

budgets = [10, 20, 40]
rows_budget = []

for budget in budgets:
    for func_name in ["f3", "f6"]:
        f = functions[func_name]

        for method_name, method in methods.items():
            result = method(f, -2, 2, 1e-12, budget)

            left, right = result["interval"]
            Ex, Ef = errors(func_name, result["x"], result["fx"])

            rows_budget.append({
                "Функция": func_name,
                "Метод": method_name,
                "Бюджет": budget,
                "Nf": result["nf"],
                "L": right - left,
                "x": result["x"],
                "Ex": Ex,
                "Ef": Ef,
                "Причина": result["reason"]
            })

df_budget = pd.DataFrame(rows_budget)

for budget in budgets:
    print(f"Результаты при N = {budget}")
    display(df_budget[df_budget["Бюджет"] == budget])

plt.figure(figsize=(15, 8))

for i, func_name in enumerate(functions):
    plt.subplot(2, 3, i + 1)

    for method_name in methods:
        data = df_accuracy[
            (df_accuracy["Функция"] == func_name) &
            (df_accuracy["Метод"] == method_name)
        ]

        plt.plot(data["eps_x"], data["Nf"],
                 marker="o", label=method_name)

    plt.xscale("log")
    plt.yscale("log")
    plt.title(func_name)
    plt.xlabel("eps_x")
    plt.ylabel("Nf")
    plt.legend()
    plt.grid()

plt.tight_layout()
plt.show()

for column in ["L", "Ex", "Ef"]:
    plt.figure(figsize=(15, 8))

    for i, func_name in enumerate(functions):
        plt.subplot(2, 3, i + 1)

        for method_name in methods:
            data = df_accuracy[
                (df_accuracy["Функция"] == func_name) &
                (df_accuracy["Метод"] == method_name)
            ]

            plt.plot(data["Nf"], data[column],
                     marker="o", label=method_name)

        plt.title(f"{func_name}: {column} от Nf")
        plt.xlabel("Nf")
        plt.ylabel(column)
        plt.xscale("log")
        plt.legend()
        plt.grid()

    plt.tight_layout()
    plt.show()

import numpy as np

def g(x):
    return min((x-1.2)**2, (x+0.8)**2+0.15)

plt.figure(figsize=(12, 4))

for i, (a, b) in enumerate([(-2, 2), (0.5, 2)]):
    xs = np.linspace(a, b, 500)
    ys = [g(x) for x in xs]

    plt.subplot(1, 2, i+1)
    plt.plot(xs, ys)
    plt.title(f"g(x) на [{a}, {b}]")
    plt.xlabel("x")
    plt.ylabel("g(x)")
    plt.grid()

plt.tight_layout()
plt.show()

rows_g = []
results_g = {}

for a, b in [(-2, 2), (0.5, 2)]:
    for method_name, method in methods.items():
        result = method(g, a, b, 1e-4, 100000)
        results_g[(a, b, method_name)] = result

        left, right = result["interval"]

        rows_g.append({
            "Отрезок": f"[{a}, {b}]",
            "Метод": method_name,
            "Nf": result["nf"],
            "L": right - left,
            "x": result["x"],
            "Ex": abs(result["x"] - 1.2),
            "Ef": result["fx"],
            "Причина": result["reason"]
        })

df_g = pd.DataFrame(rows_g)
display(df_g)

for a, b in [(-2, 2), (0.5, 2)]:
    print(f"Отрезок [{a}, {b}]")

    for method_name in methods:

        history = results_g[(a, b, method_name)]["history"]

        for k, step in enumerate(history):
            if not (step["a"] <= 1.2 <= step["b"]):
                print(method_name, k, (step["a"], step["b"]))
                break
        else:
            print(f'{method_name} - минимум не потерян')

rows_scale = []
results_scale = {}

for func_name in ["f3", "f5"]:
    f = functions[func_name]

    for A in [1e-12, 1, 1e12]:
        for B in [0, 1e16]:

            def scaled_f(x):
                return A * f(x) + B

            result = golden_search(scaled_f, -2, 2, 1e-6, 100000)
            results_scale[(func_name, A, B)] = result

            left, right = result["interval"]
            x = result["x"]

            rows_scale.append({
                "Функция": func_name,
                "A": A,
                "B": B,
                "x": x,
                "a": left,
                "b": right,
                "L": right - left,
                "Nf": result["nf"],
                "Ex": abs(x - 0.37),
                "Ef исходной": f(x),
                "Ef преобразованной": result["fx"] - B
            })

df_scale = pd.DataFrame(rows_scale)
display(df_scale)

methods_brent = {
    "Золотое сечение": golden_search,
    "Брент": brent_search
}

rows_brent = []

for eps_x in [1e-4, 1e-6]:
    for func_name in ["f3", "f4", "f5"]:
        f = functions[func_name]

        for method_name, method in methods_brent.items():
            result = method(f, -2, 2, eps_x, 100000)
            left, right = result["interval"]
            Ex, Ef = errors(func_name, result["x"], result["fx"])

            rows_brent.append({
                "Функция": func_name,
                "Метод": method_name,
                "eps_x": eps_x,
                "Nf": result["nf"],
                "L": right - left,
                "x": result["x"],
                "Ex": Ex,
                "Ef": Ef,
                "Причина": result["reason"]
            })

df_brent = pd.DataFrame(rows_brent)
display(df_brent)
