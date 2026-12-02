"""Арканоид: демо-игра, использующая только публичный API движка."""

import pygame

from engine import (
    BoundsBounceSystem,
    Collider,
    CollisionSystem,
    MovementSystem,
    PlayerControlled,
    Position,
    RenderSystem,
    Scene,
    Sprite,
    System,
    Velocity,
    World,
)


class PaddleSystem(System):
    """Игровая система: горизонтальное движение ракетки."""

    def __init__(self, controls, speed=420):
        super().__init__()
        self.controls = controls
        self.speed = speed

    def update(self, dt):
        dx = 0.0
        if self.controls.is_down("left"):
            dx -= 1
        if self.controls.is_down("right"):
            dx += 1
        for _eid, (vel, _ctrl) in self.world.query(Velocity, PlayerControlled):
            vel.dx = dx * self.speed
            vel.dy = 0


class ArkanoidScene(Scene):
    def on_enter(self):
        self.font = self.engine.assets.font(22)
        self.big = self.engine.assets.font(38)
        self.score = 0
        self.lives = 3
        self.state = "play"

        controls = self.engine.input
        controls.bind("left", [pygame.K_LEFT, pygame.K_a])
        controls.bind("right", [pygame.K_RIGHT, pygame.K_d])

        self.engine.events.clear()
        self.engine.events.subscribe("collision", self.on_collision)

        self.world = World()
        self.world.add_system(PaddleSystem(controls))
        self.world.add_system(MovementSystem())
        self.world.add_system(CollisionSystem(self.engine.events))
        self.world.add_system(
            BoundsBounceSystem(self.engine.width, self.engine.height, open_bottom=True)
        )
        self.world.add_system(RenderSystem(self.engine.assets))

        self.paddle = self.world.create_entity()
        self.world.add(self.paddle, Position(340, 550))
        self.world.add(self.paddle, Velocity(0, 0))
        self.world.add(self.paddle, Sprite("paddle.png", layer=1))
        self.world.add(self.paddle, Collider(120, 20))
        self.world.add(self.paddle, PlayerControlled())

        self.bricks = set()
        for row in range(4):
            for col in range(9):
                brick = self.world.create_entity()
                self.world.add(brick, Position(60 + col * 76, 70 + row * 34))
                self.world.add(brick, Sprite("brick.png"))
                self.world.add(brick, Collider(64, 24))
                self.bricks.add(brick)

        self.ball = None
        self.spawn_ball()

    def spawn_ball(self):
        self.ball = self.world.create_entity()
        self.world.add(self.ball, Position(376, 500))
        self.world.add(self.ball, Velocity(240, -260))
        self.world.add(self.ball, Sprite("ball.png", layer=2))
        self.world.add(self.ball, Collider(44, 44))

    def on_collision(self, a, b, ox, oy):
        if self.ball not in (a, b):
            return
        other = b if a == self.ball else a

        pos = self.world.get(self.ball, Position)
        vel = self.world.get(self.ball, Velocity)
        other_pos = self.world.get(other, Position)
        if pos is None or vel is None or other_pos is None:
            return

        if oy < ox:
            if pos.y < other_pos.y:
                pos.y -= oy
                vel.dy = -abs(vel.dy)
            else:
                pos.y += oy
                vel.dy = abs(vel.dy)
        else:
            if pos.x < other_pos.x:
                pos.x -= ox
                vel.dx = -abs(vel.dx)
            else:
                pos.x += ox
                vel.dx = abs(vel.dx)

        if other in self.bricks:
            self.bricks.discard(other)
            self.world.destroy_entity(other)
            self.score += 10

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                self.manager.switch("menu")
            elif event.key == pygame.K_RETURN and self.state != "play":
                self.manager.switch("arkanoid")

    def update(self, dt):
        if self.state != "play":
            return
        self.world.update(dt)

        pos = self.world.get(self.ball, Position)
        if pos is not None and pos.y > self.engine.height:
            self.world.destroy_entity(self.ball)
            self.lives -= 1
            if self.lives > 0:
                self.spawn_ball()
            else:
                self.state = "lose"

        if not self.bricks:
            self.state = "win"

    def draw(self, screen):
        self.world.draw(screen)
        hud = self.font.render(
            f"Очки: {self.score}   Жизни: {self.lives}   Backspace: меню",
            True, (230, 230, 230),
        )
        screen.blit(hud, (20, 20))
        if self.state == "win":
            self.center_text(screen, "ПОБЕДА! Enter — заново")
        elif self.state == "lose":
            self.center_text(screen, "ИГРА ОКОНЧЕНА. Enter — заново")

    def center_text(self, screen, text):
        surface = self.big.render(text, True, (250, 230, 120))
        rect = surface.get_rect(center=(self.engine.width // 2, self.engine.height // 2))
        screen.blit(surface, rect)