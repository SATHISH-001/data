import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("C:/Users/CSE/Downloads/diabetes.csv")
print("Any null values in dataset?:", df.isnull().values.any())
zero_counts = {
    'Pregnancies': (df['Pregnancies'] == 0).sum(),
    'Glucose': (df['Glucose'] == 0).sum(),
    'BloodPressure': (df['BloodPressure'] == 0).sum(),
    'SkinThickness': (df['SkinThickness'] == 0).sum(),
    'Insulin': (df['Insulin'] == 0).sum(),
    'BMI': (df['BMI'] == 0).sum(),
    'DiabetesPedigreeFunction': (df['DiabetesPedigreeFunction'] == 0).sum(),
    'Age': (df['Age'] == 0).sum()
}
print("Zero count for each variable:\n", zero_counts)
drop_glu = df.index[df['Glucose'] == 0].tolist()
drop_BP = df.index[df['BloodPressure'] == 0].tolist()
drop_skin = df.index[df['SkinThickness'] == 0].tolist()
drop_ins = df.index[df['Insulin'] == 0].tolist()
drop_BMI = df.index[df['BMI'] == 0].tolist()
to_drop = list(set(drop_glu + drop_BP + drop_skin + drop_ins + drop_BMI))
dia = df.drop(df.index[to_drop])
dia.info()
cor = dia.corr(method='spearman')
sns.heatmap(cor, annot=True, cmap="coolwarm")
plt.show()