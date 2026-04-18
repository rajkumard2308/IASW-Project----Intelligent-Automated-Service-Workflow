from typing import TypedDict


class GraphState(TypedDict):
    customer_id: str
    old_name: str
    new_name: str
    file_path: str

    ocr_text: str

    extracted_old_name: str
    extracted_new_name: str

    confidence_old_name: float
    confidence_new_name: float
    overall_confidence: float

    document_authenticity: float
    forgery_flag: str

    status: str
    summary: str