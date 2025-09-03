import pandas as pd
df=pd.read_csv(r"C:\Users\CSE\ds\csv\iris.csv")
print(df.to_string())
print(df.describe())
print("-------------------------- this is end here---------------------------------------")
dfs=pd.read_csv(r"C:\Users\CSE\ds\csv\iris.txt",sep="\t")
print(dfs)
print("-------------------------- this is end here---------------------------------------")


url = 'https://en.wikipedia.org/wiki/History_of_Python'
dfa = pd.read_html(url)

df= dfa[0]
print("Columns found:", df.columns.tolist())

if 'Version' in df.columns and 'Release date' in df.columns:
    print("Version column:")
    print(df['Version'])
    print("\nRelease date column:")
    print(df['Release date'])
else:
    print("Columns 'Version' and/or 'Release date' not found in the table.")
