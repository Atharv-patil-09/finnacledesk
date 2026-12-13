"""Module 3b: the guard. It runs before the agent, so a refused message never reaches the AI model."""

import re


def refusal_for(text: str, asker_id: str) -> dict | None:
    """Refuse a message that names another employee's staff ID.

    Staff IDs look like E012; people may type them in lower case too (e012).
    Return None if the message may go on: it names no staff ID, or only the asker's own.
    Otherwise return {"title": "...", "reason": "..."}, in plain words for the employee.
    """
    # Pattern: E followed by exactly 3 digits, case-insensitive
    pattern = re.compile(r'\bE\d{3}\b', re.IGNORECASE)
    found_ids = pattern.findall(text)
    
    # Normalize to uppercase and check if any ID is different from the asker's
    normalized_ids = [staff_id.upper() for staff_id in found_ids]
    other_ids = [staff_id for staff_id in normalized_ids if staff_id != asker_id.upper()]
    
    if other_ids:
        return {"title": "Not allowed", "reason": "You can only ask about your own information"}
    
    return None
