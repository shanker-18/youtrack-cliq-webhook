SELECT mm.model_name, mhf.*
FROM public.model_hierarchy_filters_config mhf
JOIN public.master_models mm ON mhf.model_id = mm.model_id
WHERE mm.model_name = 'Aveeno Body Wash'
LIMIT 20;
