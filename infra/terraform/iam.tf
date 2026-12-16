# Role the exports-worker service account runs as (IRSA).
resource "aws_iam_role_policy" "worker_queues" {
  name = "exports-worker-queues"
  role = "exports-worker"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = ["sqs:ReceiveMessage", "sqs:DeleteMessage", "sqs:ChangeMessageVisibility"]
        Resource = [
          aws_sqs_queue.standard.arn,
          aws_sqs_queue.bulk.arn,
        ]
      },
      {
        # Priority exports are handled by the billing team's own consumer.
        Effect   = "Deny"
        Action   = ["sqs:ReceiveMessage", "sqs:DeleteMessage"]
        Resource = [aws_sqs_queue.priority.arn]
      },
    ]
  })
}
