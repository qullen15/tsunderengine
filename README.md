# tsunderengine

Учебный 2D-движок для игр на Python. Реализован как рантайм-библиотека
без визуального редактора: игровой цикл, сцены, ECS, ввод, ресурсы,
отрисовка со слоями, AABB-коллизии и шина событий.

В комплекте две демо-игры, использующие только публичный API движка.

## Возможности

- игровой цикл с delta time — скорость не зависит от FPS;
- сцены и переключение между ними (меню, игра, экраны результата);
- ECS: сущности-номера, компоненты-данные, системы-логика;
- привязки действий к клавишам, состояние и события ввода;
- загрузка изображений, звуков и шрифтов с кэшированием;
- отрисовка спрайтов с сортировкой по слоям;
- обнаружение столкновений AABB и передача глубины перекрытия;
- отражение от границ окна, опционально открытая нижняя граница;
- шина событий — подсистемы не зависят друг от друга.

## Требования

- Python 3.10 или новее (разработка велась на 3.14);
- pygame-ce 2.5.8 или новее;
- pytest 8.0 или новее — только для запуска тестов.
- Проверено фактическим запуском в Windows 11 и Debian GNU/Linux 13; macOS не проверялась.

## Установка

```powershell
git clone https://github.com/qullen15/tsunderengine.git
cd tsunderengine
py -m pip install -r requirements.txt
```

## Запуск

```powershell
py src\main.py
```

Linux и macOS:

```bash
python3 src/main.py
```

## Управление

| Клавиши | Действие |
| --- | --- |
| `<Enter>` | в меню — запустить арканоид; на экране результата — заново |
| `<D>` | в меню — демо подсистем |
| `<Left>` `<Right>` `<A>` `<D>` | движение ракетки и объекта в демо |
| `<Up>` `<Down>` `<W>` `<S>` | вертикальное движение в демо |
| `<Backspace>` | вернуться в меню |
| `<Esc>` | выход |

## Измерение производительности

Скрипт создаёт заданное число объектов и измеряет фактическую частоту кадров.

```powershell
py tools\benchmark.py --objects 40 --seconds 30
```

Linux и macOS:

```bash
python3 tools/benchmark.py --objects 40 --seconds 30
```

Параметры: `--objects` — число объектов (по умолчанию 40), `--seconds` — длительность в секундах (по умолчанию 30), `--fps` — ограничение частоты кадров (по умолчанию 60). По завершении выводятся минимальная, средняя и максимальная частота кадров, а также сведения о платформе и версиях Python и pygame-ce.

## Тесты

```powershell
py -m pytest tests/ -v
```

21 тест: ECS, коллизии, границы окна, шина событий и проверка того,
что движок не импортирует код игры.

## Структура

```
src/
  engine/     движок: __init__ (публичный интерфейс), core, scene, ecs,
              components, systems, input, assets, events, physics
  game/       демо-игры: demo.py, arkanoid.py
  main.py     точка входа
assets/       спрайты
tests/        тесты pytest
tools/        генерация спрайтов и измерение частоты кадров
```

## Использование движка

```python
from engine import Engine, Position, RenderSystem, Scene, Sprite, World


class MyScene(Scene):
    def on_enter(self):
        self.world = World()
        self.world.add_system(RenderSystem(self.engine.assets))
        entity = self.world.create_entity()
        self.world.add(entity, Position(100, 100))
        self.world.add(entity, Sprite("ball.png"))

    def update(self, dt):
        self.world.update(dt)

    def draw(self, screen):
        self.world.draw(screen)


engine = Engine(title="my game")
engine.scenes.register("main", MyScene())
engine.run("main")
```

## Лицензии

Код проекта — MIT, см. `LICENSE`.
Зависимости: pygame-ce — LGPL 2.1, SDL2 — zlib, pytest — MIT.
Все спрайты сгенерированы скриптом `tools/make_assets.py`,
сторонние графические материалы не используются.