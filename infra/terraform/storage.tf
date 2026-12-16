resource "aws_s3_bucket" "exports" {
  bucket = "exports-files"
}

resource "aws_s3_bucket_lifecycle_configuration" "exports" {
  bucket = aws_s3_bucket.exports.id

  rule {
    id     = "expire-old-exports"
    status = "Enabled"
    filter {}
    expiration {
      days = 30
    }
  }
}
