# terminal_logic.py

def validate_procurement(dept, role, brief, terms_checked):
    if not dept:
        return False, "Validation Error: Target corporate department must be designated."
    if not role:
        return False, "Validation Error: Assigned engineering role must be defined."
    if not brief.strip() or len(brief.strip()) < 10:
        return False, "Validation Error: Scope brief must be complete (minimum 10 characters)."
    if not terms_checked:
        return False, "Security Error: You must acknowledge corporate infrastructure compliance protocols."

    return True, "SYSTEM ASSIGNMENT SECURED: Contract dispatched to system server logs!"
