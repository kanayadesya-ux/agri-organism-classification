document.addEventListener("DOMContentLoaded", function () {
  const imageInput = document.getElementById("image");
  const dropArea = document.getElementById("dropArea");
  const previewContainer = document.getElementById("previewContainer");
  const imagePreview = document.getElementById("imagePreview");
  const fileName = document.getElementById("fileName");
  const removeButton = document.getElementById("removeImage");
  const uploadForm = document.getElementById("uploadForm");

  const allowedTypes = ["image/jpeg", "image/png", "image/webp"];

  if (
    !imageInput ||
    !dropArea ||
    !previewContainer ||
    !imagePreview ||
    !fileName ||
    !removeButton ||
    !uploadForm
  ) {
    return;
  }

  function showPreview(file) {
    if (!file) return;

    if (!allowedTypes.includes(file.type)) {
      alert("Format gambar harus JPG, JPEG, PNG, atau WEBP.");
      imageInput.value = "";
      return;
    }

    if (file.size > 10 * 1024 * 1024) {
      alert("Ukuran gambar maksimal 10 MB.");
      imageInput.value = "";
      return;
    }

    const reader = new FileReader();

    reader.onload = function (event) {
      imagePreview.src = event.target.result;
      fileName.textContent = file.name;
      previewContainer.classList.add("show");
    };

    reader.readAsDataURL(file);
  }

  imageInput.addEventListener("change", function () {
    showPreview(this.files[0]);
  });

  dropArea.addEventListener("dragover", function (event) {
    event.preventDefault();
    dropArea.classList.add("drag-over");
  });

  dropArea.addEventListener("dragleave", function (event) {
    if (!dropArea.contains(event.relatedTarget)) {
      dropArea.classList.remove("drag-over");
    }
  });

  dropArea.addEventListener("drop", function (event) {
    event.preventDefault();
    dropArea.classList.remove("drag-over");

    const files = event.dataTransfer.files;

    if (files.length > 0) {
      imageInput.files = files;
      showPreview(files[0]);
    }
  });

  removeButton.addEventListener("click", function () {
    imageInput.value = "";
    imagePreview.src = "";
    fileName.textContent = "";
    previewContainer.classList.remove("show");
  });

  uploadForm.addEventListener("submit", function (event) {
    if (!imageInput.files || imageInput.files.length === 0) {
      event.preventDefault();
      alert("Silakan pilih gambar terlebih dahulu.");
    }
  });

  // Animasi interaktif robot
  const heroImage = document.querySelector(".hero-image");

  if (heroImage) {
    heroImage.addEventListener("mousemove", function (event) {
      const rect = heroImage.getBoundingClientRect();

      const x = (event.clientX - rect.left) / rect.width - 0.5;
      const y = (event.clientY - rect.top) / rect.height - 0.5;

      heroImage.style.setProperty("--move-x", `${x * 12}px`);
      heroImage.style.setProperty("--move-y", `${y * 12}px`);
    });

    heroImage.addEventListener("mouseleave", function () {
      heroImage.style.setProperty("--move-x", "0px");
      heroImage.style.setProperty("--move-y", "0px");
    });
  }
});
