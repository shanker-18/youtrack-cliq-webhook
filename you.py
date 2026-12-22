def test_validation_two_tier_caching_and_live_postgres_sync():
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
    ...
    cache_key_ship = f"{kv_mo_id}:SHIPMENT:current:TEST MODEL"
    ...
