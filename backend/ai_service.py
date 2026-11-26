
def generate_ai_suggestions(
    resume_text: str,
    job_description: str,
    rule_based_suggestions: list[str]
) -> list[str]:

    # AI inference is currently disabled.
    # Return transparent, rule-based suggestions instead.
    return rule_based_suggestions.copy()
