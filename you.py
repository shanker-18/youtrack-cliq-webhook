-- Check existing BP cycles
SELECT cycle_id, planning_year_start, snapshot_type, cycle_month, is_active
FROM planning_cycles 
WHERE snapshot_type = 'BP'
ORDER BY planning_year_start DESC;

-- Check if September 2027 CURRENT exists (source for BP 2028)
SELECT cycle_id, planning_year_start, snapshot_type, cycle_month
FROM planning_cycles 
WHERE planning_year_start = 2027 AND snapshot_type = 'CURRENT' AND cycle_month = 9;

-- Check if September 2026 CURRENT exists (source for BP 2027)
SELECT cycle_id, planning_year_start, snapshot_type, cycle_month
FROM planning_cycles 
WHERE planning_year_start = 2026 AND snapshot_type = 'CURRENT' AND cycle_month = 9;
