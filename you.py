BEGIN;

-- Step 1: Create BP 2028 planning cycle
INSERT INTO planning_cycles (planning_year_start, snapshot_type, cycle_month, is_active)
VALUES (2028, 'BP', NULL, true);

-- Step 2: Create consumption snapshot for BP 2028 (sourced from BP 2027)
INSERT INTO consumption_snapshots (cycle_id, status, source_snapshot_id)
VALUES (
    (SELECT cycle_id FROM planning_cycles 
     WHERE snapshot_type = 'BP' AND planning_year_start = 2028),
    'LOCKED',
    (SELECT snapshot_id FROM consumption_snapshots WHERE cycle_id = 12)
);

-- Step 3: Create shipment snapshot for BP 2028 (sourced from BP 2027)
INSERT INTO shipment_snapshots (cycle_id, status, source_snapshot_id)
VALUES (
    (SELECT cycle_id FROM planning_cycles 
     WHERE snapshot_type = 'BP' AND planning_year_start = 2028),
    'LOCKED',
    (SELECT snapshot_id FROM shipment_snapshots WHERE cycle_id = 12)
);

COMMIT;
