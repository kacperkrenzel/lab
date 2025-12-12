import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

df = sns.load_dataset("tips")

print("=== INFO ===")
print(df.info())

print("\n=== OPIS STATYSTYCZNY ===")
print(df.describe(include='all'))

print("\n=== BRAKUJĄCE WARTOŚCI ===")
print(df.isna().sum())

group_day_sex = df.groupby(["day", "sex"]).agg(
    avg_total_bill=("total_bill", "mean"),
    avg_tip=("tip", "mean")
)
print("\n=== Średnie wartości wg dnia i płci ===")
print(group_day_sex)

df["tip_rate"] = df["tip"] / df["total_bill"]

group_tip_rate = df.groupby(["day", "time"]).agg(
    avg_tip_rate=("tip_rate", "mean")
)
print("\n=== Średni procent napiwków wg dnia i time ===")
print(group_tip_rate)

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="total_bill",
    y="tip_rate",
    hue="sex",
    alpha=0.7
)
plt.title("Zależność między total_bill a tip_rate")
plt.xlabel("Total bill")
plt.ylabel("Tip rate")
plt.show()
