import pandas as pd

data = { 
    "Imię": ["Ala", "Bartek", "Celina"], 
    "Wiek": [22, 25, 20], 
    "Ocena": [4.5, 3.8, 5.0] 
} 

df = pd.DataFrame(data)

df["Rok studiów"] = [1, 2, 1]

avg = df["Ocena"].mean()

high = df[df["Ocena"] > 4]

print("DataFrame:")
print(df)
print("\nŚrednia ocena:", avg)
print("\nWiersze z oceną > 4:")
print(wysoka_ocena)