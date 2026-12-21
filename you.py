SELECT 
    kv_month_num,
    SUM(gts_amt) AS gts_amt,
    SUM(gts_qty) AS gts_qty
FROM snowflake_mirror.sf_gts_monthly_actuals
WHERE kv_year = 2026
  AND hierarchy_key IN (
      SELECT mhf.hierarchy_key
      FROM public.model_hierarchy_fil AS mhf
      JOIN public.master_models mm ON mhf.model_id = mm.model_id
      WHERE mm.model_name = 'Aveeno Body Wash'
  )
GROUP BY kv_month_num
ORDER BY kv_month_num;
