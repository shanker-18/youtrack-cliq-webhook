    inv_vals = data.get("coc_inventory_vals", [None] * 12)
    if any(v is not None for v in inv_vals):
        for row in tbody_rows:
            if hasattr(row, 'children') and isinstance(row.children, list):
                first_cell = row.children[0]
                if hasattr(first_cell, 'children') and first_cell.children == "Other":
                    first_cell.rowSpan = (first_cell.rowSpan or 1) + 1
                    break
        tbody_rows.append(html.Tr([
            html.Td("Inventory", className="sum-driver-label"),
            *build_coc_data_cells(inv_vals, data.get("totals_coc_inventory", {}), max_pos, max_neg_mag, is_driver=True, decimals=2)
        ], className="sum-row-group-bottom"))
