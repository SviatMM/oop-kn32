from datetime import datetime


class Programmer:
    """Клас, що описує програміста та його першу програму."""

    def __init__(self, name: str, group: str, language: str = "Python") -> None:
        self.name = name
        self.group = group
        self.language = language
        self.started_at = datetime.now()

    def greet(self) -> str:
        return (
            f"Привіт! Мене звати {self.name} (група {self.group}). "
            f"Я почав програмувати на {self.language} о {self.started_at:%H:%M:%S}."
        )


if __name__ == "__main__":
    student = Programmer(name="Святослав", group="КН-32")
    print(student.greet())
