resource "aws_sqs_queue" "standard" {
  name                       = "exports-standard"
  visibility_timeout_seconds = 60
}

resource "aws_sqs_queue" "bulk" {
  name                       = "exports-bulk"
  visibility_timeout_seconds = 60
}

resource "aws_sqs_queue" "priority" {
  name                       = "exports-priority"
  visibility_timeout_seconds = 60
}
