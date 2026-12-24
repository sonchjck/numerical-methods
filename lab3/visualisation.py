import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go

synthetic = pd.read_csv("synthetic.csv")
iris = pd.read_csv("iris.csv")


# Задание 1

min_value = synthetic.min().min()
max_value = synthetic.max().max()
bins = np.linspace(min_value, max_value, 21)
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

for i, name in enumerate(["A", "B", "C"]):
    data = synthetic[name]

    axes[i].hist(data, bins=bins, edgecolor="black", color="pink")

    axes[i].axvline(data.mean(), color="red", label="Среднее")
    axes[i].axvline(data.median(), color="mediumpurple", linestyle="--", label="Медиана")

    axes[i].set_title(f"Выборка {name}")
    axes[i].set_xlabel("Значение")
    axes[i].set_ylabel("Количество элементов")
    axes[i].legend()

fig.tight_layout()
fig.savefig("graphics/histograms_ABC.png", dpi=300)
plt.show()


# Задание 2

data = synthetic["C"]
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

for i, n in enumerate([5, 15, 40]):
    bins = np.linspace(data.min(), data.max(), n + 1)

    axes[i].hist(data, bins=bins, color="pink", edgecolor="black")
    axes[i].set_title(f"Количество интервалов: {n}")
    axes[i].set_xlabel("Значение")
    axes[i].set_ylabel("Количество элементов")

fig.tight_layout()
fig.savefig("graphics/histograms_C.png", dpi=300)
plt.show()


# Задание 3

counts = iris["species"].value_counts()
shares = counts / counts.sum() * 100

fig, ax = plt.subplots(figsize=(7, 5))
ax.bar(counts.index, counts.values, color="pink", edgecolor="black")

for i in range(len(counts)):
    ax.text(i, counts.iloc[i] + 1,
            f"{counts.iloc[i]} ({shares.iloc[i]:.1f}%)",
            ha="center")

ax.set_title("Количество растений каждого вида")
ax.set_xlabel("Вид растения")
ax.set_ylabel("Количество растений")
ax.set_ylim(0, counts.max() * 1.2)

fig.tight_layout()
fig.savefig("graphics/species_counts.png", dpi=300)
plt.show()


# Задание 4

species = ["setosa", "versicolor", "virginica"]
data = []

for name in species:
    data.append(iris[iris["species"] == name]["petal_length"])

fig, ax = plt.subplots(figsize=(8, 5))

ax.boxplot(data, tick_labels=species,
           patch_artist=True,
           boxprops={"facecolor": "pink"},
           medianprops={"color": "red"})

ax.set_title("Распределение длины лепестка по видам")
ax.set_xlabel("Вид растения")
ax.set_ylabel("Длина лепестка, см")

fig.tight_layout()
fig.savefig("graphics/petal_boxplot.png", dpi=300)
plt.show()


# Задание 5

species = ["setosa", "versicolor", "virginica"]
colors = ["pink", "skyblue", "mediumpurple"]

fig, ax = plt.subplots(figsize=(8, 6))

for i, name in enumerate(species):
    data = iris[iris["species"] == name]

    ax.scatter(data["petal_length"],
               data["petal_width"],
               color=colors[i],
               label=name,
               edgecolor="black",
               alpha=0.8)

ax.set_title("Зависимость ширины лепестка от длины")
ax.set_xlabel("Длина лепестка, см")
ax.set_ylabel("Ширина лепестка, см")
ax.legend()

fig.tight_layout()
fig.savefig("graphics/petal_scatter.png", dpi=300)
plt.show()

fig = px.scatter(
    iris,
    x="petal_length",
    y="petal_width",
    color="species",
    color_discrete_sequence=colors,
    title="Зависимость ширины лепестка от длины",
    labels={
        "petal_length": "Длина лепестка, см",
        "petal_width": "Ширина лепестка, см",
        "species": "Вид растения"
    }
)

fig.write_html("graphics/petal_scatter.html", include_plotlyjs=True)
fig.show()


# Задание 6

features = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
corr = iris[features].corr(method="pearson")

print("Корреляционная матрица:")
print(corr.round(2).to_string())

fig = px.imshow(
    corr,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    title="Корреляционная матрица Iris"
)

fig.update_layout(
    xaxis_title="Признак",
    yaxis_title="Признак",
    coloraxis_colorbar_title="Корреляция"
)

