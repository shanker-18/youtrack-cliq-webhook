def _load_or_compute_variance_matrix(
    cache_key: str, mode: str, domain: str, clean_models: list[str],
    plan_year_override: Optional[int] = None,
) -> dict:
    """Return cached Variance matrix or compute and store a fresh copy."""
    if _is_var_cache_valid(cache_key):
        return _VAR_CACHE[cache_key]
    t0 = time.monotonic()
    matrix_data = (
        compute_shipment_variance_matrix(clean_models, comparison_mode=mode, plan_year_override=plan_year_override)
        if domain == "shipment"
        else compute_consumption_variance_matrix(clean_models, comparison_mode=mode, plan_year_override=plan_year_override)
    )
