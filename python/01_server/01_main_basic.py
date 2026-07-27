from fastapi import FastAPI, UploadFile, File, HTTPException
from tensorflow.keras.applications.mobilenet_v2 import (
    MobileNetV2,
    preprocess_input,
    decode_predictions,
)
from PIL import Image
import numpy as np
import io
import os


device_name = os.getenv("MEC_DEVICE_NAME", "Raspberry Pi 5")

app = FastAPI(title="5G MEC Inference API")

model = MobileNetV2(weights="imagenet")


@app.get("/")
def home():
    return {
        "message": "MEC server is running",
        "device": device_name,
        "model": "MobileNetV2",
    }


@app.get("/health")
def health():
    return {
        "status": "online",
    }


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        image_data = await file.read()

        if not image_data:
            raise ValueError("The uploaded file is empty.")

        with Image.open(io.BytesIO(image_data)) as image:
            image = image.convert("RGB")
            image = image.resize((224, 224))
            image_array = np.array(image, dtype=np.float32)

        image_array = np.expand_dims(image_array, axis=0)
        image_array = preprocess_input(image_array)

        predictions = model.predict(image_array, verbose=0)
        decoded_results = decode_predictions(predictions, top=3)[0]

        return {
            "filename": file.filename,
            "predictions": [
                {
                    "class": prediction[1],
                    "confidence": round(float(prediction[2]), 4),
                }
                for prediction in decoded_results
            ],
        }

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error
