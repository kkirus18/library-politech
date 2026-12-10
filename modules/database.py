import os
import psycopg2
from dotenv import load_dotenv

from modules.models import Textbook


load_dotenv()



class DatabaseManager:
    def __init__(self):
        self.connection = None

    def connect(self) -> bool:
        """Устанавливает соединение с БД (требуется в main.py)."""
        try:
            self.connection = psycopg2.connect(
                host=os.getenv("DB_HOST", "localhost"),
                database=os.getenv("DB_NAME", "polytech_library"),
                user=os.getenv("DB_USER", "postgres"),
                password=os.getenv("DB_PASSWORD"),
                port=os.getenv("DB_PORT", "5432")
            )
            return True
        except psycopg2.Error as e:
            print(f"Ошибка подключения: {e}")
            return False

    def add_textbook(self, book: Textbook) -> bool:
        """Добавление учебника."""
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO textbooks (title, inv_num, category, date, location)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (book.title, book.inv_num, book.category, book.date, book.location)
                )
            self.connection.commit()
            return True
        except psycopg2.errors.UniqueViolation:
            self.connection.rollback()
            print("Ошибка: Учебник с таким номером уже существует!")
            return False
        except psycopg2.Error as error:
            self.connection.rollback()
            print(f"Ошибка добавления: {error}")
            return False

    def get_all_textbooks(self) -> list:
        """Получение всех учебников."""
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, title, inv_num, category, date, location
                    FROM textbooks
                    ORDER BY id
                    """
                )
                rows = cursor.fetchall()
                return [Textbook(r[1], r[2], r[3], str(r[4]), r[5], r[0]) for r in rows]
        except psycopg2.Error as error:
            print(f"Ошибка получения каталога: {error}")
            return []

    def search_textbooks(self, search_type: str, search_value: str) -> list:
        """Поиск по названию, номеру или категории."""
        columns = {
            "название": "title",
            "номер": "inv_num",
            "категория": "category"
        }
        search_type = search_type.strip().lower()

        if search_type not in columns:
            return []

        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    f"""
                    SELECT id, title, inv_num, category, date, location
                    FROM textbooks
                    WHERE {columns[search_type]} ILIKE %s
                    ORDER BY id
                    """,
                    (f"%{search_value}%",)
                )
                rows = cursor.fetchall()
                return [Textbook(r[1], r[2], r[3], str(r[4]), r[5], r[0]) for r in rows]
        except psycopg2.Error as error:
            print(f"Ошибка поиска: {error}")
            return []

    def update_textbook_location(self, inv_num: str, new_location: str) -> bool:
        """Изменение местоположения."""
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE textbooks
                    SET location = %s
                    WHERE inv_num = %s
                    """,
                    (new_location, inv_num)
                )
                updated = cursor.rowcount > 0
            self.connection.commit()
            return updated
        except psycopg2.Error as error:
            self.connection.rollback()
            print(f"Ошибка изменения: {error}")
            return False

    def delete_textbook(self, inv_num: str) -> bool:
        """Удаление учебника по номеру."""
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    """
                    DELETE FROM textbooks
                    WHERE inv_num = %s
                    """,
                    (inv_num,)
                )
                deleted = cursor.rowcount > 0
            self.connection.commit()
            return deleted
        except psycopg2.Error as error:
            self.connection.rollback()
            print(f"Ошибка удаления: {error}")
            return False

# Подключение к PostgreSQL
def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "polytech_library"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT", "5432")
    )


# Добавление учебника
def add_textbook(title, inv_num, category, date, location):
    connection = None

    try:
        connection = get_connection()

        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO textbooks
                (title, inv_num, category, date, location)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (title, inv_num, category, date, location)
            )

        connection.commit()
        return True, "Учебник успешно добавлен."

    except psycopg2.Error as error:
        if connection:
            connection.rollback()
        return False, f"Ошибка добавления учебника: {error}"

    finally:
        if connection:
            connection.close()


# Получение всех учебников
def get_all_textbooks():
    connection = None

    try:
        connection = get_connection()

        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, title, inv_num, category, date, location
                FROM textbooks
                ORDER BY id
                """
            )
            return cursor.fetchall()

    except psycopg2.Error as error:
        print(f"Ошибка получения каталога: {error}")
        return []

    finally:
        if connection:
            connection.close()


# Поиск учебников по названию, номеру или категории
def search_textbooks(search_type, search_value):
    connection = None

    columns = {
        "название": "title",
        "номер": "inv_num",
        "категория": "category"
    }

    search_type = search_type.strip().lower()

    if search_type not in columns:
        return []

    try:
        connection = get_connection()

        with connection.cursor() as cursor:
            cursor.execute(
                f"""
                SELECT id, title, inv_num, category, date, location
                FROM textbooks
                WHERE {columns[search_type]} ILIKE %s
                ORDER BY id
                """,
                (f"%{search_value}%",)
            )
            return cursor.fetchall()

    except psycopg2.Error as error:
        print(f"Ошибка поиска: {error}")
        return []

    finally:
        if connection:
            connection.close()


# Изменение местоположения учебника
def update_textbook(inv_num, new_location):
    connection = None

    try:
        connection = get_connection()

        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE textbooks
                SET location = %s
                WHERE inv_num = %s
                """,
                (new_location, inv_num)
            )

            updated = cursor.rowcount > 0

        connection.commit()

        if updated:
            return True, "Местоположение учебника изменено."

        return False, "Учебник с таким номером не найден."

    except psycopg2.Error as error:
        if connection:
            connection.rollback()
        return False, f"Ошибка изменения учебника: {error}"

    finally:
        if connection:
            connection.close()


# Удаление учебника
def delete_textbook(inv_num):
    connection = None

    try:
        connection = get_connection()

        with connection.cursor() as cursor:
            cursor.execute(
                """
                DELETE FROM textbooks
                WHERE inv_num = %s
                """,
                (inv_num,)
            )

            deleted = cursor.rowcount > 0

        connection.commit()

        if deleted:
            return True, "Учебник успешно удалён."

        return False, "Учебник с таким номером не найден."

    except psycopg2.Error as error:
        if connection:
            connection.rollback()
        return False, f"Ошибка удаления учебника: {error}"

    finally:
        if connection:
            connection.close()

