    # Completeness check & nullify incomplete months
    comp_status = get_kv_month_completeness_status(rows_sf, target_year=latest_year)
    real_curr_kv_year = KenvueCalendar.get_date_info(date.today()).kv_year
    for yr_k in all_years:
        # For Next Year view, skip only fully historical years (before current fiscal year)
        if plan_year_override is not None and int(yr_k) < real_curr_kv_year:
            continue
        yr_comp = get_kv_month_completeness_status(rows_sf, target_year=yr_k)
        yr_m_details = yr_comp.get("month_details", {})
        for m_n in range(1, 13):
            if not yr_m_details.get(m_n, {}).get("is_complete", False):
                m_i = m_n - 1
                data_by_year[yr_k]["pos_val"][m_i] = None
                data_by_year[yr_k]["pos_u"][m_i] = None
                data_by_year[yr_k]["factory_pos"][m_i] = None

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

    _project_consumption_future_months(
        data_by_year, latest_year, prev_year, latest_year_int, comp_status["latest_complete_m_nbr"], model_name, comp_status
    )
