UPDATE consumption_snapshots SET status = 'OPEN', locked_at = NULL
WHERE cycle_id = (SELECT cycle_id FROM planning_cycles 
                  WHERE snapshot_type = 'BP' AND planning_year_start = 2027);

UPDATE shipment_snapshots SET status = 'OPEN', locked_at = NULL
WHERE cycle_id = (SELECT cycle_id FROM planning_cycles 
                  WHERE snapshot_type = 'BP' AND planning_year_start = 2027);
