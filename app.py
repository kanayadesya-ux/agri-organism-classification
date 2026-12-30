
import os
import json
import numpy as np
import tensorflow as tf

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from tensorflow.keras.preprocessing import image


# ==========================================
# 1. INISIALISASI FLASK
# ==========================================

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CNN_MODEL_PATH = os.path.join(
    BASE_DIR, "models", "best_cnn.keras"
)

MOBILENET_MODEL_PATH = os.path.join(
    BASE_DIR, "models", "mobilenetv2_finetuned_v2.keras"
)

CLASS_PATH = os.path.join(BASE_DIR, "class_names.json")

UPLOAD_FOLDER = os.path.join(
    BASE_DIR, "static", "uploads"
)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ==========================================
# 2. MEMUAT NAMA KELAS
# ==========================================

with open(CLASS_PATH, "r") as file:
    class_names = json.load(file)


# ==========================================
# 3. MEMUAT KEDUA MODEL
# ==========================================

print("Memuat model CNN...")

cnn_model = tf.keras.models.load_model(
    CNN_MODEL_PATH,
    compile=False
)

print("Model CNN berhasil dimuat.")

print("Memuat model MobileNetV2...")

mobilenet_model = tf.keras.models.load_model(
    MOBILENET_MODEL_PATH,
    compile=False
)

print("Model MobileNetV2 berhasil dimuat.")


# ==========================================
# 4. KONFIGURASI
# ==========================================

IMG_SIZE = (224, 224)

# Threshold confidence untuk penyaringan awal
MIN_CONFIDENCE = 70.0

ALLOWED_EXTENSIONS = {
    "png",
    "jpg",
    "jpeg",
    "webp"
}


# ==========================================
# 5. VALIDASI FORMAT GAMBAR
# ==========================================

def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


# ==========================================
# 6. PREPROCESSING DAN PREDIKSI
# ==========================================

def predict_image(image_path):

    # Membaca dan mengubah ukuran gambar
    img = image.load_img(
        image_path,
        target_size=IMG_SIZE,
        color_mode="rgb"
    )

    img_array = image.img_to_array(img).astype("float32")

    # --------------------------------------
    # PREPROCESSING CNN
    # Normalisasi pixel menjadi 0 sampai 1
    # --------------------------------------

    cnn_input = img_array / 255.0

    cnn_input = np.expand_dims(
        cnn_input,
        axis=0
    )

    # --------------------------------------
    # PREPROCESSING MOBILENETV2
    # --------------------------------------

    mobilenet_input = np.expand_dims(
        img_array.copy(),
        axis=0
    )

    mobilenet_input = (
        tf.keras.applications.mobilenet_v2.preprocess_input(
            mobilenet_input
        )
    )

    # --------------------------------------
    # PREDIKSI CNN
    # --------------------------------------

    cnn_predictions = cnn_model.predict(
        cnn_input,
        verbose=0
    )[0]

    # --------------------------------------
    # PREDIKSI MOBILENETV2
    # --------------------------------------

    mobilenet_predictions = mobilenet_model.predict(
        mobilenet_input,
        verbose=0
    )[0]

    # Memastikan jumlah output sesuai jumlah kelas
    if (
        len(cnn_predictions) != len(class_names)
        or len(mobilenet_predictions) != len(class_names)
    ):
        raise ValueError(
            "Jumlah output model tidak sesuai dengan jumlah kelas."
        )

    # --------------------------------------
    # HASIL PREDIKSI CNN
    # --------------------------------------

    cnn_index = int(np.argmax(cnn_predictions))

    cnn_prediction = class_names[cnn_index]

    cnn_confidence = float(
        cnn_predictions[cnn_index] * 100
    )

    # --------------------------------------
    # HASIL PREDIKSI MOBILENETV2
    # --------------------------------------

    mobilenet_index = int(
        np.argmax(mobilenet_predictions)
    )

    mobilenet_prediction = class_names[
        mobilenet_index
    ]

    mobilenet_confidence = float(
        mobilenet_predictions[mobilenet_index] * 100
    )

    # --------------------------------------
    # HASIL PENYARINGAN GAMBAR
    # --------------------------------------

    is_recognized = (
        mobilenet_confidence >= MIN_CONFIDENCE
    )

    return {
        "cnn_prediction": cnn_prediction,
        "cnn_confidence": cnn_confidence,

        "mobilenet_prediction": mobilenet_prediction,
        "mobilenet_confidence": mobilenet_confidence,

        "is_recognized": is_recognized
    }


# ==========================================
# 7. ROUTE UTAMA
# ==========================================

@app.route("/", methods=["GET", "POST"])
def index():

    prediction = None
    confidence = None
    image_path = None
    error = None

    cnn_prediction = None
    cnn_confidence = None

    mobilenet_prediction = None
    mobilenet_confidence = None

    is_recognized = None

    if request.method == "POST":

        if "image" not in request.files:

            error = "Silakan pilih gambar terlebih dahulu."

        else:

            file = request.files["image"]

            if file.filename == "":

                error = "Belum ada gambar yang dipilih."

            elif not allowed_file(file.filename):

                error = (
                    "Format gambar harus PNG, JPG, JPEG, atau WEBP."
                )

            else:

                filename = secure_filename(file.filename)

                save_path = os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    filename
                )

                file.save(save_path)

                try:

                    results = predict_image(save_path)

                    cnn_prediction = results["cnn_prediction"]
                    cnn_confidence = results["cnn_confidence"]

                    mobilenet_prediction = (
                        results["mobilenet_prediction"]
                    )

                    mobilenet_confidence = (
                        results["mobilenet_confidence"]
                    )

                    is_recognized = results["is_recognized"]

                    # Variabel lama tetap disediakan
                    # untuk kompatibilitas template.
                    prediction = mobilenet_prediction
                    confidence = mobilenet_confidence

                    image_path = "uploads/" + filename

                except Exception as e:

                    error = (
                        "Terjadi kesalahan saat memproses gambar: "
                        + str(e)
                    )

    return render_template(
        "index.html",

        prediction=prediction,
        confidence=confidence,

        cnn_prediction=cnn_prediction,
        cnn_confidence=cnn_confidence,

        mobilenet_prediction=mobilenet_prediction,
        mobilenet_confidence=mobilenet_confidence,

        is_recognized=is_recognized,

        image_path=image_path,
        error=error
    )


# ==========================================
# 8. MENJALANKAN APLIKASI
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)
