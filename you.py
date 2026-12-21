SELECT 
    kv_year,
    kv_month_num,
    SUM(gts_amt) AS gts_amt,
    SUM(gts_qty) AS gts_qty
FROM snowflake_mirror.sf_gts_monthly_actuals
WHERE kv_year = 2026
  AND b2_subbrand = 'Aveeno Body Wash'
GROUP BY kv_year, kv_month_num
ORDER BY kv_month_num;
