"""Встроенные компоненты движка. Только данные, никакой логики."""

from dataclasses import dataclass


@dataclass
class Position:
    x: float = 0.0
    y: float = 0.0


@dataclass
class Velocity:
    dx: float = 0.0
    dy: float = 0.0


@dataclass
class Box:
    width: int = 32
    height: int = 32
    color: tuple = (200, 80, 120)


@dataclass
class Sprite:
    name: str = ""
    layer: int = 0


@dataclass
class Collider:
    width: int = 32
    height: int = 32


class PlayerControlled:
    """Метка: сущностью управляет игрок. Данных нет, важен факт наличия."""