from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from backend.config import GROQ_API_KEY
import json
from backend.utils.logger import logger

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=GROQ_API_KEY,
    temperature=0
)

def extract_fields_with_llm(ocr_text: str) -> dict:
    logger.info("LLM Extraction Started")

    prompt = f"""
    You are an expert in extracting structured data from marriage certificates.

    Extract the following fields:
    1. bride_name (name before marriage)
    2. married_name (name after marriage)

    Instructions:
    - Return ONLY valid JSON
    - No explanation
    - If not found, return "NOT_FOUND"
    - Be robust to OCR errors (e.g., "Sharrna" → "Sharma")
    - Names may appear in different formats

    ----------------------
    Examples:

    Example 1:
    Text:
    Bride Name: Priya Sharma
    Married Name: Priya Mehta

    Output:
    {{
      "bride_name": "Priya Sharma",
      "married_name": "Priya Mehta"
    }}

    Example 2:
    Text:
    Name of Bride: Anjali Verma
    Name After Marriage: Anjali Singh

    Output:
    {{
      "bride_name": "Anjali Verma",
      "married_name": "Anjali Singh"
    }}

    Example 3:
    Text:
    Brlde Nme: Pooja Kumari
    Marrled Nme: Pooja Gupta

    Output:
    {{
      "bride_name": "Pooja Kumari",
      "married_name": "Pooja Gupta"
    }}

    Example 4:
    Text:
    Priya Sharma (Bride)
    Priya Mehta (After Marriage)

    Output:
    {{
      "bride_name": "Priya Sharma",
      "married_name": "Priya Mehta"
    }}

    Example 5:
    Text:
    Bride: Kavita Rani
    After Marriage Name: Kavita Yadav

    Output:
    {{
      "bride_name": "Kavita Rani",
      "married_name": "Kavita Yadav"
    }}

    ----------------------

    Now extract from this:

    OCR TEXT:
    \"\"\"{ocr_text}\"\"\"
    """

    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        content = response.content.strip()

        # 🔹 Clean possible junk
        content = content.replace("```json", "").replace("```", "").strip()

        try:
            data = json.loads(content)
        except:
            logger.error("Invalid JSON from LLM")
            print("BAD RESPONSE:", content)

            data = {
                "bride_name": "NOT_FOUND",
                "married_name": "NOT_FOUND"
            }

        logger.info("LLM Extraction Successful")
        return data

    except Exception as e:
        logger.error(f"LLM Extraction Failed: {e}")
        return {
            "bride_name": "NOT_FOUND",
            "married_name": "NOT_FOUND",
        }