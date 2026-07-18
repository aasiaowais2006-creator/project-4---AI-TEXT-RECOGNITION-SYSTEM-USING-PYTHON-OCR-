# AI Text Recognition System (OCR)

## Project Description

This project is developed using Python and Artificial Intelligence libraries.

The program reads an image containing printed text, preprocesses it using OpenCV, and extracts the text using Google's Tesseract OCR Engine.

## Features

- Image preprocessing
- Grayscale conversion
- Gaussian Blur
- Otsu Thresholding
- Text Recognition using OCR
- Displays recognized text

## Technologies Used

- Python
- OpenCV
- pytesseract
- Pillow

## Project Structure

```
AI-Text-Recognition/
│── main.py
│── sample_image.png
│── requirements.txt
└── README.md
```

## Installation

Install required libraries:

```bash
pip install opencv-python pytesseract pillow
```

Install Tesseract OCR:

https://github.com/UB-Mannheim/tesseract/wiki

## How to Run

1. Place an image named `sample_image.png` in the project folder.
2. Run:

```bash
python main.py
```

3. The program will:
   - Read the image
   - Preprocess it
   - Extract the text
   - Print the recognized text
   - Show the original and processed images

## Output

Example:

```
Recognized Text:
Artificial Intelligence Project 4
Industrial Training Kit
```

## Learning Outcomes

- Basic OCR
- Image preprocessing
- OpenCV fundamentals
- AI library integration
- Text extraction from images

## Author

Aasia Owais
