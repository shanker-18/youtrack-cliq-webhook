SELECT 
    sbb.section AS category,
    sbb.name AS driver,
    EXTRACT(MONTH FROM spv.period_month)::int AS month_num,
    SUM(CASE WHEN UPPER(COALESCE(pc.snapshot_type, '')) != 'BP' THEN spv.value_in_thousands END) / 1000.0 AS current_millions,
    SUM(CASE WHEN UPPER(COALESCE(pc.snapshot_type, '')) = 'BP' THEN spv.value_in_thousands END) / 1000.0 AS bp_millions,
    (
        COALESCE(SUM(CASE WHEN UPPER(COALESCE(pc.snapshot_type, '')) != 'BP' THEN spv.value_in_thousands END), 0)
      - COALESCE(SUM(CASE WHEN UPPER(COALESCE(pc.snapshot_type, '')) = 'BP' THEN spv.value_in_thousands END), 0)
    ) / 1000.0 AS variance_millions
FROM public.shipment_planning_rows spr
JOIN public.shipment_building_blocks sbb ON spr.building_block_id = sbb.block_id
JOIN public.shipment_planning_values spv ON spr.row_id = spv.row_id
JOIN public.master_models mm ON spr.model_id = mm.model_id
JOIN public.shipment_snapshots ss ON spr.snapshot_id = ss.snapshot_id
JOIN public.planning_cycles pc ON ss.cycle_id = pc.cycle_id
WHERE mm.model_name = 'Children''s Tylenol'
  AND spr.is_deleted = FALSE
  AND sbb.is_active = TRUE
  AND spv.period_month >= '2027-01-01'
  AND spv.period_month < '2028-01-01'
  AND (pc.is_active = TRUE OR UPPER(COALESCE(pc.snapshot_type, '')) = 'BP')
GROUP BY sbb.section, sbb.name, month_num
HAVING ABS(
    COALESCE(SUM(CASE WHEN UPPER(COALESCE(pc.snapshot_type, '')) != 'BP' THEN spv.value_in_thousands END), 0)
  - COALESCE(SUM(CASE WHEN UPPER(COALESCE(pc.snapshot_type, '')) = 'BP' THEN spv.value_in_thousands END), 0)
) > 0.001
ORDER BY sbb.section, sbb.name, month_num;
