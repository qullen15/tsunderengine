from engine import Engine
from game.arkanoid import ArkanoidScene
from game.demo import GameScene, MenuScene


def main():
    engine = Engine(title="tsunderengine")
    engine.scenes.register("menu", MenuScene())
    engine.scenes.register("demo", GameScene())
    engine.scenes.register("arkanoid", ArkanoidScene())
    engine.run("menu")


if __name__ == "__main__":
    main()