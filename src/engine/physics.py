"""Физика: проверка пересечений прямоугольников (AABB)."""

from .components import Collider, Position, Velocity
from .ecs import System


def overlaps(ax, ay, aw, ah, bx, by, bw, bh):
    return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by

def overlap_depth(ax, ay, aw, ah, bx, by, bw, bh):
    """Глубина пересечения по каждой оси."""
    ox = min(ax + aw, bx + bw) - max(ax, bx)
    oy = min(ay + ah, by + bh) - max(ay, by)
    return ox, oy


class CollisionSystem(System):
    def __init__(self, events=None):
        super().__init__()
        self.events = events

    def update(self, dt):
        items = list(self.world.query(Position, Collider))
        for i, (eid_a, (pos_a, col_a)) in enumerate(items):
            for eid_b, (pos_b, col_b) in items[i + 1:]:
                ox, oy = overlap_depth(
                    pos_a.x, pos_a.y, col_a.width, col_a.height,
                    pos_b.x, pos_b.y, col_b.width, col_b.height,
                )
                if ox > 0 and oy > 0 and self.events is not None:
                    self.events.emit("collision", a=eid_a, b=eid_b, ox=ox, oy=oy)


class BoundsBounceSystem(System):
    """Не выпускает объекты за границы окна и отражает скорость."""

    def __init__(self, width, height, open_bottom=False):
        super().__init__()
        self.width = width
        self.height = height
        self.open_bottom = open_bottom

    def update(self, dt):
        for _eid, (pos, vel, col) in self.world.query(Position, Velocity, Collider):
            if pos.x < 0:
                pos.x = 0
                vel.dx = abs(vel.dx)
            elif pos.x + col.width > self.width:
                pos.x = self.width - col.width
                vel.dx = -abs(vel.dx)

            if pos.y < 0:
                pos.y = 0
                vel.dy = abs(vel.dy)
            elif not self.open_bottom and pos.y + col.height > self.height:
                pos.y = self.height - col.height
                vel.dy = -abs(vel.dy)