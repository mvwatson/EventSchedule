import pytesseract
from PIL import Image

def extract_text_from_images(images):
    texts = []
    for img in images:
        try:
            text = pytesseract.image_to_string(img)
            texts.append(text)
        except Exception:
            pass
    return texts
