
import os
import json
import numpy as np
import tensorflow as tf

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from tensorflow.keras.preprocessing import image

# Inisialisasi Flask
app = Flask(__name__)

# Konfigurasi folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(
    BASE_DIR, "models", "mobilenetv2_finetuned_v2.keras"
)
CLASS_PATH = os.path.join(BASE_DIR, "class_names.json")
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Daftar kelas
with open(CLASS_PATH, "r") as file:
    class_names = json.load(file)

# Memuat model
model = tf.keras.models.load_model(MODEL_PATH)

# Ukuran gambar
IMG_SIZE = (224, 224)

# Ekstensi gambar yang diperbolehkan
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


def predict_image(image_path):
    img = image.load_img(
        image_path,
        target_size=IMG_SIZE
    )

    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)

    # Preprocessing MobileNetV2
    img_array = tf.keras.applications.mobilenet_v2.preprocess_input(
        img_array
    )

    predictions = model.predict(img_array, verbose=0)[0]

    predicted_index = int(np.argmax(predictions))
    predicted_class = class_names[predicted_index]
    confidence = float(predictions[predicted_index]) * 100

    return predicted_class, confidence


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    confidence = None
    image_path = None
    error = None

    if request.method == "POST":
        if "image" not in request.files:
            error = "Silakan pilih gambar terlebih dahulu."
        else:
            file = request.files["image"]

            if file.filename == "":
                error = "Belum ada gambar yang dipilih."

            elif not allowed_file(file.filename):
                error = "Format gambar harus PNG, JPG, JPEG, atau WEBP."

            else:
                filename = secure_filename(file.filename)
                save_path = os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    filename
                )

                file.save(save_path)

                prediction, confidence = predict_image(save_path)

                image_path = "uploads/" + filename

    return render_template(
        "index.html",
        prediction=prediction,
        confidence=confidence,
        image_path=image_path,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
