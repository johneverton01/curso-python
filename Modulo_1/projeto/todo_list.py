tasks_list = []
def add_task(tasks_list: list, task_name: str):
  task = {"task": task_name, "completed": False}
  tasks_list.append(task)
  print(f"Tarefa {task_name} foi adicionado com sucesso!!")
  return 

def see_task(tasks_list: list):
  print("\nLista de tarefas")
  for index, tasks_list in enumerate(tasks_list, start=1):
    status = "✓" if tasks_list["completed"] else " "
    task = tasks_list["task"]
    print(f"{index}. [{status}] {task}")
  return

def update_task(tasks_list: list, index_task: int, task: str):
  index = index_task - 1
  if index >= 0 and index < len(tasks_list):
    tasks_list[index]["task"] = task
    print(f"Tarefa {index_task} atualizada para {task}")
  else:
    print("Tarefa não encontrada, tente novamente")
  return

def completed_task(tasks_list: list, index_task: int):
  index = index_task - 1
  if index >= 0 and index < len(tasks_list):
    tasks_list[index]["completed"] = True
    print(f"Tarefa {index_task} concluída")
  else:
    print("Tarefa não encontrada, tente novamente")
  return

def delete_completed_task(tasks_list: list):
  for task in tasks_list:
    if task["completed"]:
      tasks_list.remove(task)
  print("Tarefas completadas foram deletadas.")
  return


while True:
  print("\n Menu do Gerenciador de Lista de tarefas:")
  print("1. Adicionar tarefa")
  print("2. Ver Tarefas")
  print("3. Atualizar Tarefa")
  print("4. Completar Tarefa")
  print("5. Deletar tarefas completadas")
  print("6. Sair")

  options = input("Digite a sua escolha: ")
  if options == "1":
    task = input("Digite o nome da tarefa que deseja adicionar: " )
    add_task(tasks_list, task)
  elif options == "2":
    see_task(tasks_list)
  elif options == "3":
    see_task(tasks_list)
    index_task = input("Digite o número da tarefa que deseja atulizar: ")
    task = input("Digite a nova tarefa: ")
    update_task(tasks_list, int(index_task), task)
  elif options == "4":
      see_task(tasks_list)
      index_task = input("Digite o número da tarefa que deseja completar: ")
      completed_task(tasks_list, int(index_task))
  elif options == "5":
    delete_completed_task(tasks_list)
    see_task(tasks_list)
  elif options == "6":
    break
  else:
    print("Opção invalida")

print("Programa finalizado")