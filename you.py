def fetch_monthly_gts_actuals(
    rules, base_year, plan_year=None
):
    # ... existing code ...
    if not rows:
        return [None] * 12, [None] * 12
    gts_base, gts_plan_actual = _aggregate_snowflake_gts_months(rows, base_year, plan_year)
    logger.info("GTS_DEBUG: plan_year=%s, raw_rows=%d, plan_actual=%s", plan_year, len(rows), gts_plan_actual)
    return gts_base, gts_plan_actual
