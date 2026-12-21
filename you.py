def _detect_cutoff_month(gts_plan_actual: list, cons_cutoff: int = 0) -> int:
    """Detects active cutoff month from complete actuals, capped at previous month (current month still open)."""
    detected = 0
    for idx, v in enumerate(gts_plan_actual):
        if v is not None and not (isinstance(v, float) and math.isnan(v)):
            detected = idx + 1
        else:
            break
    if detected > 0:
        # Cap at previous month — current fiscal month is still open
        curr_fiscal_m = _resolve_current_fiscal_month()
        detected = min(detected, max(0, curr_fiscal_m - 1))
        return detected
    if cons_cutoff > 0:
        return cons_cutoff
    return 0
