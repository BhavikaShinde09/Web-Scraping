import pandas as pd 
df = pd.read_excel("Movies_data.xlsx")
print(df.isnull().sum())