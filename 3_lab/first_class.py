class MyName:
    """Клас для знайомства з ООП у Python."""

    total_names = 0  # Class Variable

    def __init__(self, name=None) -> None:
        """Ініціалізація об'єкта з перевіркою та форматуванням імені."""
        if name is not None:
            if not isinstance(name, str) or not name.isalpha():
                raise ValueError("Ім'я може містити лише літери!")
            self.name = name.capitalize()
        else:
            self.name = self.anonymous_user().name

        MyName.total_names += 1
        self.my_id = self.total_names

    @property
    def whoami(self) -> str:
        """Повертає рядок з іменем."""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Повертає стандартну email-адресу."""
        return self.create_email()

    @property
    def full_name(self) -> str:
        """Повертає повний опис користувача у форматі User #<id>: <name> (<email>)."""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain: str = "itcollege.lviv.ua") -> str:
        """Instance method: формує email із можливістю змінити домен після '@'."""
        return f"{self.name}@{domain}"

    def name_length(self) -> int:
        """Повертає кількість літер в імені."""
        return len(self.name)

    def save_to_file(self, filename: str = "users.txt") -> None:
        """Додає запис про користувача у файл."""
        with open(filename, "a", encoding="utf-8") as f:
            f.write(self.full_name + "\n")

    @classmethod
    def anonymous_user(cls):
        """Class method: створює анонімного користувача."""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message: str = "Hello to everyone!") -> str:
        """Static method: повертає привітання."""
        return f"You say: {message}"


if __name__ == "__main__":
    print("Розпочинаємо створювати об'єкти!")

    names = ("Bohdan", "marta", "sviatoslav", None)
    all_names = {name: MyName(name) for name in names}

    for name, me in all_names.items():
        print(f"""{">*<" * 20}
This is object: {me}
This is object attribute: {me.name} / {me.my_id}
Name length: {me.name_length()}
Full name: {me.full_name}
Custom email: {me.create_email("gmail.com")}
This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
This is static {type(MyName.say_hello)}: {me.say_hello("Привіт від КН-32!")}
This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
{"<*>" * 20}""")
        me.save_to_file("users.txt")

    print(f"У списку names: {len(names)} елементи(ів), а MyName.total_names = {MyName.total_names}")

    # Перевірка валідації імені з цифрами
    try:
        MyName("Sviat123")
    except ValueError as e:
        print("Перехоплено очікувану помилку:", e)
