# %% [markdown]
# # Analiza danych filmowych – Movie Industry Dataset  
# **Autor:** [Kacper Krenzel i ChatGPT bo na codzień programuje w C# a python doprowadza mnie do nerwicy i nienawidzę go używać]  
# **Źródło danych:** Movie Industry Dataset (IMDb scrape)  
# **Format:** CSV  
# **Opis:**  
# Analiza budżetów filmów, przychodów oraz zależności między zmiennymi.  

# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Wczytanie CSV
df = pd.read_csv("moviedataset.csv", encoding="latin1")

# Podstawowe informacje
print(df.info())
display(df.head())

# %%
# Kolumna 'year' na int
df["year"] = pd.to_numeric(df["year"], errors="coerce")
df = df.dropna(subset=["budget", "gross", "year"])
df["year"] = df["year"].astype(int)

display(df.head())
print("Liczba wierszy po czyszczeniu:", len(df))

# %%
# Analizy statystyczne
print("Średni przychód filmu:", df["gross"].mean())
print("Mediana budżetu:", df["budget"].median())
print("Najniższy przychód:", df["gross"].min())

corr = df[["budget", "gross"]].corr()
print("\nKorelacja budżet–przychód:")
print(corr)

# %%
# Scatterplot budżet vs przychód z kolorem według roku
plt.figure(figsize=(12,6))
sns.scatterplot(
    data=df,
    x="budget",
    y="gross",
    hue="year",
    palette="turbo",
    alpha=0.6
)
plt.title("Zależność między budżetem a przychodem filmów")
plt.xlabel("Budżet (USD)")
plt.ylabel("Przychód (USD)")
plt.legend(title="Rok")
plt.show()


# %% [markdown]
#
# Analiza Movie Industry Dataset pokazuje lekką dodatnią korelację między budżetem a przychodem filmu.  
# Produkcje o większym budżecie zwykle osiągają wyższe przychody, jednak na wykresie widoczne są wyjątki, co sugeruje, że sukces kasowy nie zależy wyłącznie od nakładów finansowych.  
# W danych pojawia się wiele tytułów o niskim budżecie, które zarobiły ponadprzeciętnie dużo.  
# Największe budżety i przychody dotyczą głównie filmów z ostatnich lat, co może być efektem rosnących kosztów produkcji i globalnej ekspansji rynku kinowego.  
# Całość analizy ujawnia złożoną dynamikę przemysłu filmowego i potwierdza, że budżet jest silnym, lecz nie jedynym czynnikiem wpływającym na sukces finansowy filmu.
