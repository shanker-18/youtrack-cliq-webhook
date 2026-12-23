SELECT cycle_id, planning_year_start, snapshot_type, cycle_month, is_active
FROM planning_cycles
ORDER BY cycle_id DESC
LIMIT 10;
