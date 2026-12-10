    plan_year_override = None
    if year_selection == "next":
        _, current_plan_year = get_active_years()
        plan_year_override = current_plan_year + 1
