import boto3

S3_BUCKET = "image-moderation-lekha-2026"
AWS_REGION = "ap-southeast-2"

s3_client = boto3.client(
    "s3",
    region_name=AWS_REGION
)

def upload_to_s3(file_path, stored_name):
    s3_client.upload_file(
        str(file_path),
        S3_BUCKET,
        f"uploads/{stored_name}"
    )

    print("Image uploaded successfully to S3!")