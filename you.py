SELECT column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'snowflake_mirror'
  AND table_name = 'sf_gts_monthly_actuals'
ORDER BY ordinal_position;
