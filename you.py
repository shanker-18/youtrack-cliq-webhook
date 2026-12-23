-- 1. Check if any BP exists in QA
SELECT cycle_id, planning_year_start, snapshot_type, cycle_month
FROM planning_cycles WHERE snapshot_type = 'BP'
ORDER BY planning_year_start DESC;

-- 2. Check September 2026 CURRENT (source for BP 2027)
SELECT cycle_id, planning_year_start, snapshot_type, cycle_month
FROM planning_cycles 
WHERE planning_year_start = 2026 AND snapshot_type = 'CURRENT' AND cycle_month = 9;

-- 3. If September exists, get its snapshot IDs
SELECT 'CONSUMPTION' AS domain, snapshot_id, status 
FROM consumption_snapshots WHERE cycle_id = (
    SELECT cycle_id FROM planning_cycles 
    WHERE planning_year_start = 2026 AND snapshot_type = 'CURRENT' AND cycle_month = 9
)
UNION ALL
SELECT 'SHIPMENT' AS domain, snapshot_id, status 
FROM shipment_snapshots WHERE cycle_id = (
    SELECT cycle_id FROM planning_cycles 
    WHERE planning_year_start = 2026 AND snapshot_type = 'CURRENT' AND cycle_month = 9
);
