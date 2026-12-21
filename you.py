def handle_val_year_toggle(n_current, n_next):
    """Toggle between Current Year and Next Year in Validation Dashboard."""
    curr_kv = KenvueCalendar.get_date_info(date.today())
    trig = callback_context.triggered_id
    if trig == "btn-val-year-next":
        badge_text = f"Fiscal: {curr_kv.kv_month_abbr} {curr_kv.kv_year + 1}"
        return "next", badge_text
    badge_text = f"Fiscal: {curr_kv.kv_month_abbr} {curr_kv.kv_year}"
    return "current", badge_text
