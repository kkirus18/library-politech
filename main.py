
import sys
from dotenv import load_dotenv
from modules.database import DatabaseManager
from modules.service import LibraryService
from modules.menu_ui import MenuUI


def main():
    load_dotenv()

    db = DatabaseManager()
    if not db.connect():
        print("Не удалось подключиться к базе данных.")
        sys.exit(1)

    service = LibraryService(db)

    while True:
        MenuUI.print_main_menu()
        choice = input("\nВыберите пункт меню: ").strip()

        if choice == "1":
            print("\n--- ДОБАВЛЕНИЕ УЧЕБНИКА ---")
            title = input("Название: ").strip()
            inv_num = input("Инвентарный номер: ").strip()
            category = input("Категория: ").strip()
            date = input("Дата поступления (ГГГГ-ММ-ДД): ").strip()
            location = input("Место хранения: ").strip()

            success, message = service.add_textbook(
                title, inv_num, category, date, location
            )
            print(message)

        elif choice == "2":
            print("\n--- КАТАЛОГ УЧЕБНИКОВ ---")
            books = service.get_all_textbooks()

            if not books:
                print("Каталог пуст.")
            else:
                for book in books:
                    print(book)

        elif choice == "3":
            print("\n--- ПОИСК УЧЕБНИКА ---")
            print("Искать по: название, номер, категория")
            search_type = input("Тип поиска: ").strip()
            search_value = input("Что ищем: ").strip()

            books = service.search_textbooks(
                search_type, search_value
            )

            if not books:
                print("Учебники не найдены.")
            else:
                for book in books:
                    print(book)

        elif choice == "4":
            print("\n--- ИЗМЕНЕНИЕ МЕСТА ХРАНЕНИЯ ---")
            inv_num = input("Инвентарный номер: ").strip()
            new_location = input("Новое место хранения: ").strip()

            success, message = service.update_location(
                inv_num, new_location
            )
            print(message)

        elif choice == "5":
            print("\n--- УДАЛЕНИЕ УЧЕБНИКА ---")
            inv_num = input("Инвентарный номер: ").strip()

            success, message = service.delete_textbook(inv_num)
            print(message)

        elif choice == "0":
            print("Завершение работы. До свидания!")
            if db.connection:
                db.connection.close()
            break

        else:
            print("Неверный пункт меню.")


if __name__ == "__main__":
    main()
