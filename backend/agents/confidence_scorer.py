from backend.utils.logger import logger
from difflib import SequenceMatcher


def similarity(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def confidence_scorer(state):
    logger.info("Scoring Started")

    old_name = state["old_name"]
    new_name = state["new_name"]

    extracted_old = state["extracted_old_name"]
    extracted_new = state["extracted_new_name"]

    # 🔹 1. Similarity scores (0 to 1)
    old_sim = similarity(old_name, extracted_old) if extracted_old != "NOT_FOUND" else 0
    new_sim = similarity(new_name, extracted_new) if extracted_new != "NOT_FOUND" else 0

    # 🔹 2. Convert to percentage
    old_score = round(old_sim * 100, 2)
    new_score = round(new_sim * 100, 2)

    # 🔹 3. Document authenticity (already %)
    doc_score = state.get("document_authenticity", 50)

    # 🔹 4. Forgery penalty
    forgery_flag = state.get("forgery_flag", "PASS")
    forgery_penalty = 0 if forgery_flag == "PASS" else -30

    # 🔹 5. Weighted scoring
    overall = (
        (0.4 * old_score) +
        (0.4 * new_score) +
        (0.2 * doc_score)
    ) + forgery_penalty

    overall = max(0, min(100, round(overall, 2)))  # clamp 0–100

    # 🔹 6. Recommendation logic
    if overall >= 85:
        recommendation = "APPROVE"
    elif overall >= 60:
        recommendation = "REVIEW"
    else:
        recommendation = "REJECT"

    # 🔹 7. Update state
    state["confidence_old_name"] = old_score
    state["confidence_new_name"] = new_score
    state["overall_confidence"] = overall
    state["recommendation"] = recommendation
    state["status"] = "AI_VERIFIED_PENDING_HUMAN"

    logger.info(f"Scores → Old: {old_score}, New: {new_score}, Overall: {overall}")
    logger.info(f"Recommendation: {recommendation}")

    return state