# exports

Generates customer exports (HTML reports for now) from the exports database.

- `service/exports/api.py`: small HTTP API, health check for the cluster
- `service/exports/worker.py`: reads export jobs from SQS and renders them
- `deploy/k8s/`: Kubernetes manifests for the `exports` namespace
- `infra/terraform/`: AWS resources (database, queues, worker role, bucket)

Run the tests with `PYTHONPATH=service pytest tests`.
