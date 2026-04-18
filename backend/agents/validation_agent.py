from backend.utils.logger import logger

def validation_agent(state):
    logger.info("Validation Agent Started")

    if not state["customer_id"] or not state["old_name"] or not state["new_name"]:
        raise ValueError("Missing required fields")

    state["validation_passed"] = True

    logger.info("Validation Completed")
    return state