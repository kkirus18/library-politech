class Textbook:
    """Класс предметной сущности — учебник."""
    def __init__(self, title: str, inv_num: str, category: str, date: str, location: str, id: int = None):
        self.id = id
        self.title = title
        self.inv_num = inv_num
        self.category = category
        self.date = date
        self.location = location

    def __str__(self):
        # Этот метод отвечает за то, как книга выглядит при выводе через print(book)
        return f"[{self.id}] {self.title} | Номер: {self.inv_num} | Категория: {self.category} | Дата: {self.date} | Место: {self.location}"