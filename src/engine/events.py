"""Шина событий: подсистемы сообщают о происшествиях, не зная друг о друге."""


class EventBus:
    def __init__(self):
        self._handlers = {}

    def subscribe(self, name, handler):
        self._handlers.setdefault(name, []).append(handler)

    def emit(self, name, **data):
        for handler in self._handlers.get(name, []):
            handler(**data)

    def clear(self):
        self._handlers.clear()