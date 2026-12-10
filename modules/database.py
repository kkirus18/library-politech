import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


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
