"""Check the TensorFlow version and available physical devices.

The code was originally executed as a short ``python -c`` command on the AWS EC2 instance.
"""

import tensorflow as tf

print("TensorFlow:", tf.__version__)
print("Devices:", tf.config.list_physical_devices())
