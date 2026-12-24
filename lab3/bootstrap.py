import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

iris = pd.read_csv("iris.csv")
data = iris[iris["species"] == "versicolor"]["petal_length"]
n = len(data)

original_mean = data.mean()
original_median = data.median()

print("Количество наблюдений:", n)
print("Исходное среднее:", original_mean)
print("Исходная медиана:", original_median)

rng = np.random.default_rng(67)

means = []
medians = []

for i in range(1000):
    sample = rng.choice(data, size=n, replace=True)

    means.append(np.mean(sample))
    medians.append(np.median(sample))

results = pd.DataFrame({
    "mean": means,
    "median": medians
})

results.to_csv("bootstrap.csv", index=False)
print(results.head())

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].hist(means, bins=20, color="pink", edgecolor="black")
axes[0].axvline(original_mean, color="red", label="Исходное среднее")
axes[0].set_title("Распределение средних")
axes[0].set_xlabel("Среднее, см")
axes[0].set_ylabel("Количество выборок")
axes[0].legend()

axes[1].hist(medians, bins=20, color="pink", edgecolor="black")
axes[1].axvline(original_median, color="red", label="Исходная медиана")
axes[1].set_title("Распределение медиан")
axes[1].set_xlabel("Медиана, см")
axes[1].set_ylabel("Количество выборок")
axes[1].legend()

fig.tight_layout()
fig.savefig("graphics/bootstrap.png", dpi=300)
plt.show()

mean_std = results["mean"].std()
median_std = results["median"].std()

print("Стандартное отклонение средних:", round(mean_std, 4))
print("Стандартное отклонение медиан:", round(median_std, 4))