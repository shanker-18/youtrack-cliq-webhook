SELECT 
    pc.cycle_id,
    pc.planning_year_start,
    pc.snapshot_type,
    pc.cycle_month,
    cs.snapshot_id AS cons_snapshot,
    cs.status AS cons_status,
    ss.snapshot_id AS ship_snapshot,
    ss.status AS ship_status
FROM planning_cycles pc
LEFT JOIN consumption_snapshots cs ON pc.cycle_id = cs.cycle_id
LEFT JOIN shipment_snapshots ss ON pc.cycle_id = ss.cycle_id
WHERE pc.snapshot_type = 'BP'
ORDER BY pc.planning_year_start;
