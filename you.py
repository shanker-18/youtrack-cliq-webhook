-- Get September 2026 snapshot IDs (source for cloning)
SELECT 'CONSUMPTION' AS domain, snapshot_id, status 
FROM consumption_snapshots WHERE cycle_id = 9
UNION ALL
SELECT 'SHIPMENT' AS domain, snapshot_id, status 
FROM shipment_snapshots WHERE cycle_id = 9;
