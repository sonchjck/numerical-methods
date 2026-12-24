import pandas as pd

synthetic = pd.read_csv("synthetic.csv")
iris = pd.read_csv("iris.csv")

features = [
    "sepal_length",
    "sepal_width",
    "petal_length",
    "petal_width"
]


def calculate_statistics(data):
    result = pd.DataFrame({
        "count": data.count(),
        "min": data.min(),
        "max": data.max(),
        "mean": data.mean(),
        "median": data.median(),
        "std": data.std(),
        "Q25": data.quantile(0.25),
        "Q75": data.quantile(0.75)
    })

    result["range"] = result["max"] - result["min"]
    result["IQR"] = result["Q75"] - result["Q25"]

    return result


synthetic_stats = calculate_statistics(synthetic)
print("Характеристики выборок A, B, C:")
print(synthetic_stats.round(4).to_string())


iris_stats = calculate_statistics(iris[features])
print("\nХарактеристики Iris:")
print(iris_stats.round(4))

species_stats = iris.groupby("species")["petal_length"].agg(
    ["count", "mean", "median", "std"]
)
print("\nДлина лепестка по видам:")
print(species_stats.round(4))

sorted_A = synthetic["A"].sort_values()
print("\nПервые пять элементов:")
print(sorted_A.head().round(4).to_list())
print("Последние пять элементов:")
print(sorted_A.tail().round(4).to_list())

print("\nВыборка с наибольшим стандартным отклонением:")
print(synthetic_stats["std"].idxmax())

print("\nПризнак Iris с наибольшим IQR:")
print(iris_stats["IQR"].idxmax())