def get_stage(stress: float, clarity: float) -> str:
    """
    Determine the user's transformation stage based on stress and clarity.

    Args:
        stress (float): Stress level (1-10).
        clarity (float): Clarity level (1-10).

    Returns:
        str: Transformation stage ("Innerverse" or "Phoenix").

    Raises:
        ValueError: If inputs are out of the 1-10 range.
    """
    # Validate inputs
    if not (1 <= stress <= 10):
        raise ValueError("Stress must be between 1 and 10.")
    if not (1 <= clarity <= 10):
        raise ValueError("Clarity must be between 1 and 10.")

    # Determine stage
    if stress > 6:
        return "Innerverse"
    return "Phoenix"