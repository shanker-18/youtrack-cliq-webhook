SELECT model_name 
FROM public.master_models 
WHERE UPPER(model_name) LIKE '%AVEENO%BODY%WASH%' 
  AND is_active = TRUE;
