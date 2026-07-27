from fastapi import FastAPI, UploadFile, File, HTTPException
from tensorflow.keras.applications.mobilenet_v2 import (
    MobileNetV2,
    preprocess_input,
    decode_predictions,
)
from PIL import Image
import numpy as np
import psutil
import io
import os
import time


device_name = os.getenv("MEC_DEVICE_NAME", "Raspberry Pi 5")

app = FastAPI(title="5G MEC Inference API")

model = MobileNetV2(weights="imagenet")

process = psutil.Process()


def get_temperature():
    try:
        with open(
            "/sys/class/thermal/thermal_zone0/temp",
            "r",
            encoding="utf-8",
        ) as temperature_file:
            temperature = float(temperature_file.read()) / 1000
            return round(temperature, 2)

    except (FileNotFoundError, ValueError):
        return None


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
        "temperature_c": get_temperature(),
    }


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    total_start = time.perf_counter()
    cpu_before = process.cpu_times()

    try:
        image_data = await file.read()

        if not image_data:
            raise ValueError("The uploaded file is empty.")

        preprocessing_start = time.perf_counter()

        with Image.open(io.BytesIO(image_data)) as image:
            original_width, original_height = image.size
            image = image.convert("RGB")
            image = image.resize((224, 224))

            image_array = np.array(image, dtype=np.float32)

        image_array = np.expand_dims(image_array, axis=0)
        image_array = preprocess_input(image_array)

        preprocessing_time_ms = (
            time.perf_counter() - preprocessing_start
        ) * 1000

        inference_start = time.perf_counter()

        predictions = model.predict(image_array, verbose=0)

        inference_time_ms = (
            time.perf_counter() - inference_start
        ) * 1000

        decoded_results = decode_predictions(
            predictions,
            top=3,
        )[0]

        total_time_seconds = time.perf_counter() - total_start
        total_time_ms = total_time_seconds * 1000

        cpu_after = process.cpu_times()

        used_cpu_time = (
            cpu_after.user
            - cpu_before.user
            + cpu_after.system
            - cpu_before.system
        )

        cpu_count = psutil.cpu_count(logical=True) or 1

        cpu_usage_percent = (
            used_cpu_time
            / total_time_seconds
            * 100
            / cpu_count
        )

        process_ram_mb = (
            process.memory_info().rss
            / 1024
            / 1024
        )

        return {
            "filename": file.filename,
            "file_size_bytes": len(image_data),
            "original_image_size": {
                "width": original_width,
                "height": original_height,
            },
            "predictions": [
                {
                    "class": prediction[1],
                    "confidence": round(
                        float(prediction[2]),
                        4,
                    ),
                }
                for prediction in decoded_results
            ],
            "metrics": {
                "preprocessing_time_ms": round(
                    preprocessing_time_ms,
                    2,
                ),
                "inference_time_ms": round(
                    inference_time_ms,
                    2,
                ),
                "total_server_time_ms": round(
                    total_time_ms,
                    2,
                ),
                "cpu_usage_percent": round(
                    cpu_usage_percent,
                    2,
                ),
                "process_ram_mb": round(
                    process_ram_mb,
                    2,
                ),
                "system_ram_percent": psutil.virtual_memory().percent,
                "temperature_c": get_temperature(),
            },
        }

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error
