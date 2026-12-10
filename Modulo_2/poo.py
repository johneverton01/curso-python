# POO


# Classe exemplo
class Pessoa:
  def __init__(self, name: str, age: int) -> None:
    self.name = name
    self.age = age

  def saudacao(self):
    return f"Olá, meu nome é {self.name} e eu tenho {self.age} anos"

# Objetos

pessoa1 = Pessoa("John", 34)
mensagem = pessoa1.saudacao()

print(mensagem)

pessoa2 = Pessoa("Andreza", 26)
mensagem = pessoa2.saudacao()

print(mensagem)

