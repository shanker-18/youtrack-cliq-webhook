SELECT c.cycle_id, c.planning_year_start, c.snapshot_type, c.is_active,
       cs.snapshot_id AS cons_snapshot_id, cs.status AS cons_status,
       ss.snapshot_id AS ship_snapshot_id, ss.status AS ship_status
FROM planning_cycles c
LEFT JOIN consumption_snapshots cs ON cs.cycle_id = c.cycle_id
LEFT JOIN shipment_snapshots ss ON ss.cycle_id = c.cycle_id
WHERE c.snapshot_type = 'BP'
ORDER BY c.planning_year_start;
