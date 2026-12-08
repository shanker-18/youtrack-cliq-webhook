    # Inventory (Build/Bleed YoY) using RAW Snowflake data only
    pos_plan_actual_raw = cons_data.get("pos_plan_actual", [None] * 12) if cons_data else [None] * 12
    pos_base_raw = cons_data.get("pos_base", [None] * 12) if cons_data else [None] * 12
    inventory_vals = [None] * 12
    for i in range(12):
        gp = gts_plan_actual[i]
        gb = gts_base[i]
        pp = pos_plan_actual_raw[i]
        pb = pos_base_raw[i]
        if gp is not None and gb is not None and pp is not None and pb is not None:
            pi = price_indices.get(i + 1, 1.0)
            bb_plan = gp - (pp * pi)
            bb_base = gb - (pb * pi)
            inventory_vals[i] = round(bb_plan - bb_base, 4)
