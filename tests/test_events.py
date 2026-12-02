"""Юнит-тесты шины событий."""

from engine import EventBus


def test_handler_receives_data():
    bus = EventBus()
    received = []
    bus.subscribe("hit", lambda **data: received.append(data))
    bus.emit("hit", power=7)
    assert received == [{"power": 7}]


def test_all_subscribers_called():
    bus = EventBus()
    calls = []
    bus.subscribe("hit", lambda: calls.append(1))
    bus.subscribe("hit", lambda: calls.append(2))
    bus.emit("hit")
    assert calls == [1, 2]


def test_emit_without_subscribers_is_safe():
    EventBus().emit("nobody")


def test_clear_removes_subscribers():
    bus = EventBus()
    calls = []
    bus.subscribe("hit", lambda: calls.append(1))
    bus.clear()
    bus.emit("hit")
    assert calls == []