# Cloud-Based Automated Image Moderation Pipeline Using AWS Rekognition

A starter version of the project that runs locally with Flask. It currently supports image uploads and a simple results/history interface.

## Important: local demo limitation

This starter app does **not** analyze image content yet. The result page clearly reports that it is in demo mode. AWS Rekognition, S3, Lambda, DynamoDB and API Gateway will be integrated in a later phase.

## Requirements

- Windows 10/11
- Python 3.12 recommended
- VS Code (optional)

Check Python:
```powershell
py -3.12 --version
```

## Run on Windows

1. Extract `Image_Moderation_Project.zip`.
2. Open the extracted `Image_Moderation_Project` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Run these commands one by one:

```powershell
py -3.12 -m venv .venv
```

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this command in that terminal, then activate again:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

5. Install dependencies:
```powershell
python -m pip install -r requirements.txt
```

6. Start the app:
```powershell
python app.py
```

7. Open this address in your browser:
`http://127.0.0.1:5000`

Choose an image, upload it, and view the demo result. Use **History** to see uploads made during the current server session.

## Stop the server

Go to the terminal and press `Ctrl + C`.

## Project structure

```text
Image_Moderation_Project/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── result.html
│   └── history.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
└── instance/
    └── uploads/   (created automatically; uploaded files are stored here)
```

## Next development phase

After confirming this local starter app runs, we can implement real local image-analysis functionality if needed, then connect AWS S3, Lambda, Rekognition, DynamoDB and API Gateway. Do not treat the current demo status as a real safety/moderation decision.
