"""Ядро движка: окно, игровой цикл, время."""

import pygame


class Engine:
    def __init__(self, width=800, height=600, title="tsunderengine", fps=60):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption(title)
        self.clock = pygame.time.Clock()
        self.fps = fps
        self.running = False
        self.dt = 0.0

    def run(self):
        self.running = True
        while self.running:
            self.dt = self.clock.tick(self.fps) / 1000.0
            self._process_events()
            self.update(self.dt)
            self.draw(self.screen)
            pygame.display.flip()
        pygame.quit()

    def _process_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.running = False

    def update(self, dt):
        pass

    def draw(self, screen):
        screen.fill((30, 30, 40))