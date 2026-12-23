def fmt_currency(
    val: Optional[float],
    decimals: int = 1,
    use_parens: bool = False,
    show_zero: bool = False,
) -> str:
    rounded = round_half_up(val, decimals)
    if rounded is None:
        return ""
    if math.isclose(rounded, 0.0, abs_tol=1e-9):
        if show_zero:
            return f"${0.0:,.{decimals}f}"
        # Non-zero value that rounds to 0.0 — show $0.0 with sign
        if val is not None and not math.isclose(float(val), 0.0, abs_tol=1e-9):
            if float(val) < 0:
                return f"(${0.0:,.{decimals}f})" if use_parens else f"-${0.0:,.{decimals}f}"
            return f"${0.0:,.{decimals}f}"
        return ""
    if rounded < 0:
        return f"(${abs(rounded):,.{decimals}f})" if use_parens else f"-${abs(rounded):,.{decimals}f}"
    return f"${rounded:,.{decimals}f}"
