    def _sum_range(st: int, en: int) -> Optional[float]:
        if st >= en:
            return None
        raw_vals = [v for v in monthly_vals[st:en] if v is not None and not (isinstance(v, float) and (math.isnan(v) or math.isinf(v)))]
        if not raw_vals:
            return None
        raw_sum = sum(raw_vals)
        if not is_coc and math.isclose(raw_sum, 0.0, abs_tol=1e-9):
            return None
        return raw_sum
