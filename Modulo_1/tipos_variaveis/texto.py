# Declaração
full_name = "John Everton"

full_name_aspas = """John
Everton"""

full_name_quebra = "John \
Santos"

name = "John"
last_name = "Santos"

# Formatação
print("Nome completo (1a forma):", full_name)
print("Nome completo (2a forma):" + full_name)
print("Nome completo (3a forma):" + "John" + "Santos")
print("Nome completo (4a forma):" + "John", "Santos")
print("Nome completo (5a forma):", full_name_aspas)
print("Nome completo (6a forma):", full_name_quebra)
print("Nome completo (7a forma): %s" % full_name)
print("Nome completo (8a forma): %s %s" % (name, last_name))
print(f"Nome completo (9a forma): {name} {last_name}")
print("Nome completo (20a forma): {} {}".format(name, last_name))
