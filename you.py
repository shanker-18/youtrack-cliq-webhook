-- Check BP 2027 snapshots
SELECT 'CONSUMPTION' AS domain, snapshot_id, status 
FROM consumption_snapshots WHERE cycle_id = 12
UNION ALL
SELECT 'SHIPMENT' AS domain, snapshot_id, status 
FROM shipment_snapshots WHERE cycle_id = 12;

-- Check if BP 2027 has any planning data
SELECT 'CONSUMPTION' AS domain, COUNT(*) AS row_count
FROM consumption_planning_rows 
WHERE snapshot_id IN (SELECT snapshot_id FROM consumption_snapshots WHERE cycle_id = 12)
UNION ALL
SELECT 'SHIPMENT' AS domain, COUNT(*) AS row_count
FROM shipment_planning_rows 
WHERE snapshot_id IN (SELECT snapshot_id FROM shipment_snapshots WHERE cycle_id = 12);
