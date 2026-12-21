SELECT DISTINCT b2_subbrand, c5_subcategory
FROM snowflake_mirror.sf_gts_monthly_actuals
WHERE UPPER(b1_brand) = 'AVEENO'
  AND UPPER(c5_subcategory) LIKE '%BODY%';
