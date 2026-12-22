    from services.kv_calendar import KenvueCalendar
    from datetime import date
    kv_mo_id = KenvueCalendar.get_date_info(date.today()).kv_mo_id
    cache_key = f"{kv_mo_id}:CONSUMPTION:current:ADULT MOTRIN,CHILDREN'S MOTRIN"
