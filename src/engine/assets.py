"""Загрузка ресурсов с кэшированием."""

from pathlib import Path

import pygame

ROOT = Path(__file__).resolve().parent.parent.parent


class Assets:
    def __init__(self, root=None):
        self.root = Path(root) if root else ROOT / "assets"
        self._images = {}
        self._sounds = {}
        self._fonts = {}

    def image(self, name):
        if name not in self._images:
            path = self.root / "sprites" / name
            self._images[name] = pygame.image.load(str(path)).convert_alpha()
        return self._images[name]

    def sound(self, name):
        if name not in self._sounds:
            path = self.root / "sounds" / name
            self._sounds[name] = pygame.mixer.Sound(str(path))
        return self._sounds[name]

    def font(self, size, name=None):
        key = (name, size)
        if key not in self._fonts:
            self._fonts[key] = pygame.font.SysFont(name, size)
        return self._fonts[key]

    def clear(self):
        self._images.clear()
        self._sounds.clear()
        self._fonts.clear()