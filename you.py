        if has_base[i]:
            base_expected = KenvueCalendar.get_month_week_count(base_year, month_num)
            base_actual = len(base_weeks[month_num])
            if base_actual >= base_expected and base_actual > 0:
                pos_base[i] = val_base_agg[i] / 1_000_000.0
