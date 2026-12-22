SELECT 
    mm.model_name,
    mpi.month_num,
    mpi.price_index
FROM public.model_price_index mpi
JOIN public.master_models mm ON mpi.model_id = mm.model_id
WHERE mpi.is_active = TRUE
  AND UPPER(TRIM(mm.model_name)) = 'CHILDREN''S TYLENOL'
ORDER BY mpi.month_num;
