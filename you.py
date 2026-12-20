# --- 1b. Year Selector Toggle (Current Year / Next Year) -------------------
@callback(
    Output("filter-var-year", "data"),
    Output("btn-var-year-current", "className"),
    Output("btn-var-year-next", "className"),
    Input("btn-var-year-current", "n_clicks"),
    Input("btn-var-year-next", "n_clicks"),
    State("filter-var-year", "data"),
    prevent_initial_call=True,
)
def handle_var_year_toggle(n_curr, n_next, current_selection):
    trig = callback_context.triggered_id
    if trig == "btn-var-year-next":
        return "next", "nav-segmented-item", "nav-segmented-item active"
    return "current", "nav-segmented-item active", "nav-segmented-item"
