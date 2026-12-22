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
