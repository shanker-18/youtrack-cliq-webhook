def handle_sum_year_toggle(n_current, n_next):
    """Toggle between current year and next year plan data."""
    trig = callback_context.triggered[0]["prop_id"].split(".")[0] if callback_context.triggered else ""
    is_next = (trig == "btn-sum-year-next")
    if is_next:
        return "next", "nav-segmented-item", None, "nav-segmented-item active", None
    return "current", "nav-segmented-item active", None, "nav-segmented-item", None
