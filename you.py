SELECT DISTINCT b1_brand, b2_subbrand, c5_subcategory
FROM snowflake_mirror.sf_gts_monthly_actuals
WHERE UPPER(b1_brand) LIKE '%AVEENO%'
   OR UPPER(b2_subbrand) LIKE '%AVEENO%'
LIMIT 10;