fig.write_html("graphics/correlation.html", include_plotlyjs=True)
fig.show()


# Задание 7

max_corr = 0
feature1 = ""
feature2 = ""

for i in range(len(features)):
    for j in range(i + 1, len(features)):
        value = corr.iloc[i, j]

        if abs(value) > abs(max_corr):
            max_corr = value
            feature1 = features[i]
            feature2 = features[j]

print("\nНаиболее сильная корреляция:")
print(feature1, feature2)
print(round(max_corr, 4))


# Задание 8

def ecdf(data):
    x = np.sort(data)
    n = len(x)
    y = np.arange(1, n + 1) / n

    x = np.insert(x, 0, x[0])
    y = np.insert(y, 0, 0)

    return x, y


# Синтетические выборки в Matplotlib

fig, ax = plt.subplots(figsize=(9, 6))

for i, name in enumerate(["A", "B", "C"]):
    data = synthetic[name]
    x, y = ecdf(data)

    ax.step(x, y, where="post", color=colors[i], label=name)
    ax.axvline(data.median(), color=colors[i], linestyle="--")

ax.axhline(0.5, color="gray", linestyle=":")
ax.set_title("Эмпирические функции распределения A, B, C")
ax.set_xlabel("Значение")
ax.set_ylabel("Накопленная доля наблюдений")
ax.set_ylim(0, 1.05)
ax.legend()
ax.grid(alpha=0.3)

fig.tight_layout()
fig.savefig("graphics/ecdf_synthetic.png", dpi=300)
plt.show()


# Iris в Matplotlib

fig, ax = plt.subplots(figsize=(9, 6))

for i, name in enumerate(species):
    data = iris[iris["species"] == name]["petal_length"]
    x, y = ecdf(data)

    ax.step(x, y, where="post", color=colors[i], label=name)
    ax.axvline(data.median(), color=colors[i], linestyle="--")

ax.axhline(0.5, color="gray", linestyle=":")
ax.axvline(4, color="black", linestyle=":", label="Длина 4 см")
ax.set_title("Эмпирические функции распределения Iris")
ax.set_xlabel("Длина лепестка, см")
ax.set_ylabel("Накопленная доля наблюдений")
ax.set_ylim(0, 1.05)
ax.legend()
ax.grid(alpha=0.3)

fig.tight_layout()
fig.savefig("graphics/ecdf_iris.png", dpi=300)
plt.show()


# Подсчёт долей

print("\nДоля растений с длиной лепестка не более 4 см:")

for name in species:
    data = iris[iris["species"] == name]["petal_length"]
    share = (data <= 4).sum() / len(data)

    print(name, round(share, 4))


# Синтетические выборки в Plotly

fig = go.Figure()

for i, name in enumerate(["A", "B", "C"]):
    data = synthetic[name]
    x, y = ecdf(data)

    fig.add_trace(go.Scatter(
        x=x,
        y=y,
        mode="lines",
        line_shape="hv",
        line_color=colors[i],
        name=name
    ))

    fig.add_vline(
        x=data.median(),
        line_color=colors[i],
        line_dash="dash"
    )

fig.add_hline(y=0.5, line_color="gray", line_dash="dot")

fig.update_layout(
    title="Эмпирические функции распределения A, B, C",
    xaxis_title="Значение",
    yaxis_title="Накопленная доля наблюдений",
    yaxis_range=[0, 1.05]
)

fig.write_html("graphics/ecdf_synthetic.html", include_plotlyjs=True)
fig.show()


# Iris в Plotly

fig = go.Figure()

for i, name in enumerate(species):
    data = iris[iris["species"] == name]["petal_length"]
    x, y = ecdf(data)

    fig.add_trace(go.Scatter(
        x=x,
        y=y,
        mode="lines",
        line_shape="hv",
        line_color=colors[i],
        name=name
    ))

    fig.add_vline(
        x=data.median(),
        line_color=colors[i],
        line_dash="dash"
    )

fig.add_hline(y=0.5, line_color="gray", line_dash="dot")
fig.add_vline(x=4, line_color="black", line_dash="dot")

fig.update_layout(
    title="Эмпирические функции распределения Iris",
    xaxis_title="Длина лепестка, см",
    yaxis_title="Накопленная доля наблюдений",
    yaxis_range=[0, 1.05]
)

fig.write_html("graphics/ecdf_iris.html", include_plotlyjs=True)
fig.show()