import time
import boto3
import json

from botocore.exceptions import BotoCoreError, ClientError
from moderation import moderate_image
from s3_storage import upload_to_s3
from datetime import datetime
from pathlib import Path
from uuid import uuid4

from flask import Flask, flash, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename


# Project configuration
BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "instance" / "uploads"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "gif"}
MAX_FILE_SIZE = 10 * 1024 * 1024

AWS_REGION = "ap-southeast-2"
DYNAMODB_TABLE = "ImageModerationResults"


# Flask application
app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-local-development-key"
app.config["MAX_CONTENT_LENGTH"] = MAX_FILE_SIZE


# DynamoDB connection
dynamodb = boto3.resource(
    "dynamodb",
    region_name=AWS_REGION
)

table = dynamodb.Table(DYNAMODB_TABLE)


# Retrieve AWS Rekognition results
def get_aws_moderation_result(image_key):

    for attempt in range(15):

        response = table.get_item(
            Key={"image_id": image_key},
            ConsistentRead=True
        )

        item = response.get("Item")

        if item:

            labels = item.get("moderation_labels", "[]")

            if isinstance(labels, str):
                labels = json.loads(labels)

            return {
                "status": item.get("status", "Unknown"),
                "labels": labels
            }

        time.sleep(1)

    return None


# Check allowed file extensions
def allowed_file(filename):

    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# Home page
@app.route("/")
def index():

    return render_template("index.html")


# Upload and moderate image
@app.route("/upload", methods=["POST"])
def upload():

    if "image" not in request.files:
        flash("Please choose an image first.", "error")
        return redirect(url_for("index"))

    image = request.files["image"]

    if not image or image.filename == "":
        flash("Please choose an image first.", "error")
        return redirect(url_for("index"))

    if not allowed_file(image.filename):

        flash(
            "Unsupported file type. Use PNG, JPG, JPEG, WEBP or GIF.",
            "error"
        )

        return redirect(url_for("index"))

    original_name = secure_filename(image.filename)
    extension = original_name.rsplit(".", 1)[1].lower()

    stored_name = f"{uuid4().hex}.{extension}"
    save_path = UPLOAD_DIR / stored_name

    image_key = f"uploads/{stored_name}"

    try:

        # 1. Save image locally
        image.save(save_path)
        print("Image saved locally:", save_path)

        # 2. Upload image to S3
        upload_to_s3(save_path, stored_name)
        print("S3 upload completed successfully.")

        # 3. Perform local AI moderation
        analysis = moderate_image(save_path)
        print("Local AI moderation completed.")

        # 4. Retrieve AWS Rekognition results from DynamoDB
        print("Waiting for AWS Lambda moderation results...")

        aws_result = get_aws_moderation_result(image_key)

        if aws_result:
            print("AWS Rekognition results retrieved.")
        else:
            print("AWS moderation result not available yet.")

    except Exception as error:

        print("PROCESSING ERROR:", repr(error))

        flash(
            f"Image processing failed: {error}",
            "error"
        )

        return redirect(url_for("index"))

    uploaded_at = datetime.now().strftime("%d %b %Y, %I:%M %p")

    result = {
        "id": uuid4().hex[:10],
        "filename": original_name,
        "stored_name": stored_name,
        "uploaded_at": uploaded_at,
        "status": analysis["status"],
        "summary": "Local AI image moderation completed. AWS Rekognition analysis was also requested.",
        "labels": [
            {
                "name": f"NSFW: {analysis['nsfw_label']}",
                "confidence": f"{analysis['nsfw_confidence']}%"
            },
            {
                "name": f"Violence: {analysis['violence_label']}",
                "confidence": f"{analysis['violence_confidence']}%"
            }
        ]
    }

    return render_template(
        "result.html",
        result=result,
        aws_result=aws_result
    )


# Read all DynamoDB records
def get_moderation_records():

    records = []
    scan_kwargs = {}

    while True:

        response = table.scan(**scan_kwargs)

        for item in response.get("Items", []):

            labels = item.get("moderation_labels", "[]")

            if isinstance(labels, str):
                labels = json.loads(labels)

            records.append({
                "id": item.get("image_id", ""),
                "filename": Path(
                    item.get("image_key", "")
                ).name,
                "stored_name": item.get("image_key", ""),
                "uploaded_at": item.get("moderated_at", ""),
                "status": item.get("status", "Unknown"),
                "summary": "Amazon Rekognition moderation completed.",
                "labels": [
                    {
                        "name": label.get("Name", "Unknown"),
                        "confidence": f"{label.get('Confidence', 0):.2f}%"
                    }
                    for label in labels
                ]
            })

        last_key = response.get("LastEvaluatedKey")

        if not last_key:
            break

        scan_kwargs["ExclusiveStartKey"] = last_key

    records.sort(
        key=lambda record: record["uploaded_at"],
        reverse=True
    )

    return records


# Display upload history from DynamoDB
@app.route("/history")
def history():

    try:

        records = get_moderation_records()

    except (BotoCoreError, ClientError, ValueError) as error:

        print("DYNAMODB ERROR:", repr(error))

        flash("Unable to retrieve moderation history.", "error")
        records = []

    return render_template(
        "history.html",
        records=records
    )


# Admin Dashboard using DynamoDB
@app.route("/admin")
def admin():

    try:

        records = get_moderation_records()

        total = len(records)

        safe = sum(
            1 for record in records
            if record["status"] == "Safe"
        )

        unsafe = sum(
            1 for record in records
            if record["status"] == "Unsafe"
        )

    except (BotoCoreError, ClientError, ValueError) as error:

        print("DYNAMODB ERROR:", repr(error))

        total = 0
        safe = 0
        unsafe = 0

        flash("Unable to load admin statistics.", "error")

    return render_template(
        "admin.html",
        total=total,
        safe=safe,
        unsafe=unsafe
    )


# Handle oversized uploads
@app.errorhandler(413)
def file_too_large(_error):

    flash(
        "The file is too large. Maximum upload size is 10 MB.",
        "error"
    )

    return redirect(url_for("index"))


# Run Flask application
if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )