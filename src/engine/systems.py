"""Встроенные системы движка."""

import pygame

from .components import Box, Position, Sprite, Velocity
from .ecs import System


class MovementSystem(System):
    def update(self, dt):
        for _eid, (pos, vel) in self.world.query(Position, Velocity):
            pos.x += vel.dx * dt
            pos.y += vel.dy * dt


class RenderSystem(System):
    def __init__(self, assets=None):
        super().__init__()
        self.assets = assets

    def draw(self, screen):
        for _eid, (pos, box) in self.world.query(Position, Box):
            rect = pygame.Rect(int(pos.x), int(pos.y), box.width, box.height)
            pygame.draw.rect(screen, box.color, rect)

        items = [(pos, spr) for _eid, (pos, spr) in self.world.query(Position, Sprite)]
        items.sort(key=lambda pair: pair[1].layer)
        for pos, spr in items:
            screen.blit(self.assets.image(spr.name), (int(pos.x), int(pos.y)))