class Textbook:
    """Класс предметной сущности — учебник."""
    def __init__(self, title: str, number: str, category: str, date_received: str, building: str, id: int = None):
        self.id = id
        self.title = title
        self.number = number
        self.category = category
        self.date_received = date_received
        self.building = building

    def __str__(self):
        return f"[{self.id}] {self.title} | Номер: {self.number} | Категория: {self.category} | Дата: {self.date_received} | Корпус: {self.building}"