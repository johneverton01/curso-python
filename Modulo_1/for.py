list = [1, 2, 3, 4, 5]

print("For utilizando list")
for elements in list:
  print(elements)

tupla = (1, 2, 3, 4, 5)

print("\nFor utilizando tupla")
for elements in tupla:
  print(elements)

print("\nFor utilizando Dicionário - chave")
person = {"name": "John", "age": 30, "city": "Sao Paulo"}

for chave in person.keys():
  print(chave)

print("\nFor utilizando Dicionário - values")
for valor in person.values():
  print(valor)

print("\nFor utilizando Dicionário - items")
for chave, valor in person.items():
  print(f"{chave}: {valor}")

  # range(): intervalo numérico
  # [0,1,2,3,4]
print("\nUtilizando a funcão range()")
for numero in range(5):
  print("Numero:", numero)

print("\nUtilizando a funcão range() com len()")
list = [1,2,3,4,5]
print(list)
for indice in range(0, len(list)):
  if indice == 3:
    list[indice] = 5
  else:
    list[indice] = 0
print(list)


# enumerate()
list_enumerate = ["a", "b", "c"]
for indice, valor in enumerate(list_enumerate):
  print(f"{indice}: {valor}")
  if indice == 1:
    print("Indice 1")
