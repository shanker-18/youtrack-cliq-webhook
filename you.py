    # Base year inventory from shipment tables
    base_inventory_vals = load_coc_shipment_inventory(models, base_year)
    base_drivers_with_inv = {**base_year_drivers, "Inventory": base_inventory_vals}
    base_total_coc, base_has_coc = _sum_monthly_building_blocks(
        base_drivers_with_inv, [*parent_driver_names, "Inventory"]
    )
    gts_base = [
        round(base_total_coc[i], 9) if base_has_coc[i] else None
        for i in range(12)
    ]
