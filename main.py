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
            building = input("Корпус: ").strip()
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

        elif choice == "3":
            print("\n--- ПОИСК ---")
            search_type = input("Искать по (название/номер/категория): ").strip().lower()
            search_value = input("Введите значение: ").strip()
            books = service.search_textbooks(search_type, search_value)
            if not books:
                print("Ничего не найдено.")
            else:
                for book in books:
                    print(book)

        elif choice == "4":
            print("\n--- ИЗМЕНЕНИЕ КОРПУСА ---")
            number = input("Инвентарный номер учебника: ").strip()
            new_building = input("Новый корпус: ").strip()
            success, message = service.update_location(number, new_building)
            print(f"\n{message}")

        elif choice == "5":
            print("\n--- УДАЛЕНИЕ ---")
            number = input("Инвентарный номер для удаления: ").strip()
            confirm = input(f"Точно удалить {number}? (y/n): ").lower()
            if confirm == 'y':
                success, message = service.delete_textbook(number)
                print(f"\n{message}")
            else:
                print("Отменено.")

        elif choice == "6":
            print("\n--- ОТЧЁТ ПО КАТЕГОРИЯМ ---")
            rows = db.report_by_category()
            if not rows:
                print("Нет данных для отчёта.")
            else:
                for category, count in rows:
                    print(f"{category}: {count} шт.")

        elif choice == "7":
            print("\n--- ОТЧЁТ ПО КОРПУСАМ ---")
            rows = db.report_by_building()
            if not rows:
                print("Нет данных для отчёта.")
            else:
                for building, count in rows:
                    print(f"Корпус {building}: {count} шт.")

        elif choice == "0":
            print("Завершение работы. До свидания!")
            if db.connection:
                db.connection.close()
            break
        else:
            print("ОШИБКА: Неверный ввод.")

if __name__ == "__main__":
    main()