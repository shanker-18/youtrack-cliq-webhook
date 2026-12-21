SELECT DISTINCT hierarchy_key
FROM snowflake_mirror.sf_gts_monthly_actuals
WHERE UPPER(b1_brand) = 'AVEENO'
LIMIT 20;
