# Declaração

my_list = [1, 2, 3, 4, 5, "john", True, False]

# Exivbir
print("Minha lista de exemplo", my_list)

# Exibir um item da lista
print("Minha lista[0]", my_list[0])
print("Minha lista[5]", my_list[5])

print("Minha lista[1:7]", my_list[1:7])
print("Minha lista[:6]", my_list[:6])
print("Minha lista[2:]", my_list[2:])

# Método de lista

# Método append(): Asiciona um elemento ao final da lista
my_list.append(6)
print("Após append(6):", my_list)

# Método index
indice = my_list.index(6)
print("Indice do elemento 6:", indice)

# Método insert: Insere  um elemento em um índice específico
my_list.insert(2, 10)
print("Após o insert(2, 10)", my_list)

# Método pop
elemento_removido = my_list.pop(3)
print("Elemento removido:", elemento_removido)
print("Após pop(3):", my_list)

# Método remove
my_list.remove(True)
print("Após o remove True:", my_list)

# Método sort
number_list = [2, 1, 4, 5, 6, 7, 0, 15, 3]
number_list.sort()
print("Após sort()", number_list)