import pandas as pd

def load_data(file_path):
    df = pd.read_excel(file_path)
    return df

# Change this path accordingly
FILE_PATH = "/Users/debasispurohit/Documents/pythoncsv/BCA 2023 Batch 3rd Sem.xls"
df = load_data(FILE_PATH)

# Ensure the columns are correct
print(df.head())  