    # ── Year override for Next Year ──
    curr_kv = KenvueCalendar.get_date_info(date.today())
    plan_year = curr_kv.kv_year
    if year_selection == "next":
        plan_year_override = plan_year + 1
        year_tag = "next"
    else:
        plan_year_override = None
        year_tag = "current"
