    # Inventory (Build/Bleed YoY): (GTS - Factory POS)[plan] - (GTS - Factory POS)[base]
    pos_base = cons_data.get("pos_base", [None] * 12) if cons_data else [None] * 12
    factory_pos_base = _compute_factory_pos(pos_base, price_indices)
    inventory_vals = [None] * 12
    for i in range(12):
        bb_plan = _safe_sub(gts_plan[i], factory_pos[i])
        bb_base = _safe_sub(gts_base[i], factory_pos_base[i])
        if bb_plan is not None and bb_base is not None:
            inventory_vals[i] = round(bb_plan - bb_base, 9)
        elif bb_plan is not None:
            inventory_vals[i] = bb_plan
        elif bb_base is not None:
            inventory_vals[i] = round(-bb_base, 9)
