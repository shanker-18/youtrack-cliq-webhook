    # Inventory: sum of inventory-category BBs (plan year) - (base year)
    _COC_INV_BBS = ["Distribution", "Innovation", "Trade", "Club", "Other"]
    inv_plan_m = [0.0] * 12
    inv_base_m = [0.0] * 12
    for bb in _COC_INV_BBS:
        p_v = drivers.get(bb, [None] * 12)
        b_v = base_year_drivers.get(bb, [None] * 12)
        for i in range(12):
            if p_v[i] is not None:
                inv_plan_m[i] += p_v[i]
            if b_v[i] is not None:
                inv_base_m[i] += b_v[i]
    coc_inventory_vals = [round(inv_plan_m[i] - inv_base_m[i], 4) for i in range(12)]
