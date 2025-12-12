import pandas as pd

df = pd.read_csv('https://raw.githubusercontent.com/softhints/Pandas-Exercises-Projects/main/data/food_recipes.csv')

print("=== Informacje o danych ===")
print(df.info())

print("\n=== Statystyki opisowe ===")
print(df.describe(include='all'))

print("\n=== Liczba brakujących wartości ===")
print(df.isna().sum())

df_clean = df.drop_duplicates()

print("\nLiczba wierszy przed czyszczeniem:", len(df))
print("Liczba wierszy po usunięciu duplikatów:", len(df_clean))