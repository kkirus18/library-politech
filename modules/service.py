from modules.database import DatabaseManager
from modules.models import Textbook


class LibraryService:
    def __init__(self, db: DatabaseManager):
        self.db = db

    def add_textbook(self, title, number, category, date_received, building) -> tuple:
        if not title or not number:
            return False, "ОШИБКА: Название и номер обязательны."
        book = Textbook(title, number, category, date_received, building)
        if self.db.add_textbook(book):
            return True, "Учебник успешно добавлен!"
        return False, "Не удалось добавить (возможно, номер занят)."

    def get_all_textbooks(self) -> list:
        return self.db.get_all_textbooks()

    def search_textbooks(self, search_type, search_value) -> list:
        return self.db.search_textbooks(search_type, search_value)

    def update_location(self, number, new_building) -> tuple:
        if self.db.update_textbook_location(number, new_building):
            return True, "Корпус изменён."
        return False, "Учебник с таким номером не найден."

    def delete_textbook(self, number) -> tuple:
        if self.db.delete_textbook(number):
            return True, "Учебник удалён."
        return False, "Учебник с таким номером не найден."