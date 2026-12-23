document.addEventListener("DOMContentLoaded", () => {
  const input = document.getElementById("imageInput");
  const fileName = document.getElementById("fileName");
  const previewWrap = document.getElementById("previewWrap");
  const preview = document.getElementById("preview");
  const form = document.getElementById("uploadForm");

  if (!input) return;

  input.addEventListener("change", () => {
    const file = input.files && input.files[0];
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

  form.addEventListener("submit", (event) => {
    if (!input.files || !input.files.length) {
      event.preventDefault();
      alert("Please choose an image first.");
    }
  });
});
