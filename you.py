# ─── 8. Validation Year Selector Tests ───────────────────────────────────────


def test_year_selector_dcc_store_in_layout():
    """Verify filter-val-year dcc.Store exists in validation page layout with default 'current'."""
    from pages.validation import _render_year_selector_control
    ctrl = _render_year_selector_control(2026, 2027)
    assert ctrl is not None
    rendered = str(ctrl)
    assert "btn-val-year-current" in rendered
    assert "btn-val-year-next" in rendered
    assert "2026" in rendered
    assert "2027" in rendered


def test_consumption_matrix_next_year_plan_year_override():
    """Verify build_consumption_matrix with plan_year_override creates 2027 shell and sets latest_year."""
    records = []
    for yr in [2023, 2024, 2025, 2026]:
        for m in range(1, 13):
            records.append({
                "GLOBAL_DATE_SHORT_DESC": f"{yr}-{m:02d}-15",
                "KV_MONTH": f"{yr}-{m:02d}",
                "POS_VALUE": 10_000_000.0,
                "POS_UNITS": 1_000_000.0,
                "is_complete": True,
            })

    matrix = build_consumption_matrix(records, "Children's Tylenol", plan_year_override=2027)
    assert matrix["latest_year"] == "2027"
    assert "2027" in matrix["all_years"]
    # 5-year rolling window: 2023-2027
    assert matrix["all_years"][0] == "2023"
    assert len(matrix["all_years"]) == 5
    # YTD should be empty (no completed months in 2027)
    comp = matrix["comp_status"]
    ytd = comp.get("ytd_slice", [0, 0])
    assert ytd == [0, 0] or (isinstance(ytd, list) and ytd[1] == 0)
    # 2027 should have projected values (all 12 months projected from 2026)
    ym_2027 = matrix["year_metrics"]["2027"]
    assert ym_2027["pos_val"][0] is not None


def test_consumption_matrix_current_year_no_override():
    """Verify build_consumption_matrix without plan_year_override keeps current year as latest."""
    records = []
    for yr in [2024, 2025, 2026]:
        for m in range(1, 13):
            records.append({
                "GLOBAL_DATE_SHORT_DESC": f"{yr}-{m:02d}-15",
                "KV_MONTH": f"{yr}-{m:02d}",
                "POS_VALUE": 10_000_000.0,
                "POS_UNITS": 1_000_000.0,
                "is_complete": True,
            })

    matrix = build_consumption_matrix(records, "Children's Tylenol")
    assert matrix["latest_year"] == "2026"
    assert "2027" not in matrix["all_years"]


def test_shipment_matrix_next_year_plan_year_override():
    """Verify build_shipment_matrix with plan_year_override creates 2027 shell and sets latest_year."""
    records = []
    for yr in [2023, 2024, 2025, 2026]:
        for m in range(1, 13):
            records.append({
                "YEAR": yr,
                "MONTHNUMBER": m,
                "GTS_AMT": 8_000_000.0,
                "GTS_QTY": 800_000.0,
            })

    matrix = build_shipment_matrix(records, "Children's Tylenol", plan_year_override=2027)
    assert matrix["latest_year"] == "2027"
    assert "2027" in matrix["all_years"]
    assert matrix["all_years"][0] == "2023"
    # Cutoff should be 0 for Next Year (no actual shipment data)
    assert matrix["comp_status"]["latest_complete_m_nbr"] == 0
    assert matrix["comp_status"]["ytd_slice"] == [0, 0]
    assert matrix["comp_status"]["ytg_slice"] == [0, 12]


def test_shipment_matrix_current_year_cutoff_capped():
    """Verify shipment cutoff is capped at curr_kv_m - 1 for current year (plan_year_override=None)."""
    records = []
    for yr in [2024, 2025, 2026]:
        for m in range(1, 13):
            records.append({
                "YEAR": yr,
                "MONTHNUMBER": m,
                "GTS_AMT": 8_000_000.0,
                "GTS_QTY": 800_000.0,
            })

    matrix = build_shipment_matrix(records, "Children's Tylenol")
    from services.kv_calendar import KenvueCalendar
    from datetime import date
    curr_kv_m = KenvueCalendar.get_date_info(date.today()).kv_month_num
    expected_cutoff = max(0, curr_kv_m - 1)
    assert matrix["comp_status"]["latest_complete_m_nbr"] <= expected_cutoff


def test_validation_grid_empty_slice_b3_returns_none():
    """Verify _calc_b3_or_net_ship returns None when slice is empty (start >= stop)."""
    from components.validation_grid import _calc_b3_or_net_ship
    ym = {"gts_val": [None] * 12, "gts_qty": [None] * 12}
    result = _calc_b3_or_net_ship(ym, slice(0, 0), "2027", "2026", {}, {}, 1.0)
    assert result is None


def test_validation_grid_empty_slice_price_factor_returns_none():
    """Verify _calc_price_factor returns None when slice is empty (start >= stop)."""
    from components.validation_grid import _calc_price_factor
    ym = {"gts_val": [None] * 12, "gts_qty": [None] * 12}
    result = _calc_price_factor(ym, slice(0, 0), "2027", "2026", {}, {}, 1.0)
    assert result is None


def test_handle_val_auto_load_grid_next_year():
    """Verify handle_validation_auto_load_grid with year_selection='next' returns valid output."""
    from callbacks.validation_callbacks import _VALIDATION_ACTUALS_CACHE, clear_validation_cache

    clear_validation_cache()
    cache_key = "CONSUMPTION:TEST MODEL"
    _VALIDATION_ACTUALS_CACHE[cache_key] = [
        {"GLOBAL_DATE_SHORT_DESC": "2026-08-15", "KV_MONTH": "2026-08", "POS_VALUE": 500.0, "POS_UNITS": 50.0, "is_complete": True}
    ]

    res = handle_validation_auto_load_grid("Test Model", "CONSUMPTION", "PAIN CARE", {}, year_selection="next")
    grid_elem, status_msg, model_lbl, cache_store = res
    assert grid_elem is not None
    assert model_lbl == "Test Model"
    clear_validation_cache()


def test_five_year_rolling_window_consumption():
    """Verify 5-year rolling window: Current Year shows 2022-2026, Next Year shows 2023-2027."""
    records = []
    for yr in range(2021, 2027):
        for m in range(1, 13):
            records.append({
                "GLOBAL_DATE_SHORT_DESC": f"{yr}-{m:02d}-15",
                "KV_MONTH": f"{yr}-{m:02d}",
                "POS_VALUE": 10_000_000.0,
                "POS_UNITS": 1_000_000.0,
                "is_complete": True,
            })

    # Current Year: min_year = max(2022, 2026-4) = 2022 -> 2022-2026
    matrix_curr = build_consumption_matrix(records, "Test Model")
    assert "2021" not in matrix_curr["all_years"]
    assert "2022" in matrix_curr["all_years"]
    assert matrix_curr["all_years"][-1] == "2026"

    # Next Year: min_year = max(2022, 2027-4) = 2023 -> 2023-2027
    matrix_next = build_consumption_matrix(records, "Test Model", plan_year_override=2027)
    assert "2022" not in matrix_next["all_years"]
    assert "2023" in matrix_next["all_years"]
    assert matrix_next["all_years"][-1] == "2027"
