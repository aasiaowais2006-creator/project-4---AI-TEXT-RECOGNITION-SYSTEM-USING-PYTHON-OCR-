import cv2
import pytesseract

# If using Windows, uncomment and edit this path:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

image = cv2.imread("sample_image.png")

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

gray = cv2.GaussianBlur(gray, (5, 5), 0)

threshold = cv2.threshold(
    gray,
    0,
    255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)[1]

text = pytesseract.image_to_string(threshold)

print("Recognized Text:")
print("-------------------------")
print(text)

cv2.imshow("Original Image", image)
cv2.imshow("Processed Image", threshold)

cv2.waitKey(0)
cv2.destroyAllWindows()
