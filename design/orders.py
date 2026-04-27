from dataclasses import dataclass


@dataclass
class Order:
    """There is no need to describe anything here."""


# Декоратор
class DiscountOrder(Order):
    def __init__(self, order: Order):
        self._order = order

    def get_cost(self) -> float:
        # Возвращаем стоимость заказа order
        # return self._order.get_cost()
        pass


class FixDiscount(DiscountOrder):
    def get_cost(self):
        # Меняем стоимость заказа фиксировано
        # return self._order.get_cost() - 200
        pass


class PercentDiscount(DiscountOrder):
    def get_cost(self):
        # Меняем стоимость заказа процентно
        # return self._order.get_cost() * 0.8
        pass


class LoyalCardDiscount(DiscountOrder):
    def get_cost(self):
        # Реализовываем скидку с помощью карты лояльности
        pass


class DiscountFactory:
    @staticmethod
    def apply_discount(order: Order):
        # Реализация возвращение нужной нам скидки
        # result = order
        #
        # if order.total > 100:
        #     result = PercentDiscount(result)
        #
        # if order.is_loyalty:
        #     result = LoyalCardDiscount(result)
        #
        # if order.has_cupon:
        #     result = FixDiscount(result)
        #
        # return result

        pass
