"""Демо-игра: пример использования движка tsunderengine."""

import pygame

from engine import (
    Box,
    MovementSystem,
    Position,
    RenderSystem,
    Scene,
    System,
    Velocity,
    World,
)


class WrapSystem(System):
    """Игровая система: объект ушёл за правый край — возвращаем слева."""

    def update(self, dt):
        for _eid, (pos,) in self.world.query(Position):
            if pos.x > 800:
                pos.x = -50


class MenuScene(Scene):
    def on_enter(self):
        self.font = pygame.font.SysFont("arial", 32)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            self.manager.switch("game")

    def draw(self, screen):
        text = self.font.render("tsunderengine — Enter: старт", True, (230, 230, 230))
        screen.blit(text, (60, 260))


class GameScene(Scene):
    def on_enter(self):
        self.font = pygame.font.SysFont("arial", 24)

        self.world = World()
        self.world.add_system(MovementSystem())
        self.world.add_system(WrapSystem())
        self.world.add_system(RenderSystem())

        square = self.world.create_entity()
        self.world.add(square, Position(0, 300))
        self.world.add(square, Velocity(200, 0))
        self.world.add(square, Box(50, 50, (200, 80, 120)))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_BACKSPACE:
            self.manager.switch("menu")

    def update(self, dt):
        self.world.update(dt)

    def draw(self, screen):
        self.world.draw(screen)
        text = self.font.render("Backspace: меню", True, (230, 230, 230))
        screen.blit(text, (60, 40))