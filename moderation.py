from transformers import pipeline
from PIL import Image

print("Loading NSFW model...")

nsfw_model = pipeline(
    "image-classification",
    model="Falconsai/nsfw_image_detection"
)

print("Loading Violence model...")

violence_model = pipeline(
    "image-classification",
    model="Tite2/violence-detection"
)


def moderate_image(image_path):

    image = Image.open(image_path).convert("RGB")

    # NSFW detection
    nsfw_results = nsfw_model(image)
    nsfw_prediction = max(nsfw_results, key=lambda x: x["score"])

    # Violence detection
    violence_results = violence_model(image)
    violence_prediction = max(violence_results, key=lambda x: x["score"])

    nsfw_label = nsfw_prediction["label"]
    violence_label = violence_prediction["label"]

    nsfw_confidence = round(nsfw_prediction["score"] * 100, 2)
    violence_confidence = round(violence_prediction["score"] * 100, 2)

    if (
        nsfw_label.lower() == "nsfw"
        or violence_label.lower() == "violence"
    ):
        status = "Unsafe"
    else:
        status = "Safe"

    return {
        "status": status,
        "nsfw_label": nsfw_label,
        "nsfw_confidence": nsfw_confidence,
        "violence_label": violence_label,
        "violence_confidence": violence_confidence
    }