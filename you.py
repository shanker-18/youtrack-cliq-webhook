    rounded_m = [
        r for r in (round_half_up(v / 1_000_000.0, 1) for v in arr_slice if v is not None)
        if r is not None
    ]
    if not rounded_m:
        return None
    return (round_half_up(sum(rounded_m), 1) or 0.0) * 1_000_000.0
