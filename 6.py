import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
column_names = [
    'Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness',
    'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age', 'Outcome'
]
df = pd.read_csv(url, header=None, names=column_names)
print("First 5 rows of the dataset:")
print(df.head())
print("\nDataset info:")
print(df.info())
data = df[['Age', 'Glucose', 'BMI', 'BloodPressure', 'Pregnancies']]
target = df['Outcome']
X_train, X_test, y_train, y_test = train_test_split(
    data, target, test_size=0.3, random_state=101
)
reg = LinearRegression()
reg.fit(X_train, y_train)
y_pred = reg.predict(X_test)
print("\nModel Evaluation:")
print('Coefficients:', reg.coef_)
print('Variance score (R²): {:.2f}'.format(reg.score(X_test, y_test)))
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
print('MSE:', mse)
print('RMSE:', rmse)
