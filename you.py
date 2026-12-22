    if plan_year_override:
        plan_yr_str = str(plan_year_override)
        if plan_yr_str not in data_by_year:
            data_by_year[plan_yr_str] = {
                "pos_val": [None] * 12,
                "factory_pos": [None] * 12,
                "pos_u": [None] * 12,
            }
