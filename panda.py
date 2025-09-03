import pandas as pd
import numpy as np


lst = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
df = pd.DataFrame(lst)
print(df)

print("-----------------------------------------------------")

data = {'name': ['tom', 'nick', 'krish', 'jack'],
        'age': [20, 21, 19, 18]}
df = pd.DataFrame(data)
print(df)

print("-----------------------------------------------------")


datas = {
    'Name': ['jai', 'princy', 'sathish', 'pavithra'],
    'age': [24, 27, 24, 22],
    'address': ['delhi', 'kannur', 'allahabad', 'kannuj'],
    'qualification': ['MA', 'MCA', 'Phd', 'None']
}
dfs = pd.DataFrame(datas)
print(dfs)
print(dfs[['Name', 'qualification']])

print("-----------------------------------------------------")


dic = {
    'first': [100, 90, np.nan, 95],
    'second': [30, 45, 56, np.nan],
    'third': [np.nan, 40, 80, 90]
}
dfa = pd.DataFrame(dic)
print(dfa.isnull())
