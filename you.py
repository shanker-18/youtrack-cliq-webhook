def fetch_monthly_gts_actuals(
    rules: list[dict[str, str]], base_year: int, plan_year: Optional[int] = None
) -> tuple[list[Optional[float]], list[Optional[float]]]:
    if not rules:
        return [None] * 12, [None] * 12

    max_req_year = max(base_year, plan_year) if plan_year is not None else base_year
    rows = fetch_gts_monthly_actuals_by_rules(
        rules,
        "summary",
        min_year=min(2022, base_year),
        max_year=max_req_year,
        conn_getter=get_actuals_snowflake_connection,
        raise_on_error=False,
    )
    if not rows:
        return [None] * 12, [None] * 12
    gts_base, gts_plan_actual = _aggregate_snowflake_gts_months(rows, base_year, plan_year)
    logger.info("GTS_DEBUG: plan_year=%s, raw_rows=%d, plan_actual=%s", plan_year, len(rows), gts_plan_actual)
    return gts_base, gts_plan_actual
