def _safe_sub(a, b):
    """Subtract two optional floats, returning None if both are None."""
    if a is None and b is None:
        return None
    return (a or 0.0) - (b or 0.0)
