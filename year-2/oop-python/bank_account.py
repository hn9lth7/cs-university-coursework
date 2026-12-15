from typing import TypeVar, Generic, Sequence

T = TypeVar('T')

class Account(Generic[T]):
    def __init__(self, account_id: T, name: str, credit: int, personal: float) -> None:
        self._id: T = account_id
        self._name: str = name
        self._credit: int = credit
        self._personal: float = personal

    def get_id(self) -> T:
        return self._id

    def get_name(self) -> str:
        return self._name

    def get_credit(self) -> int:
        return self._credit

    def get_personal(self) -> float:
        return self._personal

    def get_available(self) -> float:
        return float(self._credit + self._personal)

    def __str__(self) -> str:
        return (f"id: {self._id}, ПІБ: {self._name}, "
                f"кредитний рахунок: {self._credit}, "
                f"особистий рахунок: {self._personal}, "
                f"доступно: {self.get_available()}")

class Bank(Generic[T]):
    def __init__(self, accounts: Sequence[Account[T]]) -> None:
        self._accounts = list(accounts) 

    def find_by_id(self, account_id: T) -> Account[T] | None:
        for acc in self._accounts:
            if acc.get_id() == account_id:
                return acc
        return None

    def print_info(self, account_id: T) -> None:
        acc = self.find_by_id(account_id)
        if acc is None:
            print(f"Клієнта з id {account_id} не знайдено")
        else:
            print(acc)

bank1 = Bank[int]([
    Account[int](1001, "Шевченко Тарас Григорович", 5000, 1250.75),
    Account[int](1002, "Українка Леся Петрівна", 0, 830.5),
    Account[int](1003, "Франко Іван Якович", 12000, 0.0),
])

print("Банк з числовими id")
bank1.print_info(1001)
bank1.print_info(1002)
bank1.print_info(1003)
bank1.print_info(9999)

bank2 = Bank[str]([
    Account[str]("sid5523", "Косач Ольга Петрівна", 3000, 450.25),
    Account[str]("ua-7701", "Лисенко Микола Віталійович", 0, 99.99),
])

print("\nБанк з рядковими id")
bank2.print_info("sid5523")
bank2.print_info("ua-7701")
bank2.print_info("unknown")