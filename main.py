# main.py
def display_menu():
    print("\n--- Менеджер Задач ---")
    print("1. Добавить задачу")
    print("2. Просмотреть задачи")
    print("3. Отметить задачу как выполненную")
    print("4. Удалить задачу")
    print("5. Выход")

def main():
    while True:
        display_menu()
        choice = input("Выберите опцию: ")

        if choice == '5':
            print("Выход из программы.")
            break
        else:
            print("Функционал пока не реализован.")

if __name__ == "__main__":
    main()
