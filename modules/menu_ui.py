import sys
from dotenv import load_dotenv
from modules.database import DatabaseManager
from modules.service import LibraryService
from modules.menu_ui import MenuUI

def main():
    load_dotenv()

    db = DatabaseManager()
    if not db.connect():
        print("КРИТИЧЕСКАЯ ОШИБКА: Не удалось подключиться к БД.")
        sys.exit(1)

    service = LibraryService(db)

    while True:
        MenuUI.print_main_menu()
        choice = input("\nВыберите пункт меню: ").strip()

        if choice == "1":
            print("\n--- ДОБАВЛЕНИЕ УЧЕБНИКА ---")
            title = input("Название: ").strip()
            number = input("Инвентарный номер: ").strip()
            category = input("Категория: ").strip()
            date_received = input("Дата поступления (ГГГГ-ММ-ДД): ").strip()
            building = input("Корпус/Место хранения: ").strip()

            success, message = service.add_textbook(title, number, category, date_received, building)
            print(f"\n{message}")

        elif choice == "2":
            print("\n--- КАТАЛОГ УЧЕБНИКОВ ---")
            books = service.get_all_textbooks()
            if not books:
                print("Каталог пуст.")
            else:
                for book in books:
                    print(book)

        elif choice == "0":
            print("Завершение работы. До свидания!")
            if db.connection:
                db.connection.close()
            break
        else:
            print("ОШИБКА: Неверный ввод.")

if __name__ == "__main__":
    main()