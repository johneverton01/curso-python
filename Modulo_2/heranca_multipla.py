class Animal:
  def __init__(self, name) -> None:
    self.name = name

  def emitir_som(self):
    pass

class Mamifero(Animal):
  def amamentar(self):
    return f"{self.name} está amamentando."

class Ave(Animal):
  def voar(self):
    return f"{self.name} está voando."

class Morcego(Mamifero, Ave):
  def emitir_som(self):
    return "Morcegos emitem sons ultrassônicos"

morcego = Morcego(name="Batman")

# Acessando método da class base 'Animal'
print("Nome do morcego:", morcego.name)
print("Som do morcego:", morcego.emitir_som())

# Acessando método das classes 'Mamifeto' e 'Ave'
print("Morcego amamentando:", morcego.amamentar())
print("Morcego voando:", morcego.voar())


