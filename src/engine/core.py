"""Ядро движка: окно, игровой цикл, время, ввод."""

import pygame

from .input import Input
from .scene import SceneManager
from .assets import Assets
from .events import EventBus


class Engine:
    def __init__(self, width=800, height=600, title="tsunderengine", fps=60):
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption(title)
        self.assets = Assets()
        self.clock = pygame.time.Clock()
        self.fps = fps
        self.running = False
        self.dt = 0.0
        self.input = Input()
        self.events = EventBus()
        self.scenes = SceneManager(self)

    def run(self, start_scene):
        self.scenes.switch(start_scene)
        self.running = True
        while self.running:
            self.dt = self.clock.tick(self.fps) / 1000.0
            self._process_events()
            self.scenes.update(self.dt)
            self.screen.fill((30, 30, 40))
            self.scenes.draw(self.screen)
            pygame.display.flip()
            self.input.end_frame()
        pygame.quit()

    def _process_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.running = False
            self.input.handle_event(event)
            self.scenes.handle_event(event)