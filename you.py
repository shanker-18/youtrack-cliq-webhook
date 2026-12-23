SELECT cs.status AS cons_status, ss.status AS ship_status
FROM planning_cycles c
LEFT JOIN consumption_snapshots cs ON cs.cycle_id = c.cycle_id
LEFT JOIN shipment_snapshots ss ON ss.cycle_id = c.cycle_id
WHERE c.snapshot_type = 'BP' AND c.planning_year_start = 2027;
