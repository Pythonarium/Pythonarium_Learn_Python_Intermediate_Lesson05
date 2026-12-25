class BankAccount:
    bank_name = "Pythonarium Bank"

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner              # public
        self._currency = "USD"          # _protected (convention)
        self.__balance = float(balance) # __private (name-mangled)

    @property
    def balance(self) -> float:
        return self.__balance

    @balance.setter
    def balance(self, amount: float) -> None:
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = float(amount)

    def deposit(self, amount: float) -> None:
        if self.is_valid_amount(amount):
            self.balance += amount

    @classmethod
    def from_cents(cls, owner: str, cents: int):
        return cls(owner, cents / 100)

    @staticmethod
    def is_valid_amount(amount: float) -> bool:
        return amount > 0

    def describe(self) -> str:
        return f"{self.owner} ({self.bank_name}): {self._currency} {self.balance:.2f}"


class SavingsAccount(BankAccount):
    def __init__(self, owner: str, balance: float = 0.0, rate: float = 0.04):
        super().__init__(owner, balance)
        self.rate = rate

    def describe(self) -> str:
        return f"{super().describe()} | APY {self.rate * 100:.1f}%"


checking = BankAccount.from_cents("Ada", 15000)
checking.deposit(50.0)
savings = SavingsAccount("Grace", 500.0, rate=0.05)

for acct in (checking, savings):
    print(acct.describe())
print("isinstance:", isinstance(savings, BankAccount))
print("issubclass:", issubclass(SavingsAccount, BankAccount))
