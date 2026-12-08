    inv_vals = data.get("inventory_vals", [None] * 12)
    if any(v is not None for v in inv_vals):
        tbody_rows.append(html.Tr([
            html.Td("", className="sum-category-label"),
            html.Td("Inventory", className=CLASS_ROW_YEAR_LABEL),
            *build_data_cells(inv_vals, data.get("totals_inventory", {}), max_pos, max_neg_mag, decimals=2)
        ], className="sum-row-active"))
