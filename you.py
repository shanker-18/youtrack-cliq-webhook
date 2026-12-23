    if plan_year_override is not None:
        base_yr = str(real_curr_kv_year)
        base_prev = str(real_curr_kv_year - 1)
        base_comp = get_kv_month_completeness_status(rows_sf, target_year=base_yr)
        _project_consumption_future_months(
            data_by_year, base_yr, base_prev, real_curr_kv_year, base_comp["latest_complete_m_nbr"], model_name, base_comp
        )
        _project_consumption_future_months(
            data_by_year, latest_year, str(int(latest_year) - 1), latest_year_int, 0, model_name, comp_status
        )
    else:
        _project_consumption_future_months(
            data_by_year, latest_year, prev_year, latest_year_int, comp_status["latest_complete_m_nbr"], model_name, comp_status
        )
