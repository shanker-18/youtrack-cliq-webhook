    if plan_year_override is None and latest_year == curr_kv_yr_str:
        curr_kv_m = KenvueCalendar.get_date_info(date.today()).kv_month_num
        curr_month_val = data_by_year[latest_year]["gts_val"][curr_kv_m - 1]
        if curr_month_val is None:
            latest_comp_m_nbr = min(latest_comp_m_nbr, max(0, curr_kv_m - 1))
