"""Физика: проверка пересечений прямоугольников (AABB)."""

from .components import Collider, Position
from .ecs import System


def overlaps(ax, ay, aw, ah, bx, by, bw, bh):
    return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by


class CollisionSystem(System):
    def __init__(self, events=None):
        super().__init__()
        self.events = events

    def update(self, dt):
        items = list(self.world.query(Position, Collider))
        for i, (eid_a, (pos_a, col_a)) in enumerate(items):
            for eid_b, (pos_b, col_b) in items[i + 1:]:
                if overlaps(
                    pos_a.x, pos_a.y, col_a.width, col_a.height,
                    pos_b.x, pos_b.y, col_b.width, col_b.height,
                ):
                    if self.events is not None:
                        self.events.emit("collision", a=eid_a, b=eid_b)