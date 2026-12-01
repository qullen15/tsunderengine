"""ECS: сущности (номера), компоненты (данные), системы (логика)."""


class World:
    def __init__(self):
        self._next_id = 1
        self._entities = {}
        self._systems = []
        self._dead = set()

    def create_entity(self):
        eid = self._next_id
        self._next_id += 1
        self._entities[eid] = {}
        return eid

    def destroy_entity(self, eid):
        self._dead.add(eid)

    def add(self, eid, component):
        self._entities[eid][type(component)] = component
        return component

    def get(self, eid, ctype):
        return self._entities[eid].get(ctype)

    def remove(self, eid, ctype):
        self._entities[eid].pop(ctype, None)

    def query(self, *ctypes):
        for eid, comps in list(self._entities.items()):
            if eid in self._dead:
                continue
            if all(ct in comps for ct in ctypes):
                yield eid, tuple(comps[ct] for ct in ctypes)

    def add_system(self, system):
        system.world = self
        self._systems.append(system)

    def update(self, dt):
        for system in self._systems:
            system.update(dt)
        self._flush()

    def draw(self, screen):
        for system in self._systems:
            system.draw(screen)

    def _flush(self):
        for eid in self._dead:
            self._entities.pop(eid, None)
        self._dead.clear()


class System:
    def __init__(self):
        self.world = None

    def update(self, dt):
        pass

    def draw(self, screen):
        pass