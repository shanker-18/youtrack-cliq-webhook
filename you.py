BEGIN;

-- Step 1: Create BP 2027 planning cycle
INSERT INTO planning_cycles (planning_year_start, snapshot_type, cycle_month, is_active)
VALUES (2027, 'BP', NULL, true);

-- Step 2: Consumption snapshot for BP 2027 (sourced from CURRENT cycle snapshot 1)
INSERT INTO consumption_snapshots (cycle_id, status, source_snapshot_id)
VALUES (
    (SELECT cycle_id FROM planning_cycles 
     WHERE snapshot_type = 'BP' AND planning_year_start = 2027),
    'OPEN',
    1
);

-- Step 3: Shipment snapshot for BP 2027 (sourced from CURRENT cycle snapshot 1)
INSERT INTO shipment_snapshots (cycle_id, status, source_snapshot_id)
VALUES (
    (SELECT cycle_id FROM planning_cycles 
     WHERE snapshot_type = 'BP' AND planning_year_start = 2027),
    'OPEN',
    1
);

COMMIT;
