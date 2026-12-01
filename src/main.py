from engine import Engine
from game.demo import MenuScene, GameScene


def main():
    engine = Engine(title="tsunderengine")
    engine.scenes.register("menu", MenuScene())
    engine.scenes.register("game", GameScene())
    engine.run("menu")


if __name__ == "__main__":
    main()