    if plan_year_override is not None:
        try:
            current_matrix = current_year_matrix or compute_gtscoc_summary_matrix(models)
            current_plan_coc = current_matrix.get("gts_plan", [None] * 12)
            try:
                d_info = KenvueCalendar.get_date_info(datetime.date.today())
                current_fiscal_month = d_info.kv_month_num
            except Exception:
                current_fiscal_month = datetime.date.today().month
            for i in range(12):
                month_num = i + 1
                if current_plan_coc[i] is not None:
                    if gts_base[i] is None or month_num >= current_fiscal_month:
                        gts_base[i] = current_plan_coc[i]
                        base_has_coc[i] = True
                elif month_num >= current_fiscal_month and gts_base[i] is None:
                    gts_base[i] = 0.0
                    base_has_coc[i] = True
        except Exception:
            pass
