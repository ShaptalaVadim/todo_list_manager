# main.py
def display_menu():
    print("\n--- Менеджер Задач ---")
    print("1. Добавить задачу")
    print("2. Просмотреть задачи")
    print("3. Отметить задачу как выполненную")
    print("4. Удалить задачу")
    print("5. Выход")


def load_tasks():
              tasks = []
              if os.path.exists(TASKS_FILE):
                  with open(TASKS_FILE, 'r', encoding='utf-8') as f:
                      for line in f:
                          status, description = line.strip().split(' ', 1)
                          tasks.append({'status': status == '[x]', 'description': description})
              return tasks
          
def save_tasks(tasks):
              with open(TASKS_FILE, 'w', encoding='utf-8') as f:
                  for task in tasks:
                      status = '[x]' if task['status'] else '[ ]'
                      f.write(f"{status} {task['description']}\n")



def add_task():
              description = input("Введите описание новой задачи: ")
              tasks = load_tasks()
              tasks.append({'status': False, 'description': description})
              save_tasks(tasks)
              print(f"Задача '{description}' добавлена.")




def main():
    while True:
        display_menu()
        choice = input("Выберите опцию: ")
        if choice == '1':
                      add_task()
        elif choice == '5':
            print("Выход из программы.")
            break
        else:
            print("Функционал пока не реализован.")

if __name__ == "__main__":
    main()
