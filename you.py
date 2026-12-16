@callback(
    Output("filter-var-year", "data"),
    Output("btn-var-year-current", "className"),
    Output("btn-var-year-current", "style"),
    Output("btn-var-year-next", "className"),
    Output("btn-var-year-next", "style"),
    Input("btn-var-year-current", "n_clicks"),
    Input("btn-var-year-next", "n_clicks"),
    prevent_initial_call=True,
)
def handle_var_year_toggle(n_current, n_next):
    """Toggle between current year and next year variance data."""
    trig = callback_context.triggered[0]["prop_id"].split(".")[0] if callback_context.triggered else ""
    is_next = (trig == "btn-var-year-next")
    if is_next:
        return "next", "nav-segmented-item", {"border": "none"}, "nav-segmented-item active", {"border": "none"}
    return "current", "nav-segmented-item active", {"border": "none"}, "nav-segmented-item", {"border": "none"}
