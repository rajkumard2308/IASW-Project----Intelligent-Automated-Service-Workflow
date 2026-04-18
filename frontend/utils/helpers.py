def validate_inputs(customer_id, old_name, new_name):
    if not customer_id or not old_name or not new_name:
        return False, "All fields are required"

    if old_name == new_name:
        return False, "Old name and new name cannot be same"

    return True, ""
