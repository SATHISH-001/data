import pandas as pd

print("Starting file reads...\n")


try:
    try:
        df_csv = pd.read_csv("iris.csv")
    except UnicodeDecodeError:
        print(" UTF-8 decode failed, trying with 'latin1' encoding...")
        df_csv = pd.read_csv("iris.csv", encoding='latin1')
    
    print(" CSV File Contents:")
    print(df_csv.to_string(index=False))
    print("\n Summary Statistics:")
    print(df_csv.describe(include='all'))

except FileNotFoundError:
    print(" CSV file 'iris.csv' not found.")
except pd.errors.ParserError:
    print(" File may not be a valid CSV. Trying to read as Excel...")
    try:
        df_csv = pd.read_excel("iris.csv")  
        print(" Excel File Contents:")
        print(df_csv.to_string(index=False))
        print("\nSummary Statistics:")
        print(df_csv.describe(include='all'))
    except Exception as e:
        print(f" Failed to read file as Excel: {e}")
except Exception as e:
    print(f" An unexpected error occurred while reading 'iris.csv': {e}")


try:
    df_txt = pd.read_csv("sample.txt", sep="\t")
    print("\n Text File Contents (sample.txt):")
    print(df_txt.to_string(index=False))
except FileNotFoundError:
    print("Text file 'sample.txt' not found.")
except Exception as e:
    print(f" Failed to read 'sample.txt': {e}")


import requests

url = 'https://en.wikipedia.org/wiki/History_of_Python'
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

try:
    response = requests.get(url, headers=headers)
    dfs = pd.read_html(response.text)  
    print(f"\nNumber of tables found on the page: {len(dfs)}")

    found = False
    for i, table in enumerate(dfs):
        if {'Version', 'Release date'}.issubset(table.columns):
            print(f"\n Python Version History (First 50 Rows from Table {i}):")
            print(table[['Version', 'Release date']].head(50).to_string(index=False)) 
            found = True
            break

    if not found:
        print(" No table with 'Version' and 'Release date' columns found.")

except Exception as e:
    print(f"Failed to read tables from Wikipedia: {e}")
