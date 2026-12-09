from modules.database import DatabaseManager
from modules.models import Textbook

class LibraryService:
    def __init__(self, db: DatabaseManager):
        self.db = db

    def add_textbook(self, title, inv_num, category, date, location) -> tuple:
        # Проверка на пустые поля
        if not title or not inv_num:
            return False, "ОШИБКА: Название и инвентарный номер обязательны для заполнения."

        book = Textbook(title, inv_num, category, date, location)
        
        if self.db.add_textbook(book):
            return True, "Учебник успешно добавлен!"
        else:
            return False, "Не удалось добавить учебник (возможно, такой номер уже есть)."

    def get_all_textbooks(self) -> list:
        return self.db.get_all_textbooks()