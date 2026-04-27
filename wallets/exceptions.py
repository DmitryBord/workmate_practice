class NegativeValueException(Exception):
    def __init__(self, msg: str = "The balance cannot be negative!"):
        self.msg: str = msg
        super().__init__(self.msg)


class NotComparisonException(Exception):
    def __init__(
        self, msg: str = "Transactions between different currencies are not possible"
    ):
        self.msg: str = msg
        super().__init__(msg)
