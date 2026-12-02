"""Юнит-тесты ECS: сущности, компоненты, запросы, удаление, порядок систем."""

from engine import MovementSystem, Position, System, Velocity, World


def test_entity_ids_are_unique():
    world = World()
    assert world.create_entity() != world.create_entity()


def test_add_and_get_component():
    world = World()
    entity = world.create_entity()
    world.add(entity, Position(10, 20))
    pos = world.get(entity, Position)
    assert (pos.x, pos.y) == (10, 20)


def test_query_filters_by_components():
    world = World()
    moving = world.create_entity()
    world.add(moving, Position(0, 0))
    world.add(moving, Velocity(1, 1))

    static = world.create_entity()
    world.add(static, Position(5, 5))

    found = [eid for eid, _ in world.query(Position, Velocity)]
    assert found == [moving]


def test_destroy_removes_entity_after_update():
    world = World()
    entity = world.create_entity()
    world.add(entity, Position(0, 0))
    world.destroy_entity(entity)
    world.update(0.016)
    assert list(world.query(Position)) == []


def test_destroy_during_update_does_not_break_iteration():
    class Killer(System):
        def update(self, dt):
            for eid, _ in self.world.query(Position):
                self.world.destroy_entity(eid)

    world = World()
    for _ in range(3):
        entity = world.create_entity()
        world.add(entity, Position(0, 0))

    world.add_system(Killer())
    world.update(0.016)
    assert list(world.query(Position)) == []


def test_systems_run_in_registration_order():
    calls = []

    class First(System):
        def update(self, dt):
            calls.append("first")

    class Second(System):
        def update(self, dt):
            calls.append("second")

    world = World()
    world.add_system(First())
    world.add_system(Second())
    world.update(0.016)
    assert calls == ["first", "second"]


def test_movement_uses_delta_time():
    world = World()
    entity = world.create_entity()
    world.add(entity, Position(0, 0))
    world.add(entity, Velocity(100, 0))
    world.add_system(MovementSystem())
    world.update(0.5)
    assert world.get(entity, Position).x == 50