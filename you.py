    pos_base, pos_plan_actual = fetched["pos"]
    drivers = fetched["drivers"]
    # Next Year mode: fill incomplete base months with current year plan POS
    if plan_year_override is not None and any(v is None for v in pos_base):
        try:
            current_matrix = compute_consumption_summary_matrix(models)
            current_plan_pos = current_matrix.get("pos_plan", [None] * 12)
            for i in range(12):
                if pos_base[i] is None and current_plan_pos[i] is not None:
                    pos_base[i] = current_plan_pos[i]
        except Exception:
            pass
