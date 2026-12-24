# Cloud-Based Automated Image Moderation Pipeline Using AWS Rekognition

## Overview

A cloud-based image moderation system that automatically detects potentially unsafe images using Amazon Rekognition and AWS serverless services.

The application allows users to upload images, receive moderation results, view upload history, and monitor moderation statistics through a publicly accessible web interface.

## Live Demo

**Public Website:**  
http://image-moderation-lekha-2026.s3-website-ap-southeast-2.amazonaws.com/

## Features

- Image upload with file validation.
- Cloud image storage using Amazon S3.
- Automated image processing using AWS Lambda.
- Unsafe content detection using Amazon Rekognition.
- Moderation result storage using Amazon DynamoDB.
- Email notifications for unsafe images using Amazon SNS.
- Real-time moderation result display.
- Upload history with moderation status.
- Admin dashboard with image statistics.
- Cloud monitoring using Amazon CloudWatch.

## Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend and Cloud
- AWS Lambda
- Boto3
- Python

### Artificial Intelligence
- Amazon Rekognition

### AWS Services
- Amazon S3
- AWS Lambda
- Amazon Rekognition
- Amazon DynamoDB
- Amazon SNS
- Amazon CloudWatch
- AWS IAM

## System Architecture

The application follows a serverless cloud architecture.

1. Users upload images through the public website.
2. Amazon S3 stores the uploaded images.
3. An S3 event automatically triggers AWS Lambda.
4. Lambda invokes Amazon Rekognition for image moderation.
5. Rekognition identifies potentially unsafe content.
6. Moderation results are stored in Amazon DynamoDB.
7. Amazon SNS sends email notifications for unsafe images.
8. The website retrieves and displays moderation results.
9. Users can view upload history and administrators can monitor statistics.

## AWS Configuration

| AWS Service | Resource |
|---|---|
| Amazon S3 | image-moderation-lekha-2026 |
| AWS Lambda | ImageModerationFunction |
| AWS Lambda | ImageApi |
| Amazon Rekognition | Image Moderation |
| Amazon DynamoDB | ImageModerationResults |
| Amazon SNS | ImageModerationAlerts |
| AWS Region | ap-southeast-2 |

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

The following functionalities have been successfully tested:

- Public website accessibility.
- Image upload to Amazon S3.
- Automatic AWS Lambda invocation.
- Amazon Rekognition image analysis.
- Safe and unsafe image classification.
- Moderation label and confidence score display.
- DynamoDB result storage and retrieval.
- SNS email notifications.
- Upload history.
- Admin dashboard statistics.
- CloudWatch execution logs.

## Future Enhancements

- User authentication and authorization.
- Additional content classification categories.
- Advanced analytics and reporting.
- Improved moderation accuracy.
- Enhanced cloud monitoring.

## Disclaimer

Image moderation predictions are automated and may produce false positives or false negatives. Results should not be treated as definitive safety decisions.

## Author


**Project:** Cloud-Based Automated Image Moderation Pipeline Using AWS Rekognition.