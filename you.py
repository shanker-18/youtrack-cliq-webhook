SELECT DISTINCT b2_subbrand, c5_subcategory
FROM snowflake_mirror.sf_gts_monthly_actuals
WHERE UPPER(b1_brand) = 'AVEENO'
  AND (UPPER(b2_subbrand) LIKE '%BODY%WASH%'
       OR UPPER(c5_subcategory) LIKE '%BODY%WASH%'
       OR UPPER(c5_subcategory) LIKE '%CLEANSER%'
       OR UPPER(c5_subcategory) LIKE '%WASH%');
