# ─── 4b. Year Selector Toggle (Current Year / Next Year) ────────────────────
@callback(
    Output("filter-val-year", "data"),
    Input("btn-val-year-current", "n_clicks"),
    Input("btn-val-year-next", "n_clicks"),
    prevent_initial_call=True,
)
def handle_val_year_toggle(n_current, n_next):
    """Toggle between Current Year and Next Year in Validation Dashboard."""
    trig = callback_context.triggered_id
    if trig == "btn-val-year-next":
        return "next"
    return "current"
