const API = "https://zwe7mtdke5prdu2jjottaiqfcu0pgfip.lambda-url.ap-southeast-2.on.aws/";

document.addEventListener("DOMContentLoaded", () => {

    const input = document.getElementById("imageInput");
    const fileName = document.getElementById("fileName");
    const previewWrap = document.getElementById("previewWrap");
    const preview = document.getElementById("preview");
    const form = document.getElementById("uploadForm");
    const button = form.querySelector('button[type="submit"]');

    if (!input || !form) return;

    input.addEventListener("change", () => {

        const file = input.files[0];

        if (!file) {
            fileName.textContent = "No file selected";
            previewWrap.hidden = true;
            return;
        }

        fileName.textContent = file.name;

        if (file.type.startsWith("image/")) {
            preview.src = URL.createObjectURL(file);
            previewWrap.hidden = false;
        } else {
            previewWrap.hidden = true;
        }
    });

    form.addEventListener("submit", async (event) => {

        event.preventDefault();

        const file = input.files[0];

        if (!file) {
            alert("Please choose an image first.");
            return;
        }

        if (file.size > 10 * 1024 * 1024) {
            alert("Please select an image smaller than 10 MB.");
            return;
        }

        try {

            button.disabled = true;
            button.textContent = "Uploading...";

            const response = await fetch(API);
            const data = await response.json();

            if (!data.url || !data.key) {
                throw new Error("Could not generate upload URL.");
            }

            const uploadResponse = await fetch(data.url, {
                method: "PUT",
                body: file
            });

            if (!uploadResponse.ok) {
                throw new Error("Image upload failed.");
            }

            button.textContent = "Processing...";

            window.location.href =
                "result.html?key=" + encodeURIComponent(data.key);

        } catch (error) {

            console.error(error);
            alert("Upload failed: " + error.message);

            button.disabled = false;
            button.textContent = "Upload and Analyze →";
        }
    });
});