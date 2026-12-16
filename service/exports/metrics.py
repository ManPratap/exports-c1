import time
from collections import Counter

counters = Counter()
timings = {}


def count(name, n=1):
    counters[name] += n


def timed(name):
    def wrap(fn):
        def inner(*args, **kwargs):
            started = time.monotonic()
            try:
                return fn(*args, **kwargs)
            finally:
                timings[name] = time.monotonic() - started
        return inner
    return wrap
