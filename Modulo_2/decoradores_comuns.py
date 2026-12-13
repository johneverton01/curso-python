# @classMethod
# @staticmethod

class MinhaClass:

  valor = 10 # Atributo de class

  def __init__(self, name) -> None:
    self.name = name # Atributo da instância

  # requer uma instância para ser chamado
  def metodo_instancia(self):
    return f"Método de instância chamado para {self.name}"

  @classmethod
  def metodo_class(cls):
    return f"Método de classe chamado para valor={cls.valor}"

  @staticmethod
  def metodo_estatico():
    return "Método estatico chamado"


obj = MinhaClass(name="Classe exemplo")
print(obj.metodo_instancia())
print(MinhaClass.valor)
print(MinhaClass.metodo_class())
print(MinhaClass.metodo_estatico())

class Carro:
  def __init__(self, marca, modelo, ano) -> None:
    self.marca = marca
    self.modelo = modelo
    self.ano = ano

  @classmethod
  def criar_carro(cls, configuracao):
    marca, modelo, ano = configuracao.split(",")
    return cls(marca, modelo, int(ano))
  

configuracao1 = "Toyota, Corolla, 2022"
carro1 = Carro.criar_carro(configuracao1)

print(f"Marca: {carro1.marca}\nModelo:{carro1.modelo}\nAno: {carro1.ano}")

class Matematica:

  @staticmethod
  def somar(a, b):
    return a + b

print(Matematica.somar(a=10, b=15))