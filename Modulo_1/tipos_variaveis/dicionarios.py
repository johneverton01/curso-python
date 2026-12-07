# Criando um dicionário de exemplo 
person = { 
  "name": "John",
  "age": 34,
  "city": "Belo Horizonte"  
 }

# Exibindo o dicionário
print("Meu dicionário de exemplo", person)

# Acessando valor por chave
print("Name", person["name"])
print("Age", person["age"])
print("City", person["city"])

person["last_name"] = "Santos"
print("Last name:", person["last_name"])

person["age"] = 35
print("Age", person["age"])

# Removendo um par chage-valor
del person["last_name"]
print("Meu dicionário de exemplo", person)

# Métodos: keys(), values(), items()

chaves = list(person.keys())
print("Chaves do dicionario", chaves)
print("Primeira chave", chaves[0])

#Método values
valores = list(person.values())
print("Valores dos dicionario", valores)
print("Primeiro valor do dicionario", valores[0])

# Método items
itens = list(person.items())
print("Pares chave-valor do dicionário", itens)
print("Primeira chave-valor: %s = %s" % (itens[0][0], itens[0][1]))