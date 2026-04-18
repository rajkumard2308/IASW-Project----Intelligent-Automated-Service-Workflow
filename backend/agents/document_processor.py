import pymupdf as fitz
import pytesseract
from PIL import Image
from backend.utils.logger import logger
from docx import Document
from backend.agents.llm_extractor import extract_fields_with_llm
import os
import easyocr

reader = easyocr.Reader(['en'])

def extract_text_from_image(path):
    result = reader.readtext(path, detail=0)
    text = " ".join(result)

    print("\n===== OCR TEXT (EasyOCR) =====\n", text)

    return text


def extract_text_from_pdf(path):
    doc = fitz.open(path)
    text = ""

    for page in doc:
        page_text = page.get_text()

        if page_text.strip():
            text += page_text
        else:
            pix = page.get_pixmap()
            img_bytes = pix.tobytes("png")
            image = Image.open(io.BytesIO(img_bytes))
            text += pytesseract.image_to_string(image)

    return text


def extract_text_from_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def extract_text_from_docx(path):
    doc = Document(path)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text


def document_processor(state):
    logger.info("Document Processor Started")

    file_path = state["file_path"]
    ext = os.path.splitext(file_path)[1].lower()

    # 🔹 Select extraction method
    if ext in [".png", ".jpg", ".jpeg"]:
        text = extract_text_from_image(file_path)

    elif ext == ".pdf":
        text = extract_text_from_pdf(file_path)

    elif ext == ".txt":
        text = extract_text_from_txt(file_path)

    elif ext == ".docx":
        text = extract_text_from_docx(file_path)

    else:
        raise ValueError(f"Unsupported file type: {ext}")

    state["ocr_text"] = text

    print("\n===== OCR TEXT =====\n", text)

    # 🔹 LLM extraction (NEW)
    data = extract_fields_with_llm(text)

    state["extracted_old_name"] = data.get("bride_name", "NOT_FOUND")
    state["extracted_new_name"] = data.get("married_name", "NOT_FOUND")

    print("\n===== LLM OUTPUT =====\n", data)
    # 🔹 Mock authenticity
    state["document_authenticity"] = 85.0
    state["forgery_flag"] = "PASS"

    logger.info(f"OCR Completed for {ext}")

    return state