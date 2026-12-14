        if plan_year_override and domain in ("consumption", "shipment", "gts"):
            if domain == "consumption":
                curr_matrix = compute_consumption_summary_matrix(clean_models)
                logger.info("DEBUG FALLBACK DEC: %s", curr_matrix.get("pos_plan", [None]*12)[11])
