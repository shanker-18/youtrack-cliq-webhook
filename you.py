@db_required
def test_validation_two_tier_caching_and_live_postgres_sync():
    """Verify raw Snowflake actuals are cached while matrix calculation runs dynamically."""
    from callbacks.validation_callbacks import (
        _VALIDATION_ACTUALS_CACHE,
        clear_validation_cache,
        handle_validation_auto_load_grid,
    )
    from services.kv_calendar import KenvueCalendar
    from datetime import date
    kv_mo_id = KenvueCalendar.get_date_info(date.today()).kv_mo_id

    clear_validation_cache()
    assert len(_VALIDATION_ACTUALS_CACHE) == 0

    cache_key = f"{kv_mo_id}:CONSUMPTION:current:TEST MODEL"
    _VALIDATION_ACTUALS_CACHE[cache_key] = [
        {"GLOBAL_DATE_SHORT_DESC": "2026-08-15", "KV_MONTH": "2026-08", "POS_VALUE": 500.0, "POS_UNITS": 50.0}
    ]

    res = handle_validation_auto_load_grid("Test Model", "CONSUMPTION", "PAIN CARE", "current")
    grid_elem, status_msg, model_lbl, cache_store = res
    assert "POS $, Factory POS $, and POS U are in Millions." in status_msg
    assert cache_store.get("cached") is True
    assert model_lbl == "Test Model"

    # Also verify Shipment status info text
    cache_key_ship = f"{kv_mo_id}:SHIPMENT:current:TEST MODEL"
    _VALIDATION_ACTUALS_CACHE[cache_key_ship] = [
        {"YEAR": 2026, "MONTHNUMBER": 8, "GTS_AMT": 5000000.0, "GTS_QTY": 500000.0}
    ]
    res_ship = handle_validation_auto_load_grid("Test Model", "SHIPMENT", "PAIN CARE", "current")
    _, status_msg_ship, _, _ = res_ship
    assert "GTS $, GTS U, and Build/Bleed $ are in millions." in status_msg_ship

    clear_validation_cache()
    assert len(_VALIDATION_ACTUALS_CACHE) == 0
