import os

import boto3

BUCKET = os.environ.get("EXPORT_BUCKET", "exports-files")


def upload(export_id, html):
    s3 = boto3.client("s3")
    key = f"exports/{export_id}.html"
    s3.put_object(Bucket=BUCKET, Key=key, Body=html.encode("utf-8"), ContentType="text/html")
    return key


def download_url(key, expires=3600):
    s3 = boto3.client("s3")
    return s3.generate_presigned_url("get_object", Params={"Bucket": BUCKET, "Key": key}, ExpiresIn=expires)
