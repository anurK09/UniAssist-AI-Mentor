import os
import pytesseract
import cv2
from PIL import Image
from pypdf import PdfReader

# 🔥 OCR config (Windows auto-detects Tesseract if installed)
# If you ever need manual path:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text_from_pdf(pdf_path):
    """Extract text from each page of a PDF file."""
    try:
        reader = PdfReader(pdf_path)
        full_text = ""

        for page_num, page in enumerate(reader.pages):
            text = page.extract_text() or ""
            full_text += f"\n--- Page {page_num+1} ---\n{text}"

        return full_text.strip()

    except Exception as e:
        print(f"Error reading PDF {pdf_path}: {e}")
        return ""


def extract_text_from_image(image_path):
    """Extract text from an image using OCR."""
    try:
        # Read image
        img = cv2.imread(image_path)

        if img is None:
            return ""

        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # Apply threshold to clean noise
        gray = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY)[1]

        # OCR
        text = pytesseract.image_to_string(gray)
        return text.strip()

    except Exception as e:
        print(f"Error reading image {image_path}: {e}")
        return ""


def clean_text(text):
    """Basic cleaning for extracted text."""
    if not text:
        return ""

    text = text.replace("\n\n", "\n")
    text = text.replace("\t", " ")
    text = " ".join(text.split())  # normalize whitespace
    return text.strip()


def load_and_ingest(file_path):
    """
    Main function:
    - Detect file type (PDF / image / text)
    - Extract text
    - Clean text
    - Return structured data
    """
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        raw_text = extract_text_from_pdf(file_path)

    elif ext in [".png", ".jpg", ".jpeg"]:
        raw_text = extract_text_from_image(file_path)

    elif ext in [".txt"]:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                raw_text = f.read()
        except:
            raw_text = ""

    else:
        print(f"Unsupported file type: {file_path}")
        return {"text": "", "metadata": {}}

    cleaned = clean_text(raw_text)

    return {
        "text": cleaned,
        "metadata": {
            "source": os.path.basename(file_path),
            "length": len(cleaned),
            "type": ext,
        },
    }


if __name__ == "__main__":
    # ⭐ Test run
    test_file = "../uploads/sample.pdf"  # change this
    result = load_and_ingest(test_file)
    print("\nExtracted Text Preview:")
    print(result["text"][:500])
