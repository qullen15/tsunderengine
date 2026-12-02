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


class ControlSystem(System):
    """Игровая система: управление объектом с клавиатуры."""

    def __init__(self, controls):
        super().__init__()
        self.controls = controls

    def update(self, dt):
        dx = dy = 0.0
        if self.controls.is_down("left"):
            dx -= 1
        if self.controls.is_down("right"):
            dx += 1
        if self.controls.is_down("up"):
            dy -= 1
        if self.controls.is_down("down"):
            dy += 1
        for _eid, (vel,) in self.world.query(Velocity):
            vel.dx = dx * 250
            vel.dy = dy * 250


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

        controls = self.engine.input
        controls.bind("left", [pygame.K_LEFT, pygame.K_a])
        controls.bind("right", [pygame.K_RIGHT, pygame.K_d])
        controls.bind("up", [pygame.K_UP, pygame.K_w])
        controls.bind("down", [pygame.K_DOWN, pygame.K_s])

        self.world = World()
        self.world.add_system(ControlSystem(controls))
        self.world.add_system(MovementSystem())
        self.world.add_system(WrapSystem())
        self.world.add_system(RenderSystem())

        square = self.world.create_entity()
        self.world.add(square, Position(350, 300))
        self.world.add(square, Velocity(0, 0))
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