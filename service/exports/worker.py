import time

from . import config
from .db import pool
from .render import render_report


def handle(job, queue_client):
    started = time.monotonic()
    with pool.connection():
        rows = job["rows"]
        html = render_report(rows)
    if time.monotonic() - started > config.JOB_TIMEOUT_SECONDS:
        raise TimeoutError(f"job {job['id']} ran too long")
    queue_client.delete(job["receipt"])
    return html


def run(queue_client):
    while True:
        for queue in config.QUEUES:
            for job in queue_client.receive(queue, max_messages=5):
                handle(job, queue_client)
