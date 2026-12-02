"""Сцены: экраны приложения и переключение между ними."""


class Scene:
    """Базовая сцена. Наследник переопределяет нужные методы."""

    def __init__(self):
        self.manager = None
        self.engine = None

    def on_enter(self):
        pass

    def on_exit(self):
        pass

    def handle_event(self, event):
        pass

    def update(self, dt):
        pass

    def draw(self, screen):
        pass


class SceneManager:
    def __init__(self, engine=None):
        self.engine = engine
        self.scenes = {}
        self.current = None

    def register(self, name, scene):
        scene.manager = self
        scene.engine = self.engine
        self.scenes[name] = scene

    def switch(self, name):
        if self.current is not None:
            self.current.on_exit()
        self.current = self.scenes[name]
        self.current.on_enter()

    def handle_event(self, event):
        if self.current is not None:
            self.current.handle_event(event)

    def update(self, dt):
        if self.current is not None:
            self.current.update(dt)

    def draw(self, screen):
        if self.current is not None:
            self.current.draw(screen)