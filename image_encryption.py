"""
SkillCraft Technology - Task 02
Simple Image Encryption Tool using Pixel Manipulation

Uses reversible XOR operations on each RGB pixel channel.
This is an educational demonstration, not production-grade cryptography.
"""

from pathlib import Path
import argparse
from PIL import Image


def transform_image(input_path: str, output_path: str, key: int) -> None:
    """Encrypt or decrypt an image by XOR-ing every color channel with key."""
    if not 0 <= key <= 255:
        raise ValueError("Key must be an integer from 0 to 255.")

    source = Path(input_path)
    destination = Path(output_path)
    if not source.is_file():
        raise FileNotFoundError(f"Input image not found: {source}")

    # Convert to RGB so the transformation is consistent and lossless in PNG.
    with Image.open(source) as image:
        rgb = image.convert("RGB")
        pixels = rgb.load()
        for y in range(rgb.height):
            for x in range(rgb.width):
                r, g, b = pixels[x, y]
                pixels[x, y] = (r ^ key, g ^ key, b ^ key)

        destination.parent.mkdir(parents=True, exist_ok=True)
        # Save as PNG to avoid lossy compression changing pixel values.
        rgb.save(destination, format="PNG")


def main():
    parser = argparse.ArgumentParser(
        description="Encrypt/decrypt an image with reversible per-channel XOR."
    )
    parser.add_argument("--input", required=True, help="Path to input image")
    parser.add_argument("--output", required=True, help="Path to output PNG image")
    parser.add_argument(
        "--key", required=True, type=int,
        help="Integer key from 0 to 255; use the same key to reverse the operation"
    )
    args = parser.parse_args()

    try:
        transform_image(args.input, args.output, args.key)
        print(f"Success: saved transformed image to {args.output}")
        print("Use the same key and run the tool again to reverse the transformation.")
    except (ValueError, FileNotFoundError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
