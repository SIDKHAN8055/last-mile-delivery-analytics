
from pathlib import Path
import boto3
from botocore.exceptions import ClientError

# Project configuration
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"

BUCKET_NAME = "last-mile-delivery-analytics-2027"
REGION = "us-east-1"

# Connect to AWS using SSO profile
session = boto3.Session(
    profile_name="lastmile",
    region_name=REGION
)

s3 = session.client("s3")

print("\n========== S3 DATA UPLOAD ==========\n")

uploaded_count = 0

try:
    # Upload all CSV files from raw, processed and quarantine
    for local_file in DATA_DIR.rglob("*.csv"):

        # Preserve folder structure in S3
        s3_key = local_file.relative_to(DATA_DIR).as_posix()

        print(f"Uploading: {s3_key}")

        s3.upload_file(
            str(local_file),
            BUCKET_NAME,
            s3_key
        )

        uploaded_count += 1

    print("\n===================================")
    print("UPLOAD COMPLETED SUCCESSFULLY!")
    print(f"Total files uploaded: {uploaded_count}")
    print(f"S3 Bucket: {BUCKET_NAME}")

except ClientError as error:
    print("\nS3 upload failed:")
    print(error)
