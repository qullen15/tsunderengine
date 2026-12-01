"""Встроенные системы движка."""

import pygame

from .components import Box, Position, Velocity
from .ecs import System


class MovementSystem(System):
    def update(self, dt):
        for _eid, (pos, vel) in self.world.query(Position, Velocity):
            pos.x += vel.dx * dt
            pos.y += vel.dy * dt


class RenderSystem(System):
    def draw(self, screen):
        for _eid, (pos, box) in self.world.query(Position, Box):
            rect = pygame.Rect(int(pos.x), int(pos.y), box.width, box.height)
            pygame.draw.rect(screen, box.color, rect)