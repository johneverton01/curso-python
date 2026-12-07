def saudacao(nome: str):
  print(f"Olá {nome}")

print("\nChamando a função saudação")
saudacao('John')
saudacao('Andreza')

# Função com retorno

def quadrado(num: int):
  return num ** 2

print("\nChamando a função quadrado")
retorno_quadrado = quadrado(5)
print("Resultado da função quadrado:", retorno_quadrado)

# Função com multiplos parametros
def soma(num1: int, num2: int):
  return num1 + num2

print("\nChamando a função soma")
resultado_soma = soma(20, 50)
print("A soma dos numeros é:", resultado_soma)