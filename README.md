# 🔐 Image Encryption Tool Using Pixel Manipulation

## 📌 Project Overview

This project implements a simple image encryption and decryption tool using Python and pixel manipulation. It uses the bitwise XOR operation to transform the RGB values of image pixels.

This project was developed as **Task 02 of the SkillCraft Technology Internship**.

## 🎯 Objectives

- Understand image processing using Python.
- Perform pixel-level manipulation on images.
- Implement a basic reversible image encryption technique.
- Learn how bitwise XOR operations work.

## ✨ Features

- Encrypts images by modifying RGB pixel values.
- Decrypts images using the same encryption key.
- Supports common image formats through Pillow.
- Saves transformed images in PNG format.
- Includes sample images and encryption/decryption outputs.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Library:** Pillow (PIL)
- **Concepts:** RGB pixel manipulation, bitwise XOR, image processing

## 📂 Project Structure

```text
SkillCraft_Task_02_Image_Encryption/
├── image_encryption.py
├── input.png
├── requirements.txt
├── README.md
├── sample_images/
│   └── sample_image.png
└── outputs/
    ├── encrypted.png
    └── decrypted.png
```

## ⚙️ Installation

Make sure Python is installed on your computer.

Install the required library by running:

```bash
py -m pip install -r requirements.txt
```

## ▶️ How to Run

### 1. Encrypt an Image

Run the following command in the project directory:

```bash
py image_encryption.py --input sample_images/sample_image.png --output outputs/encrypted.png --key 123
```

### 2. Decrypt the Image

Use the same key to restore the original image:

```bash
py image_encryption.py --input outputs/encrypted.png --output outputs/decrypted.png --key 123
```

### 3. View the Results

Open the `outputs` folder to view the encrypted and decrypted images.

The decrypted image should match the original image.

## 🔍 How It Works

The program applies the bitwise XOR operation to each red, green, and blue pixel channel.

**Encryption:**

`Transformed Pixel = Original Pixel XOR Key`

**Decryption:**

`Original Pixel = Transformed Pixel XOR Key`

Because XOR with the same key reverses the operation, the original pixel values can be restored.

## 📸 Output

The project includes:

- Original sample image
- Encrypted image
- Decrypted image

## 📚 Learning Outcomes

- Gained practical experience with Python image processing.
- Learned to manipulate RGB pixel values.
- Understood the XOR operation and reversible transformations.
- Practiced using command-line arguments to run Python programs.

## ⚠️ Disclaimer

This project is intended for educational purposes only. The single-byte XOR technique used here is not secure enough for protecting confidential images and should not be used as production-grade encryption.

## 👩‍💻 Internship

**Organization:** SkillCraft Technology  
**Task:** Task 02 — Image Encryption Tool Using Pixel Manipulation

## 🏷️ Tags

`Python` `ImageEncryption` `ImageProcessing` `PixelManipulation` `SkillCraftTechnology` `InternshipProject`
