from dataclasses import dataclass
from wallets.currency import Currency
from wallets.exceptions import NotComparisonException, NegativeValueException
from functools import total_ordering


@total_ordering
@dataclass(slots=True, frozen=True)
class Money:
    # использовал float вместо decimal для упрощения тестирования
    value: float
    currency: Currency

    def __post_init__(self):
        if self.value < 0:
            raise NegativeValueException("Money cannot be negative")

    def _check_currency(self, other: "Money"):
        if self.currency != other.currency:
            raise NotComparisonException

    def __add__(self, other: "Money") -> "Money":
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)

        return Money(self.value + other.value, self.currency)

    def __sub__(self, other: "Money") -> "Money":
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)

        return Money(self.value - other.value, self.currency)

    def __eq__(self, other) -> bool:
        if not isinstance(other, Money):
            return NotImplemented

        return (self.value, self.currency) == (other.value, other.currency)

    def __lt__(self, other) -> bool:
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)

        return self.value < other.value

    def __str__(self) -> str:
        return f"{self.value}, {self.currency.value}"
