from contextlib import contextmanager

from . import config


class Pool:
    """Tiny stand-in for a real pool: it only tracks how many connections are open."""

    def __init__(self, size):
        self.size = size
        self.open = 0

    @contextmanager
    def connection(self):
        if self.open >= self.size:
            raise RuntimeError("pool exhausted")
        self.open += 1
        try:
            yield self
        finally:
            self.open -= 1


pool = Pool(config.DB_POOL_SIZE)
