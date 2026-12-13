
from modules.database import DatabaseManager
from modules.models import Textbook


class LibraryService:
    def __init__(self, db: DatabaseManager):
        self.db = db

    def add_textbook(self, title, inv_num, category, date, location) -> tuple:
        if not title or not inv_num:
            return False, "ОШИБКА: Название и инвентарный номер обязательны."

        book = Textbook(title, inv_num, category, date, location)

        if self.db.add_textbook(title, inv_num, category, date, location):
            return True, "Учебник успешно добавлен!"

        return False, "Не удалось добавить учебник (возможно, такой номер уже существует)."

    def get_all_textbooks(self) -> list:
        return self.db.get_all_textbooks()

    def search_textbooks(self, search_type, search_value) -> list:
        return self.db.search_textbooks(search_type, search_value)

    def update_location(self, inv_num, new_location) -> tuple:
        if self.db.update_textbook_location(inv_num, new_location):
            return True, "Место хранения изменено."

        return False, "Учебник с таким инвентарным номером не найден."

    def delete_textbook(self, inv_num) -> tuple:
        if self.db.delete_textbook(inv_num):
            return True, "Учебник удалён."

        return False, "Учебник с таким инвентарным номером не найден."
