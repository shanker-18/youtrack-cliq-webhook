    _today_info = map_date_to_kv_calendar(date.today().isoformat())
    kv_mo_id = _today_info["kv_mo_id"]
    cache_key = f"{kv_mo_id}:CONSUMPTION:current:TEST MODEL"
