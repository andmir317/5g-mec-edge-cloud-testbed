"""Download and verify the MobileNetV2 ImageNet model.

The code was originally executed as a short ``python -c`` command on the AWS EC2 instance.
"""

from tensorflow.keras.applications import MobileNetV2

model = MobileNetV2(weights="imagenet")
print("MobileNetV2 loaded successfully")
print("Parameters:", model.count_params())
