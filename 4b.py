import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_diabetes


diabetes = load_diabetes()
df = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)


selected_cols = ['bmi', 'bp', 's5']
df = df[selected_cols]
df['target'] = diabetes.target

print("First 5 rows:")
print(df.head())


print("\nNull values:")
print(df.isnull().sum())


print("\nZero values count:")
print((df == 0).sum())


for col in selected_cols:
    zero_count = (df[col] == 0).sum()
    if zero_count > 0:
        median_val = df.loc[df[col] != 0, col].median()
        df.loc[df[col] == 0, col] = median_val
        print(f"Replaced {zero_count} zero values in '{col}' with median: {median_val}")

plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
sns.boxplot(data=df[selected_cols])
plt.title("Before Outlier Removal")


def remove_outliers_iqr(df, columns):
    df_clean = df.copy()
    for col in columns:
        Q1 = df_clean[col].quantile(0.25)
        Q3 = df_clean[col].quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
        before = df_clean.shape[0]
        df_clean = df_clean[(df_clean[col] >= lower) & (df_clean[col] <= upper)]
        after = df_clean.shape[0]
        print(f"Removed {before - after} outliers from '{col}'")
    return df_clean

df_clean = remove_outliers_iqr(df, selected_cols)


plt.subplot(1, 2, 2)
sns.boxplot(data=df_clean[selected_cols])
plt.title("After Outlier Removal")
plt.tight_layout()
plt.show()


print("\nSummary statistics after cleaning:")
print(df_clean.describe())