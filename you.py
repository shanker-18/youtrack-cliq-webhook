    domain_ribbon = f"{domain.upper()} VARIANCE ({mode})"
    if model is None or squad_name is None:
        return no_update, no_update, domain_ribbon, no_update, no_update, no_update
    has_trig, trig_id = read_callback_trigger_state(callback_context, (MissingCallbackContextException, Exception))
    if should_defer_initial_dashboard_load(
        cache_store, _resolve_clean_models(model), session_model, session_ad, current_ad, has_trig, trig_id
    ):
        return no_update, no_update, domain_ribbon, no_update, no_update, no_update
    fiscal_tag, fiscal_badge = _get_var_fiscal_context()
    if plan_year_override is not None:
        fiscal_badge = f"Fiscal: Plan Year {plan_year_override}"
