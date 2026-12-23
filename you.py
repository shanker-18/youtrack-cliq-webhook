SELECT * FROM consumption_snapshots 
WHERE cycle_id = (SELECT cycle_id FROM planning_cycles 
                  WHERE snapshot_type = 'BP' AND planning_year_start = 2027);
