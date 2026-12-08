    # Inventory (Build/Bleed YoY): Snowflake actuals for closed months, shipment BBs for forecast
    pos_base_raw = cons_data.get("pos_base", [None] * 12) if cons_data else [None] * 12
    ship_drivers = fetched.get("ship_bb", {})
    _INV_BBS = ["Distribution", "Innovation", "Trade", "Club", "Retailer Inventory", "Other"]
    inventory_vals = [None] * 12
    for i in range(12):
        gb = gts_base[i]
        if gb is None:
            continue
        pi = price_indices.get(i + 1, 1.0)
        pb = pos_base_raw[i]
        bb_base = gb - ((pb or 0.0) * pi)
        if gts_plan_actual[i] is not None:
            bb_plan = gts_plan_actual[i] - factory_pos[i]
        else:
            s_total = sum((ship_drivers.get(bb, [None] * 12)[i] or 0.0) for bb in _INV_BBS)
            bb_plan = bb_base + s_total
        inventory_vals[i] = round(bb_plan - bb_base, 4)
