import pandas as pd

data = { 
    "Imię": ["Ala", "Bartek", "Celina"], 
    "Wiek": [22, 25, 20],
    "Ocena": [4.5, 3.8, 5.0],
    "Rok studiów":[1,2,3]
} 

df = pd.DataFrame(data) 

display(df) 

print(df.describe()) 

sum = 0

for i in data["Ocena"]:
  sum += i

print(sum/len(data["Ocena"]))

for i in data["Ocena"]:
  if i <= 4:
    print(i)
    
