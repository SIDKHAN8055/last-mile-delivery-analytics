
import boto3
from botocore.exceptions import ClientError

BUCKET_NAME = "last-mile-delivery-analytics-2027"
REGION = "us-east-1"

# Connect using our AWS SSO profile
session = boto3.Session(
    profile_name="lastmile",
    region_name=REGION
)

s3 = session.client("s3")

try:
    response = s3.head_bucket(Bucket=BUCKET_NAME)

    print("Successfully connected to Amazon S3!")
    print(f"Bucket: {BUCKET_NAME}")
    print(f"Region: {REGION}")

except ClientError as error:
    print("S3 connection failed:")
    print(error)
