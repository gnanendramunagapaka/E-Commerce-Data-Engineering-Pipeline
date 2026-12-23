
import os

import boto3
from dotenv import load_dotenv
from botocore.exceptions import (
    ClientError,
    NoCredentialsError,
    PartialCredentialsError,
)

# Load environment variables from project root
load_dotenv()

AWS_REGION = os.getenv("AWS_DEFAULT_REGION", "ap-south-1")
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME")


def create_s3_client():
    """Create an authenticated AWS S3 client."""

    try:
        s3_client = boto3.client(
            "s3",
            region_name=AWS_REGION
        )

        return s3_client

    except (NoCredentialsError, PartialCredentialsError) as error:
        raise RuntimeError(
            "AWS credentials are missing or incomplete. Check your .env file."
        ) from error


def test_s3_connection():
    """Verify AWS credentials and access to the project bucket."""

    if not S3_BUCKET_NAME:
        raise RuntimeError("S3_BUCKET_NAME is missing from the .env file.")

    s3_client = create_s3_client()

    try:
        response = s3_client.head_bucket(
            Bucket=S3_BUCKET_NAME
        )

        print("AWS S3 connection successful!")
        print(f"Bucket: {S3_BUCKET_NAME}")
        print(f"Region: {AWS_REGION}")

        return True

    except ClientError as error:
        error_code = error.response.get(
            "Error", {}
        ).get("Code", "Unknown")

        raise RuntimeError(
            f"Unable to access S3 bucket. AWS error: {error_code}"
        ) from error


if __name__ == "__main__":
    test_s3_connection()
