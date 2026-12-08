    # Inventory (Build/Bleed YoY): raw Snowflake for closed months, computed for forecast
    pos_plan_actual_raw = cons_data.get("pos_plan_actual", [None] * 12) if cons_data else [None] * 12
    pos_base_raw = cons_data.get("pos_base", [None] * 12) if cons_data else [None] * 12
    inventory_vals = [None] * 12
    for i in range(12):
        pi = price_indices.get(i + 1, 1.0)
        if gts_plan_actual[i] is not None and pos_plan_actual_raw[i] is not None:
            bb_plan = gts_plan_actual[i] - (pos_plan_actual_raw[i] * pi)
        else:
            bb_plan = gts_plan[i] - factory_pos[i]
        gb = gts_base[i]
        pb = pos_base_raw[i]
        if gb is None:
            continue
        bb_base = gb - ((pb or 0.0) * pi)
        inventory_vals[i] = round(bb_plan - bb_base, 4)
