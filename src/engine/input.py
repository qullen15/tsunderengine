"""Подсистема ввода: состояние клавиш и привязки действий."""

import pygame


class Input:
    def __init__(self):
        self._actions = {}
        self._down = set()
        self._pressed = set()

    def bind(self, action, keys):
        self._actions[action] = set(keys)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            self._down.add(event.key)
            self._pressed.add(event.key)
        elif event.type == pygame.KEYUP:
            self._down.discard(event.key)

    def is_down(self, action):
        return bool(self._actions.get(action, set()) & self._down)

    def was_pressed(self, action):
        return bool(self._actions.get(action, set()) & self._pressed)

    def end_frame(self):
        self._pressed.clear()