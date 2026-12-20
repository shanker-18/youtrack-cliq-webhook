    # --- Year Selector override ---
    plan_year_override = None
    year_tag = "current"
    if year_selection == "next":
        env_year = os.getenv("IBP_PLAN_YEAR")
        try:
            d_info = KenvueCalendar.get_date_info(date.today())
            base_plan_year = int(env_year) if (env_year and env_year.isdigit()) else d_info.kv_year
        except Exception:
            base_plan_year = date.today().year
        plan_year_override = base_plan_year + 1
        year_tag = "next"
        fiscal_badge = f"Plan Year {plan_year_override}"
