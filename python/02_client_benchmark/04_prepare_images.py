import argparse
from pathlib import Path

from PIL import Image


parser = argparse.ArgumentParser(
    description="Create test images at different sizes"
)

parser.add_argument(
    "image",
    help="Path to the original image",
)

args = parser.parse_args()

input_path = Path(args.image)

if not input_path.is_file():
    raise SystemExit(f"Image does not exist: {input_path}")


output_directory = Path("test-images")
output_directory.mkdir(exist_ok=True)

widths = [224, 640, 1280]


with Image.open(input_path) as original_image:
    original_image = original_image.convert("RGB")

    for width in widths:
        resized_image = original_image.copy()

        resized_image.thumbnail(
            (width, width),
        )

        output_path = (
            output_directory
            / f"image_{width}.jpg"
        )

        resized_image.save(
            output_path,
            format="JPEG",
            quality=85,
            optimize=True,
        )

        file_size = output_path.stat().st_size

        print(
            f"Saved: {output_path} | "
            f"Dimensions: {resized_image.width}x"
            f"{resized_image.height} | "
            f"Size: {file_size} bytes"
        )
