import matplotlib
matplotlib.use('TkAgg') 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, roc_curve, auc
df = pd.read_csv('pima.csv')
print("Shape of dataset:", df.shape)
print("\nInfo:")
print(df.info())
print("\nMean:\n", df.mean())
print("\nMedian:\n", df.median())
print("\nMode:\n", df.mode().iloc[0])
print("\nStandard Deviation:\n", df.std())
print("\nVariance:\n", df.var())
print("\nSkewness:\n", df.skew())
print("\nKurtosis:\n", df.kurtosis())
print("\nDescribe:\n", df.describe())
X_lin = df[['Pregnancies']].values.reshape(-1, 1)
y_lin = df['Glucose'].values
X_train_lin, X_test_lin, y_train_lin, y_test_lin = train_test_split(X_lin, y_lin, test_size=0.3, random_state=42)
lin_model = LinearRegression()
lin_model.fit(X_train_lin, y_train_lin)
y_pred_lin = lin_model.predict(X_test_lin)
plt.figure(figsize=(8,6))
plt.scatter(X_test_lin, y_test_lin, color='blue', label='Actual')
plt.plot(X_test_lin, y_pred_lin, color='red', linewidth=2, label='Predicted')
plt.xlabel('Pregnancies')
plt.ylabel('Glucose')
plt.title('Linear Regression: Pregnancies vs Glucose')
plt.legend()
plt.show()
rmse = np.sqrt(mean_squared_error(y_test_lin, y_pred_lin))
print(f"Linear Regression RMSE: {rmse:.2f}")
X_log = df.drop(columns=['Outcome'])
y_log = df['Outcome']
X_train_log, X_test_log, y_train_log, y_test_log = train_test_split(X_log, y_log, test_size=0.3, random_state=42)
log_model = LogisticRegression(max_iter=1000)
log_model.fit(X_train_log, y_train_log)
y_pred_proba = log_model.predict_proba(X_test_log)[:, 1]
fpr, tpr, thresholds = roc_curve(y_test_log, y_pred_proba)
roc_auc = auc(fpr, tpr)
plt.figure(figsize=(8,6))
plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC curve (area = {roc_auc:.2f})')
plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Receiver Operating Characteristic - Logistic Regression')
plt.legend(loc="lower right")
plt.show()