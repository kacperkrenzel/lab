import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ---------------------------------------------------------------
# 1. Wczytanie danych
# ---------------------------------------------------------------
df = pd.read_csv("GlobalLandTemperaturesByMajorCity.csv")

# ---------------------------------------------------------------
# 2. Filtrowanie danych tylko dla Londynu
# ---------------------------------------------------------------
df_london = df[df["City"] == "London"].copy()

# ---------------------------------------------------------------
# 3. Poprawa formatu daty + filtry czasowe + czyszczenie
# ---------------------------------------------------------------
df_london["dt"] = pd.to_datetime(df_london["dt"])

# Dane od 1970 do 2020
df_london = df_london[(df_london["dt"].dt.year >= 1970) &
                      (df_london["dt"].dt.year <= 2020)]

# Usunięcie braków temperatury
df_london = df_london.dropna(subset=["AverageTemperature"])

# ---------------------------------------------------------------
# 4. Średnia roczna temperatura
# ---------------------------------------------------------------
df_london["year"] = df_london["dt"].dt.year
annual_temp = df_london.groupby("year")["AverageTemperature"].mean()

# ---------------------------------------------------------------
# 5. Wykres rocznej temperatury
# ---------------------------------------------------------------
plt.figure(figsize=(12, 5))
sns.lineplot(x=annual_temp.index, y=annual_temp.values)
plt.title("Średnia roczna temperatura w Londynie (1970–2020)")
plt.xlabel("Rok")
plt.ylabel("Temperatura [°C]")
plt.grid(True)
plt.show()

# ---------------------------------------------------------------
# 6. Różnica temperatur między okresami
# ---------------------------------------------------------------
mean_1970_1990 = annual_temp.loc[1970:1990].mean()
mean_2000_2020 = annual_temp.loc[2000:2020].mean()
difference = mean_2000_2020 - mean_1970_1990

print("\nŚrednia 1970–1990:", mean_1970_1990)
print("Średnia 2000–2020:", mean_2000_2020)
print("Różnica (ocieplenie):", difference)

# ---------------------------------------------------------------
# 7. Wykres z linią trendu
# ---------------------------------------------------------------
plt.figure(figsize=(12, 5))
sns.regplot(
    x=annual_temp.index,
    y=annual_temp.values,
    scatter_kws={"s": 20, "alpha": 0.6},
    line_kws={"color": "red"}
)
plt.title("Trend zmian temperatury (Londyn, 1970–2020)")
plt.xlabel("Rok")
plt.ylabel("Średnia temperatura [°C]")
plt.grid(True)
plt.show()
