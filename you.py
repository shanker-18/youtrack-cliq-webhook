def load_coc_shipment_inventory(
    models: str | list[str], plan_year: int, price_factors: dict[int, float]
) -> list[Optional[float]]:
    """CoC Inventory = Sum(current cycle shipment inventory BBs) - Sum(prior cycle) * Price."""
    model_list = _normalize_models(models)
    if not model_list:
        return [None] * 12
    snap_info = get_cycle_snapshot_ids(plan_year)
    _, spr_curr = _build_cycle_filter_clauses(
        False, snap_info.curr_cs_id, snap_info.prior_cs_id, snap_info.curr_ss_id, snap_info.prior_ss_id)
    _, spr_prior = _build_cycle_filter_clauses(
        True, snap_info.curr_cs_id, snap_info.prior_cs_id, snap_info.curr_ss_id, snap_info.prior_ss_id)
    year_start = datetime.date(plan_year, 1, 1)
    year_end = datetime.date(plan_year + 1, 1, 1)

    def _fetch(spr_filter: str) -> dict[int, float]:
        sql = f"""
        SELECT EXTRACT(MONTH FROM spv.period_month)::int AS month_num,
               ROUND(SUM(spv.value_in_thousands)/1000.0, 4) AS val
        FROM public.shipment_planning_rows spr
        JOIN public.shipment_building_blocks sbb ON spr.building_block_id = sbb.block_id
        JOIN public.shipment_planning_values spv ON spr.row_id = spv.row_id
        JOIN public.master_models mm ON spr.model_id = mm.model_id
        WHERE mm.model_name = ANY(%s)
          AND spr.is_deleted = FALSE AND sbb.is_active = TRUE AND mm.is_active = TRUE
          AND UPPER(sbb.section) = 'INVENTORY'
          AND spv.period_month >= %s AND spv.period_month < %s
          {spr_filter}
        GROUP BY month_num
        HAVING ABS(SUM(spv.value_in_thousands)) > 1e-9;
        """
        out: dict[int, float] = {}
        try:
            with get_db_cursor(commit=False) as cur:
                cur.execute(sql, (model_list, year_start, year_end))
                for r in cur.fetchall():
                    out[int(r["month_num"])] = float(r["val"])
        except Exception as e:
            logger.warning("CoC shipment inventory fetch: %s", e)
        return out

    curr = _fetch(spr_curr)
    prior = _fetch(spr_prior)
    result: list[Optional[float]] = [None] * 12
    for m in range(1, 13):
        if m not in curr and m not in prior:
            continue
        c, p = curr.get(m, 0.0), prior.get(m, 0.0)
        if abs(c) < 1e-9 and abs(p) < 1e-9:
            continue
        result[m - 1] = round((c - p) * price_factors.get(m, 1.0), 4)
    return result
