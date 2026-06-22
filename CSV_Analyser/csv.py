import pandas as pd

df = pd.read_csv(r"C:\Users\varsh\Downloads\csv-data-analyzer-main\csv-data-analyzer-main\data.csv")
print(df.head())
 
print("First 5 rows:")
print(df.head())

print("\nSummary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())
