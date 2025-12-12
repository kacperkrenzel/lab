fruits = ["jabłko", "banan", "malina"]
person = {"name": "Ala", "age": 22}
numbers = {1, 2, 3, 3}

fruits.append("gruszka")
print("Lista owoców po dodaniu elementu:", fruits)

drugi_element = fruits[1]
print("Drugi element listy:", drugi_element)

numbers_list = [4, 8, 15, 16, 23, 42]
srednia = sum(numbers_list) / len(numbers_list)
print("Średnia z listy:", srednia)

print("Dane ze słownika:")
for key, value in person.items():
    print(key, ":", value)
