# Cloud-Based Automated Image Moderation Pipeline Using AWS Rekognition

## Overview

A cloud-based image moderation system that detects potentially unsafe content using local AI models and Amazon Rekognition.

The application allows users to upload images, analyze their content, view moderation results, and track image moderation history through a Flask web interface.

## Features

- Image upload with file validation.
- Local AI-based NSFW detection.
- Local AI-based violence detection.
- Cloud image storage using Amazon S3.
- Automated processing using AWS Lambda.
- Unsafe content detection using Amazon Rekognition.
- Moderation result storage using Amazon DynamoDB.
- Email alerts for unsafe images using Amazon SNS.
- Upload history.
- Admin dashboard with moderation statistics.

## Technologies Used

### Frontend
- HTML
- CSS
- JavaScript
- Jinja2

### Backend
- Python
- Flask
- Boto3

### Artificial Intelligence
- Hugging Face Transformers
- Falconsai/nsfw_image_detection
- Tite2/violence-detection

### AWS Services
- Amazon S3
- AWS Lambda
- Amazon Rekognition
- Amazon DynamoDB
- Amazon SNS
- Amazon CloudWatch
- AWS IAM

## Project Workflow

1. User uploads an image through the Flask application.
2. The image is stored locally and uploaded to Amazon S3.
3. Local AI models analyze NSFW and violence content.
4. S3 automatically triggers AWS Lambda.
5. Lambda invokes Amazon Rekognition.
6. Rekognition identifies potentially unsafe content.
7. Results are stored in DynamoDB.
8. If unsafe content is detected, SNS sends an email notification.
9. The Flask application retrieves and displays AWS moderation results.
10. Users can view upload history, and administrators can monitor statistics.

## Requirements

- Windows 10/11
- Python 3.12
- Visual Studio Code
- AWS account
- Configured AWS credentials

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/lekhasreeprabhagiri-ls19/-Cloud-Based-Automated-Image-Moderation-Pipeline-Using-AWS-Rekognition.git Image_Moderation_Project
```

### 2. Open the project folder

```bash
cd Image_Moderation_Project
```

### 3. Create a virtual environment

```bash
py -3.12 -m venv .venv
```

### 4. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure AWS credentials

Configure AWS credentials securely using the AWS CLI or another supported Boto3 credential provider.

Never hardcode or upload AWS access keys to GitHub.

Ensure the configured AWS identity has the required permissions for S3, Rekognition, and DynamoDB operations.

### 7. Start the application

```bash
python app.py
```

### 8. Open in browser

```text
http://127.0.0.1:5000
```

## AWS Configuration

The project uses the following AWS resources:

| Service | Resource |
|---|---|
| Amazon S3 | image-moderation-lekha-2026 |
| AWS Lambda | ImageModerationFunction |
| Amazon DynamoDB | ImageModerationResults |
| Amazon SNS | ImageModerationAlerts |
| AWS Region | ap-southeast-2 |

AWS resources and event triggers must be configured separately before running the cloud-integrated application.

## Project Structure

```text
Image_Moderation_Project/
│
├── app.py
├── moderation.py
├── s3_storage.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── result.html
│   ├── history.html
│   └── admin.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
└── instance/
    └── uploads/
```

## Testing

The following functionalities have been tested:

- Image upload.
- Local NSFW detection.
- Local violence detection.
- Amazon S3 image upload.
- Automatic AWS Lambda invocation.
- Amazon Rekognition image analysis.
- DynamoDB result storage and retrieval.
- SNS email notifications.
- Upload history.
- Admin dashboard.
- CloudWatch execution logs.

## Future Enhancements

- Improved moderation accuracy.
- Additional content classification categories.
- User authentication and authorization.
- Advanced analytics and reporting.
- Improved cloud monitoring.

## Disclaimer

Image moderation predictions are automated and may produce false positives or false negatives. Results should not be treated as definitive safety decisions.

## Author

Cloud-Based Automated Image Moderation Pipeline Using AWS Rekognition.