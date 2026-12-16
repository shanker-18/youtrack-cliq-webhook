def compute_shipment_variance_matrix(
    models: str | List[str], comparison_mode: str = "IBP",
    plan_year_override: Optional[int] = None,
) -> Dict[str, Any]:
    """Computes Shipment Variance Matrix for IBP (Current - Prior) or BP (Current - Annual BP)."""
    mode = (comparison_mode or "IBP").upper()
    base_year, plan_year = get_active_years()
    if plan_year_override is not None:
        plan_year = plan_year_override
        base_year = plan_year - 1
