@callback(
    Output("filter-sum-year", "data"),
    Output("btn-sum-year-current", "className"),
    Output("btn-sum-year-current", "style"),
    Output("btn-sum-year-next", "className"),
    Output("btn-sum-year-next", "style"),
    Input("btn-sum-year-current", "n_clicks"),
    Input("btn-sum-year-next", "n_clicks"),
    prevent_initial_call=True,
)
def handle_sum_year_toggle(n_current, n_next):
    """Toggle between current year and next year plan data."""
    trig = callback_context.triggered[0]["prop_id"].split(".")[0] if callback_context.triggered else ""
    is_next = (trig == "btn-sum-year-next")
    active_style = {
        "fontSize": "11px", "padding": "2px 12px", "borderRadius": "4px",
        "fontWeight": "600", "backgroundColor": "#019881", "borderColor": "#019881",
    }
    inactive_style = {
        "fontSize": "11px", "padding": "2px 12px", "borderRadius": "4px",
        "fontWeight": "500",
    }
    if is_next:
        return "next", "btn btn-sm btn-outline-secondary", inactive_style, "btn btn-sm text-white", active_style
    return "current", "btn btn-sm text-white", active_style, "btn btn-sm btn-outline-secondary", inactive_style
