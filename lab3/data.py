import numpy as np
import pandas as pd
from sklearn.datasets import load_iris

rng = np.random.default_rng(67)

A = rng.normal(0, 1, 1000)
B = rng.uniform(-3, 3, 1000)
C1 = rng.normal(-2, 0.5, 500)
C2 = rng.normal(2, 0.5, 500)

C = np.concatenate((C1, C2))
rng.shuffle(C)

synthetic = pd.DataFrame({
    "A": A,
    "B": B,
    "C": C
})

synthetic.to_csv("synthetic.csv", index=False)
iris = load_iris(as_frame=True)

df = iris.data.copy()
df.columns = [
    "sepal_length",
    "sepal_width",
    "petal_length",
    "petal_width"
]
df["species"] = iris.target.map(dict(enumerate(iris.target_names)))
df.to_csv("iris.csv", index=False)

print("Первые пять строк:")
print(df.head())

print("\nРазмер таблицы:")
print(df.shape)

print("\nТипы столбцов:")
print(df.dtypes)

print("\nКоличество пропусков:")
print(df.isna().sum())

print("\nКоличество растений каждого вида:")
print(df["species"].value_counts())