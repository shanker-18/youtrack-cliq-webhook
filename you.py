SELECT 
    kv_month_num,
    SUM(gts_amt) AS gts_amt,
    SUM(gts_qty) AS gts_qty
FROM snowflake_mirror.sf_gts_monthly_actuals gts
WHERE kv_year = 2026
  AND hierarchy_key IN (
      SELECT shm.hierarchy_key
      FROM public.shipment_hierarchy_mapping shm
      JOIN public.master_models mm ON shm.model_id = mm.model_id
      WHERE mm.model_name = 'Aveeno Body Wash'
        AND shm.is_active = TRUE
  )
GROUP BY kv_month_num
ORDER BY kv_month_num;
