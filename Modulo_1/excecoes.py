print("Exemplo de captura de exceções")

try:
  number = input("Digite um número inteiro: ")
  result = 10 / int(number)
except ValueError as e:
  print(f"Erro de value error: {e}")
  raise ValueError("Tipo de variaveis incompativeis")
except Exception as e:
  print(f"Erro: {e}")
else:
  print(f"Resultado: {result}")
finally:
  print("Operação finalizada")