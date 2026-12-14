    if plan_year_override is not None:
        try:
            current_matrix = current_year_matrix or compute_consumption_summary_matrix(models)
            current_plan_pos = current_matrix.get("pos_plan", [None] * 12)
            try:
                d_info = KenvueCalendar.get_date_info(datetime.date.today())
                current_fiscal_month = d_info.kv_month_num
            except Exception:
                current_fiscal_month = datetime.date.today().month
            for i in range(12):
                month_num = i + 1
                if current_plan_pos[i] is not None:
                    if pos_base[i] is None or month_num >= current_fiscal_month:
                        pos_base[i] = current_plan_pos[i]
        except Exception:
            pass
