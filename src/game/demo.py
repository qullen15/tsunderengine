"""Демо-сцены: меню и игровой экран."""

import pygame

from engine import Scene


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
        self.x = 0.0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_BACKSPACE:
            self.manager.switch("menu")

    def update(self, dt):
        self.x += 200 * dt
        if self.x > 800:
            self.x = -50

    def draw(self, screen):
        pygame.draw.rect(screen, (200, 80, 120), (int(self.x), 300, 50, 50))
        text = self.font.render("Backspace: меню", True, (230, 230, 230))
        screen.blit(text, (60, 40))