"""Демо-игра: пример использования движка tsunderengine."""

import pygame

from engine import (
    Sprite,
    MovementSystem,
    Position,
    RenderSystem,
    Scene,
    System,
    Velocity,
    World,
    Collider,
    CollisionSystem,
    BoundsBounceSystem,
)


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
        self.font = self.engine.assets.font(30)
        self.small = self.engine.assets.font(22)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                self.manager.switch("arkanoid")
            elif event.key == pygame.K_d:
                self.manager.switch("demo")

    def draw(self, screen):
        title = self.font.render("tsunderengine", True, (230, 230, 230))
        screen.blit(title, (60, 220))
        screen.blit(self.small.render("Enter — арканоид", True, (180, 220, 255)), (60, 290))
        screen.blit(self.small.render("D — демо подсистем", True, (180, 220, 255)), (60, 325))


class GameScene(Scene):
    def on_enter(self):
        self.font = self.engine.assets.font(24)

        controls = self.engine.input
        controls.bind("left", [pygame.K_LEFT, pygame.K_a])
        controls.bind("right", [pygame.K_RIGHT, pygame.K_d])
        controls.bind("up", [pygame.K_UP, pygame.K_w])
        controls.bind("down", [pygame.K_DOWN, pygame.K_s])

        self.engine.events.clear()
        self.engine.events.subscribe("collision", self.on_collision)

        self.collected = 0
        self.bricks = set()

        self.world = World()
        self.world.add_system(ControlSystem(controls))
        self.world.add_system(MovementSystem())
        self.world.add_system(CollisionSystem(self.engine.events))
        self.world.add_system(BoundsBounceSystem(self.engine.width, self.engine.height))
        self.world.add_system(RenderSystem(self.engine.assets))

        ball = self.world.create_entity()
        self.world.add(ball, Position(350, 400))
        self.world.add(ball, Velocity(0, 0))
        self.world.add(ball, Sprite("ball.png"))
        self.world.add(ball, Collider(44, 44))

        for i in range(3):
            brick = self.world.create_entity()
            self.world.add(brick, Position(200 + i * 100, 150))
            self.world.add(brick, Sprite("brick.png"))
            self.world.add(brick, Collider(64, 24))
            self.bricks.add(brick)

    def on_collision(self, a, b, ox=0, oy=0):
        for eid in (a, b):
            if eid in self.bricks:
                self.bricks.discard(eid)
                self.world.destroy_entity(eid)
                self.collected += 1

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_BACKSPACE:
            self.manager.switch("menu")

    def update(self, dt):
        self.world.update(dt)

    def draw(self, screen):
        self.world.draw(screen)
        text = self.font.render(
            f"Собрано: {self.collected} / 3    Backspace: меню", True, (230, 230, 230)
        )
        screen.blit(text, (20, 20))