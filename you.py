# ─── Year Selector & Next Year Fallback Tests ────────────────────────────────


def test_handle_sum_year_toggle():
    """Verify year toggle callback returns correct store value and CSS classes."""
    from callbacks.summary_callbacks import handle_sum_year_toggle
    with patch("callbacks.summary_callbacks.callback_context") as mock_ctx:
        mock_ctx.triggered = [{"prop_id": "btn-sum-year-next.n_clicks"}]
        store, cls_curr, stl_curr, cls_next, stl_next = handle_sum_year_toggle(0, 1)
        assert store == "next"
        assert "active" not in cls_curr
        assert "active" in cls_next
        assert stl_curr == {"border": "none"}
        assert stl_next == {"border": "none"}

        mock_ctx.triggered = [{"prop_id": "btn-sum-year-current.n_clicks"}]
        store2, cls_curr2, _, cls_next2, _ = handle_sum_year_toggle(1, 0)
        assert store2 == "current"
        assert "active" in cls_curr2
        assert "active" not in cls_next2


@patch("services.summary_calculations.get_active_years", return_value=(2025, 2026))
@patch("services.summary_calculations.load_consumption_model_rules")
@patch("services.summary_calculations.fetch_snowflake_monthly_pos")
@patch("services.summary_calculations.load_live_consumption_building_blocks")
def test_compute_consumption_next_year_with_current_year_matrix(mock_bb, mock_pos, mock_rules, mock_years):
    """Verify Next Year computation uses current_year_matrix for incomplete base months."""
    mock_rules.return_value = [{"model_name": "TEST"}]
    mock_pos.return_value = (
        [100.0] * 11 + [None],
        [None] * 12,
    )
    mock_bb.return_value = {"Base Trend": [5.0] * 12}

    current_matrix = {"pos_plan": [110.0] * 11 + [120.0]}
    res = compute_consumption_summary_matrix(
        ["TEST"],
        plan_year_override=2027,
        current_year_matrix=current_matrix,
    )
    assert res["plan_year"] == 2027
    assert res["base_year"] == 2026
    assert res["pos_base"][11] == 120.0


@patch("callbacks.summary_callbacks.compute_consumption_summary_matrix")
def test_handle_sum_auto_load_grid_next_year(mock_compute):
    """Verify auto-load with year_selection='next' includes year tag in cache key."""
    clear_summary_cache()
    mock_compute.return_value = {
        "base_year": 2026, "plan_year": 2027, "cutoff_month": 0,
        "label_base": "2026", "label_plan": "2027",
        "pos_base": [10.0] * 12, "totals_base": {},
        "pos_plan": [11.0] * 12, "totals_plan": {},
        "yoy_pct": [10.0] * 12, "totals_yoy": {},
        "difference": [0.0] * 12, "totals_diff": {},
        "drivers": {}, "driver_totals": {},
    }
    grid, status_msg, ribbon_title, store, *_ = handle_sum_auto_load_grid(
        model=["Model 1"],
        domain="consumption",
        squad_name=["BODY CARE"],
        year_selection="next",
        cache_store={},
    )
    assert "NEXT" in str(store.get("last_loaded"))
    assert "MODEL 1" in str(store.get("last_loaded"))
