import os
import psycopg2
from modules.models import Textbook

class DatabaseManager:
    def __init__(self):
        self.connection = None

    def connect(self) -> bool:
        try:
            # Берем данные из переменных окружения (файл .env)
            self.connection = psycopg2.connect(
                dbname=os.getenv("DB_NAME", "library"),
                user=os.getenv("DB_USER", "postgres"),
                password=os.getenv("DB_PASSWORD", "postgres"),
                host=os.getenv("DB_HOST", "localhost"),
                port=os.getenv("DB_PORT", "5432")
            )
            return True
        except Exception as e:
            print(f"Ошибка подключения: {e}")
            return False

    def add_textbook(self, textbook: Textbook) -> bool:
        try:
            with self.connection.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO textbooks (title, inv_num, category, date, location)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (textbook.title, textbook.inv_num, textbook.category, textbook.date, textbook.location)
                )
            self.connection.commit()
            return True
        except psycopg2.errors.UniqueViolation:
            self.connection.rollback()
            print("Ошибка: Учебник с таким инвентарным номером уже существует!")
            return False
        except Exception as e:
            self.connection.rollback()
            print(f"Ошибка БД: {e}")
            return False

    def get_all_textbooks(self) -> list:
        try:
            with self.connection.cursor() as cur:
                cur.execute("SELECT id, title, inv_num, category, date, location FROM textbooks ORDER BY id")
                rows = cur.fetchall()
                # Превращаем строки из БД в объекты класса Textbook
                return [Textbook(row[1], row[2], row[3], str(row[4]), row[5], row[0]) for row in rows]
        except Exception as e:
            print(f"Ошибка при получении данных: {e}")
            return []