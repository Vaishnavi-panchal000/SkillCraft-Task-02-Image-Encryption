# SkillCraft Technology — Task 02: Image Encryption Tool

A beginner-friendly Python project that demonstrates image encryption through pixel manipulation.

## Objective
Create a simple image encryption/decryption tool by applying a mathematical operation to every pixel channel. This project uses the bitwise XOR (`^`) operation.

## Features
- Encrypts and decrypts image pixel values using a numeric key.
- Supports common image inputs that Pillow can open.
- Saves results as PNG to preserve pixel values.
- Validates the input file and key range (`0–255`).
- Includes a sample image and example outputs.

## How it works
For each red, green, and blue channel value `P`, the program calculates:

`transformed_value = P XOR key`

XOR is reversible: `(P XOR key) XOR key = P`. Therefore, using the same key again restores the original pixel values. This is a learning exercise and **not secure enough for protecting sensitive images**.

## Requirements
- Python 3.9+
- Pillow

Install the dependency:

```bash
python -m pip install -r requirements.txt
```

## Run the program

From the project folder:

### 1. Encrypt the sample image

```bash
python image_encryption.py --input sample_images/sample_image.png --output outputs/encrypted.png --key 123
```

### 2. Decrypt it

Run the same operation on the encrypted image with the **same key**:

```bash
python image_encryption.py --input outputs/encrypted.png --output outputs/decrypted.png --key 123
```

The decrypted image should match the original sample image pixel-for-pixel.

### Use your own image

```bash
python image_encryption.py --input "path/to/your-image.jpg" --output outputs/my_encrypted.png --key 42
```

Use the same key to reverse the transformation. Keep the encrypted output in PNG format.

## Project structure

```text
SkillCraft_Task_02_Image_Encryption/
├── image_encryption.py
├── requirements.txt
├── README.md
├── sample_images/
│   └── sample_image.png
└── outputs/
    ├── encrypted.png
    └── decrypted.png
```

## Concepts used
- Python functions and command-line arguments
- Image processing with Pillow
- RGB pixels and pixel manipulation
- Bitwise XOR
- Reversible transformations and file validation

## Task
SkillCraft Technology — Task 02: Image Encryption Tool

## Disclaimer
This project is for educational demonstration only. XOR with a repeated single-byte key is not modern, secure image encryption.
