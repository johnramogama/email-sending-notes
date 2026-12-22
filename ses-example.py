import boto3
ses = boto3.client("ses")
ses.send_email(
    Source="me@example.com",
    Destination={"ToAddresses": ["you@example.com"]},
    Message={"Subject": {"Data": "Hi"}, "Body": {"Text": {"Data": "Hello"}}}
)
