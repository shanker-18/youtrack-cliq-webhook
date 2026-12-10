def _compute_summary_matrix_for_domain(
    domain: str,
    clean_models: list,
    cache_key: Optional[str] = None,
    skip_snowflake: bool = False,
    plan_year_override: Optional[int] = None,
) -> dict:
    """Dispatches matrix calculation to the appropriate domain engine."""
    if skip_snowflake and domain in ("consumption", "shipment", "gts"):
        if domain == "consumption":
            return compute_consumption_summary_matrix(clean_models, skip_snowflake=True, plan_year_override=plan_year_override)
        if domain == "shipment":
            return compute_shipment_summary_matrix(clean_models, skip_snowflake=True, plan_year_override=plan_year_override)
        return compute_gts_summary_matrix(clean_models, skip_snowflake=True, plan_year_override=plan_year_override)

    if domain in ("shipment", "gts") and cache_key:
        cons_data = _find_cached_consumption_matrix(cache_key)
        if cons_data is not None:
            fn = compute_shipment_summary_matrix if domain == "shipment" else compute_gts_summary_matrix
            return fn(clean_models, cons_data=cons_data, plan_year_override=plan_year_override)
    dispatch = {
        "consumption": lambda m: compute_consumption_summary_matrix(m, plan_year_override=plan_year_override),
        "shipment": lambda m: compute_shipment_summary_matrix(m, plan_year_override=plan_year_override),
        "gts": lambda m: compute_gts_summary_matrix(m, plan_year_override=plan_year_override),
        "gtscoc": lambda m: compute_gtscoc_summary_matrix(m, plan_year_override=plan_year_override),
    }
    func = dispatch.get(domain, lambda m: compute_consumption_summary_matrix(m, plan_year_override=plan_year_override))
    return func(clean_models)
