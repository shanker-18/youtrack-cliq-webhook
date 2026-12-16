    if plan_year_override is not None:
        try:
            d_info = KenvueCalendar.get_date_info(datetime.date.today())
            current_fiscal_month = d_info.kv_month_num
        except Exception:
            current_fiscal_month = datetime.date.today().month
        for i in range(12):
            month_num = i + 1
            if month_num >= current_fiscal_month and gts_base[i] is None:
                gts_base[i] = 0.0
                base_has_coc[i] = True
        logger.info("COC FIX: override=%s, fiscal=%s, dec_base=%s, dec_flag=%s",
                     plan_year_override, current_fiscal_month, gts_base[11], base_has_coc[11])
