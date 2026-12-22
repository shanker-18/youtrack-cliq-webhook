    # For Next Year view, project the base year (current fiscal year) first
    if plan_year_override is not None:
        real_curr_kv_yr_str = str(real_curr_kv_year)
        if real_curr_kv_yr_str in data_by_year and real_curr_kv_yr_str in all_years:
            real_prev_yr_str = str(real_curr_kv_year - 1)
            base_comp = get_kv_month_completeness_status(rows_sf, target_year=real_curr_kv_yr_str)
            _project_consumption_future_months(
                data_by_year, real_curr_kv_yr_str, real_prev_yr_str, real_curr_kv_year,
                base_comp["latest_complete_m_nbr"], model_name, base_comp
            )
            _apply_factory_pos_all_years(data_by_year, [real_curr_kv_yr_str], model_name)
