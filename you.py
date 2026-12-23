
    # Plan year shell for Next Year view
    if plan_year_override is not None:
        plan_yr_str = str(plan_year_override)
        if plan_yr_str not in data_by_year:
            data_by_year[plan_yr_str] = {
                "pos_val": [None] * 12,
                "factory_pos": [None] * 12,
                "pos_u": [None] * 12,
            }

    max_year = plan_year_override if plan_year_override else curr_kv_year
    min_year = max(2022, max_year - 4)
