SELECT
    mm.model_name,
    g.code AS c1_business_segment,
    shm.business_subsegment AS c2_business_subsegment,
    shm.need_state AS c3_need_state,
    shm.category AS c4_category,
    shm.subcategory AS c5_subcategory,
    shm.brand_name AS b1_brand,
    shm.sub_brand_name AS b2_subbrand
FROM public.shipment_hierarchy_mapping shm
INNER JOIN public.master_models mm ON shm.model_id = mm.model_id
INNER JOIN public.gbus g ON shm.gbu_id = g.gbu_id
WHERE mm.model_name ILIKE '%AVEENO%BODY%WASH%'
  AND shm.is_active = TRUE
ORDER BY shm.need_state, shm.category, shm.subcategory, shm.brand_name, shm.sub_brand_name;
