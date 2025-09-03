import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
iris_web = pd.read_csv(url)
print("Data loaded from web:")
print(iris_web.head())
print("--------------------------------------------------")


iris_web.to_csv("iris.txt", sep='\t', index=False)
iris_web.to_excel("iris.xlsx", index=False)



iris_txt = pd.read_csv("iris.txt", sep='\t')
print("Data read from text file:")
print(iris_txt.head())
print("--------------------------------------------------")



iris_excel = pd.read_excel("iris.xlsx")
print("Data read from Excel file:")
print(iris_excel.head())
print("--------------------------------------------------")



print("Basic Info:")
print(iris_web.info())
print("--------------------------------------------------")

print("Shape of Dataset:", iris_web.shape)
print("--------------------------------------------------")

print("Summary Statistics:")
print(iris_web.describe())
print("--------------------------------------------------")

print("Species Distribution:")
print(iris_web['species'].value_counts())
print("--------------------------------------------------")

print("Group by Species (Mean):")
print(iris_web.groupby('species').mean(numeric_only=True))
print("--------------------------------------------------")

print("Correlation Matrix:")
print(iris_web.corr(numeric_only=True))
print("--------------------------------------------------")


sns.pairplot(iris_web, hue='species')
plt.suptitle("Iris Dataset Pairplot", y=1.02)
plt.show()

sns.heatmap(iris_web.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title("Correlation Matrix")
plt.show()
