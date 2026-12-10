def compute_shipment_summary_matrix(
    models: str | list[str],
    cons_data: Optional[Dict[str, Any]] = None,
    skip_snowflake: bool = False,
    plan_year_override: Optional[int] = None,
) -> Dict[str, Any]:
    base_year, plan_year = get_active_years()
    if plan_year_override is not None:
        plan_year = plan_year_override
        base_year = plan_year - 1
