fruits = ["jabłko", "banan", "malina"] 

person = {"name": "Ala", "age": 22} 

numbers = {1, 2, 3, 3} 

fruits.append("test")
print(fruits[1])

avg = [4, 8, 15, 16, 23, 42]
sum = 0
for i in avg:
  sum += i

print(sum/len(avg))

for key, value in person.items():
  print(f"Key: {key}, Value: {value}")