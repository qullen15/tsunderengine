"""Измерение частоты кадров при заданном числе объектов."""

import argparse
import platform
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import pygame

from engine import (
    Assets, BoundsBounceSystem, Collider, CollisionSystem, EventBus,
    MovementSystem, Position, RenderSystem, Sprite, Velocity, World,
)


def build_world(count, width, height, assets, events):
    world = World()
    world.add_system(MovementSystem())
    world.add_system(CollisionSystem(events))
    world.add_system(BoundsBounceSystem(width, height))
    world.add_system(RenderSystem(assets))
    for i in range(count):
        entity = world.create_entity()
        world.add(entity, Position(20 + (i % 10) * 70, 20 + (i // 10) * 70))
        world.add(entity, Velocity(120 + i * 3, 90 + i * 2))
        world.add(entity, Sprite("ball.png"))
        world.add(entity, Collider(44, 44))
    return world


def main():
    parser = argparse.ArgumentParser(description="Измерение частоты кадров")
    parser.add_argument("--objects", type=int, default=40)
    parser.add_argument("--seconds", type=int, default=30)
    parser.add_argument("--fps", type=int, default=60)
    args = parser.parse_args()

    pygame.init()
    width, height = 800, 600
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption(f"benchmark: {args.objects} objects")
    clock = pygame.time.Clock()
    world = build_world(args.objects, width, height, Assets(), EventBus())

    samples = []
    elapsed = 0.0
    next_sample = 1.0
    running = True
    while running:
        dt = clock.tick(args.fps) / 1000.0
        elapsed += dt
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (
                event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            ):
                running = False
        world.update(dt)
        screen.fill((30, 30, 40))
        world.draw(screen)
        pygame.display.flip()
        if elapsed >= next_sample:
            samples.append(clock.get_fps())
            next_sample += 1.0
        if elapsed >= args.seconds:
            running = False
    pygame.quit()

    print("Платформа:", platform.platform())
    print("Python:", platform.python_version())
    print("pygame-ce:", pygame.version.ver)
    print("Объектов:", args.objects)
    print("Длительность, с:", round(elapsed, 1))
    print("Замеров:", len(samples))
    if samples:
        print("FPS минимальный:", round(min(samples), 1))
        print("FPS средний:", round(sum(samples) / len(samples), 1))
        print("FPS максимальный:", round(max(samples), 1))


if __name__ == "__main__":
    main()