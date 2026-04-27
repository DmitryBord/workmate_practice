from typing import Any, TypeAlias

JSON: TypeAlias = dict[str, Any]


class Model:
    def __init__(self, payload: JSON):
        self.payload = payload


class Field:
    def __init__(self, path: str):
        self.keys: list[str] = path.split(".")

    def __get__(self, instance, owner):
        if instance is None:
            return self

        data = instance.payload

        for key in self.keys:
            if isinstance(data, dict) and key in data:
                data = data[key]
            else:
                return None

        return data

    def __set__(self, instance, value):
        data = instance.payload

        for key in self.keys[:-1]:
            data = data.setdefault(key, {})

        last_key = self.keys[-1]

        data[last_key] = value
