from transformers import pipeline
from PIL import Image
from pathlib import Path

MODEL_NAME = "Tite2/violence-detection"

print("Loading violence model...")

violence_model = pipeline(
    "image-classification",
    model=MODEL_NAME
)

print("Model loaded successfully!")
print("Labels:", violence_model.model.config.id2label)

# Find the latest uploaded image
BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "instance" / "uploads"

images = [
    file for file in UPLOAD_DIR.iterdir()
    if file.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
]

if not images:
    print("No uploaded images found!")
else:
    image_path = max(images, key=lambda x: x.stat().st_mtime)

    print("Testing image:", image_path.name)

    image = Image.open(image_path).convert("RGB")

    results = violence_model(image)

    print("Violence detection results:", results)