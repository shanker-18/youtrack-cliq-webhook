def test_handle_val_auto_load_grid_next_year():
    """Verify handle_validation_auto_load_grid with year_selection='next' returns valid output."""
    from callbacks.validation_callbacks import _VALIDATION_ACTUALS_CACHE, clear_validation_cache
    from services.kv_calendar import KenvueCalendar
    from datetime import date

    clear_validation_cache()
    kv_mo_id = KenvueCalendar.get_date_info(date.today()).kv_mo_id
    cache_key = f"{kv_mo_id}:CONSUMPTION:next:TEST MODEL"
    _VALIDATION_ACTUALS_CACHE[cache_key] = [
        {"GLOBAL_DATE_SHORT_DESC": "2026-08-15", "KV_MONTH": "2026-08", "POS_VALUE": 500.0, "POS_UNITS": 50.0, "is_complete": True}
    ]

    res = handle_validation_auto_load_grid("Test Model", "CONSUMPTION", "PAIN CARE", "next")
    grid_elem, status_msg, model_lbl, cache_store = res
    assert grid_elem is not None
    assert model_lbl == "Test Model"
    clear_validation_cache()
