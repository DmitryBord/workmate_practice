import pytest

from wallets.currency import Currency
from wallets.exceptions import NegativeValueException, NotComparisonException
from wallets.money import Money
from wallets.wallet import Wallet

rub = Currency.RUB
usd = Currency.USD


class TestMoney:
    def test_money_creation(self):
        m = Money(100, rub)
        assert m.value == 100
        assert m.currency == rub

    def test_deposit_same_currency(self):
        assert Money(10, rub) + Money(20, rub) == Money(30, rub)

    def test_deposit_different_currency(self):
        with pytest.raises(NotComparisonException):
            Money(10, rub) + Money(10, usd)

    def test_withdraw_valid(self):
        assert Money(50, rub) - Money(20, rub) == Money(30, rub)

    def test_comparison(self):
        assert Money(100, rub) > Money(50, rub)
        assert Money(50, rub) < Money(100, rub)
        assert Money(100, rub) == Money(100, rub)


class TestWallet:
    @pytest.fixture
    def empty_wallet(self):
        return Wallet()

    @pytest.fixture
    def rub_wallet(self):
        return Wallet(Money(500, rub))

    def test_initial_money(self, rub_wallet):
        assert rub_wallet[rub] == Money(500, rub)

    def test_initial_negative_money(self):
        with pytest.raises(NegativeValueException):
            Wallet(Money(-100, rub))

    def test_deposit_new_currency(self, empty_wallet):
        empty_wallet.deposit(Money(100, usd))
        assert empty_wallet[usd] == Money(100, usd)

    def test_deposit_existing_currency(self, rub_wallet):
        rub_wallet.deposit(Money(100, rub))
        assert rub_wallet[rub] == Money(600, rub)

    def test_withdraw_logic(self, rub_wallet):
        rub_wallet.withdraw(Money(200, rub))
        assert rub_wallet[rub] == Money(300, rub)

    def test_withdraw_to_negative(self, rub_wallet):
        with pytest.raises(NegativeValueException):
            rub_wallet.withdraw(Money(600, rub))

    def test_get_empty_currency(self, empty_wallet):
        assert empty_wallet[rub] == Money(0, rub)

    def test_del_item(self, rub_wallet):
        del rub_wallet[rub]
        assert rub not in rub_wallet.currencies
        assert len(rub_wallet) == 0

    def test_contains(self, rub_wallet):
        assert rub in rub_wallet
        assert usd not in rub_wallet

    def test_chaining(self, empty_wallet):
        empty_wallet.deposit(Money(100, rub)).deposit(Money(50, rub))
        assert empty_wallet[rub].value == 150

    def test_len(self, empty_wallet):
        empty_wallet.deposit(Money(10, rub))
        empty_wallet.deposit(Money(20, usd))
        assert len(empty_wallet) == 2
