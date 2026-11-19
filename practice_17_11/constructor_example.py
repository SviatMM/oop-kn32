class Book:
    """Простий клас для демонстрації роботи конструктора __init__."""

    def __init__(self, title: str, author: str, year: int) -> None:
        """Конструктор класу: ініціалізує атрибути об'єкта при створенні."""
        self.title = title
        self.author = author
        self.year = year

    def get_info(self) -> str:
        """Повертає короткий опис книги."""
        return f"«{self.title}» — {self.author} ({self.year})"


if __name__ == "__main__":
    # Створення об'єктів (викликається конструктор __init__)
    book1 = Book("Кобзар", "Тарас Шевченко", 1840)
    book2 = Book("Чистий код", "Роберт Мартін", 2008)

    print("Об'єкт 1:", book1.get_info())
    print("Об'єкт 2:", book2.get_info())
    print("Назва першої книги (атрибут):", book1.title)
