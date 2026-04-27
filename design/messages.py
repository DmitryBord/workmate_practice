import enum
from typing import Type
from dataclasses import dataclass
from abc import ABC, abstractmethod


class MessageType(enum.Enum):
    TELEGRAM = enum.auto()
    MATTERMOST = enum.auto()
    SLACK = enum.auto()


@dataclass
class JsonMessage:
    message_type: MessageType
    payload: str


@dataclass
class ParsedMessage:
    """There is no need to describe anything here."""


class BaseParser(ABC):

    @abstractmethod
    def parse_msg(self, msg: JsonMessage) -> ParsedMessage:
        pass


class MessageParserFactory:
    registry: dict[MessageType, Type[BaseParser]] = {}

    @classmethod
    def register(cls, msg_type: MessageType):
        def wrapper(parser_class: Type[BaseParser]):
            cls.registry[msg_type] = parser_class
            return parser_class

        return wrapper

    def get_parser(self, msg_type: MessageType) -> BaseParser:
        parser = self.registry[msg_type]
        return parser()


@MessageParserFactory.register(MessageType.TELEGRAM)
class TelegramParser(BaseParser):
    def parse_msg(self, msg: JsonMessage) -> ParsedMessage:
        pass


@MessageParserFactory.register(MessageType.SLACK)
class SlackParser(BaseParser):
    def parse_msg(self, msg: JsonMessage) -> ParsedMessage:
        pass


@MessageParserFactory.register(MessageType.MATTERMOST)
class MattermostParser(BaseParser):
    def parse_msg(self, msg: JsonMessage) -> ParsedMessage:
        pass
