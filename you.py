    if plan_year_override is not None and any(v is None for v in gts_base):
        try:
            current_matrix = compute_shipment_summary_matrix(models)
            current_plan = current_matrix.get("gts_plan", [None] * 12)
            for i in range(12):
                if gts_base[i] is None and current_plan[i] is not None:
                    gts_base[i] = current_plan[i]
        except Exception:
            pass
