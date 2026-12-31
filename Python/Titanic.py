import pandas as pd

df = pd.read_csv("Titanic-Dataset.csv")

df = df.drop_duplicates()

df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

df = df.drop(columns=["Cabin"])

print("First 10 Records:")
print(df.head(10))

print("\nNumber of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])

print("Total Passengers:", len(df))
print("Total Survivors:", df["Survived"].sum())

print("Average Age of Passengers:", df["Age"].mean())

print("\nPassengers in Each Class:")
print(df["Pclass"].value_counts().sort_index())