    if plan_year_override is not None:
        try:
            current_matrix = current_year_matrix or compute_shipment_summary_matrix(models)
            current_plan_gts = current_matrix.get("gts_plan", [None] * 12)
            current_factory_pos = current_matrix.get("factory_pos", [None] * 12)
            try:
                d_info = KenvueCalendar.get_date_info(datetime.date.today())
                current_fiscal_month = d_info.kv_month_num
            except Exception:
                current_fiscal_month = datetime.date.today().month
            for i in range(12):
                month_num = i + 1
                if month_num >= current_fiscal_month:
                    fallback = current_factory_pos[i] if current_factory_pos[i] is not None else current_plan_gts[i]
                else:
                    fallback = current_plan_gts[i]
                if fallback is not None:
                    if gts_base[i] is None or month_num >= current_fiscal_month:
                        gts_base[i] = fallback
        except Exception:
            pass
