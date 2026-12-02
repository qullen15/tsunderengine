"""Генерация простых спрайтов для демо. Все изображения создаются с нуля."""

from pathlib import Path

import pygame

OUT = Path(__file__).resolve().parent.parent / "assets" / "sprites"


def make_ball():
    surface = pygame.Surface((48, 48), pygame.SRCALPHA)
    pygame.draw.circle(surface, (120, 200, 255), (24, 24), 22)
    pygame.draw.circle(surface, (240, 250, 255), (17, 17), 6)
    return surface, "ball.png"


def make_paddle():
    surface = pygame.Surface((120, 20), pygame.SRCALPHA)
    surface.fill((230, 230, 235))
    return surface, "paddle.png"


def make_brick():
    surface = pygame.Surface((64, 24), pygame.SRCALPHA)
    surface.fill((200, 90, 130))
    pygame.draw.rect(surface, (250, 200, 220), (0, 0, 64, 24), 2)
    return surface, "brick.png"


def main():
    pygame.init()
    OUT.mkdir(parents=True, exist_ok=True)
    for factory in (make_ball, make_paddle, make_brick):
        surface, name = factory()
        pygame.image.save(surface, str(OUT / name))
        print("создан", name)


if __name__ == "__main__":
    main()