"""Юнит-тесты коллизий и границ окна."""

from engine import (
    BoundsBounceSystem,
    Collider,
    CollisionSystem,
    EventBus,
    Position,
    Velocity,
    World,
    overlap_depth,
    overlaps,
)


def test_overlaps_when_intersecting():
    assert overlaps(0, 0, 10, 10, 5, 5, 10, 10)


def test_no_overlap_when_apart():
    assert not overlaps(0, 0, 10, 10, 20, 20, 10, 10)


def test_touching_edges_is_not_overlap():
    assert not overlaps(0, 0, 10, 10, 10, 0, 10, 10)


def test_overlap_depth_values():
    assert overlap_depth(0, 0, 10, 10, 5, 5, 10, 10) == (5, 5)


def test_collision_system_emits_event():
    bus = EventBus()
    received = []
    bus.subscribe("collision", lambda **data: received.append(data))

    world = World()
    a = world.create_entity()
    world.add(a, Position(0, 0))
    world.add(a, Collider(10, 10))
    b = world.create_entity()
    world.add(b, Position(5, 5))
    world.add(b, Collider(10, 10))

    world.add_system(CollisionSystem(bus))
    world.update(0.016)

    assert len(received) == 1
    assert {received[0]["a"], received[0]["b"]} == {a, b}
    assert received[0]["ox"] == 5


def test_bounds_bounce_reverses_velocity():
    world = World()
    entity = world.create_entity()
    world.add(entity, Position(790, 100))
    world.add(entity, Velocity(200, 0))
    world.add(entity, Collider(20, 20))
    world.add_system(BoundsBounceSystem(800, 600))
    world.update(0.016)

    assert world.get(entity, Position).x == 780
    assert world.get(entity, Velocity).dx == -200


def test_open_bottom_lets_object_fall():
    world = World()
    entity = world.create_entity()
    world.add(entity, Position(100, 590))
    world.add(entity, Velocity(0, 200))
    world.add(entity, Collider(20, 20))
    world.add_system(BoundsBounceSystem(800, 600, open_bottom=True))
    world.update(0.016)

    assert world.get(entity, Position).y == 590
    assert world.get(entity, Velocity).dy == 200