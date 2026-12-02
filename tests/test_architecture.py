"""Проверка архитектурной границы: движок не зависит от игры."""

from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parent.parent / "src" / "engine"


def test_engine_package_exists():
    assert ENGINE_DIR.is_dir()
    assert list(ENGINE_DIR.glob("*.py")), "в движке нет модулей"


def test_engine_does_not_import_game():
    offenders = []
    for path in ENGINE_DIR.glob("*.py"):
        for line in path.read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if stripped.startswith(("import game", "from game")):
                offenders.append(f"{path.name}: {stripped}")
    assert not offenders, "движок импортирует игру:\n" + "\n".join(offenders)


def test_public_api_is_complete():
    import engine

    for name in engine.__all__:
        assert hasattr(engine, name), f"в витрине заявлено {name}, но его нет"