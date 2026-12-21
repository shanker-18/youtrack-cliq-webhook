SELECT mm.model_name, mhm.hierarchy_key
FROM public.master_models mm
JOIN public.model_hierarchy_mapping mhm ON mm.model_id = mhm.model_id
WHERE mm.model_name = 'Aveeno Body Wash'
LIMIT 10;
