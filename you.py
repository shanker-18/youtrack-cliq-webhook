    curr_matrix = None
    if plan_year_override and domain in ("consumption", "shipment", "gts"):
        if domain == "consumption":
            curr_matrix = compute_consumption_summary_matrix(clean_models)
        elif domain == "shipment":
            curr_matrix = compute_shipment_summary_matrix(clean_models)
        else:
            curr_matrix = compute_shipment_summary_matrix(clean_models)
    elif plan_year_override and domain == "gtscoc":
        curr_matrix = compute_gtscoc_summary_matrix(clean_models)
    dispatch = {
        ...
        "gtscoc": lambda m: compute_gtscoc_summary_matrix(m, plan_year_override=plan_year_override, current_year_matrix=curr_matrix),
    }
