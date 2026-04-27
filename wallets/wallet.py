from dataclasses import dataclass, InitVar, field
from wallets.currency import Currency
from wallets.money import Money
from wallets.exceptions import NegativeValueException, NotComparisonException


@dataclass
class Wallet:
    initial_money: InitVar[Money | None] = None
    balance: dict[Currency, Money] = field(default_factory=dict)

    def __post_init__(self, initial_money: Money | None) -> None:
        if initial_money is not None:
            self.deposit(initial_money)

    def _validate_money(self, funds: Money) -> None:
        if not isinstance(funds, Money):
            raise NotComparisonException(
                "Transactions between different types are not possible"
            )

    def deposit(self, funds: Money) -> "Wallet":
        self._validate_money(funds)
        current_money: Money = self[funds.currency]

        self.balance[funds.currency] = current_money + funds

        return self

    def withdraw(self, funds: Money) -> "Wallet":
        self._validate_money(funds)
        current_money: Money = self[funds.currency]

        if current_money < funds:
            raise NegativeValueException

        self.balance[funds.currency] = current_money - funds

        return self

    @property
    def currencies(self) -> list[Currency]:
        return list(self.balance.keys())

    def __getitem__(self, currency: Currency) -> Money:
        return self.balance.get(currency, Money(0, currency))

    def __delitem__(self, currency: Currency) -> None:
        self.balance.pop(currency, None)

    def __len__(self) -> int:
        return len(self.balance)

    def __contains__(self, currency: Currency) -> bool:
        return currency in self.balance

    def __str__(self) -> str:
        return f"{self.balance}"
