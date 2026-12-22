# ─── 7. Year Selector Toggle (Current Year / Next Year) ─────────────────────

@callback(
    Output("filter-val-year", "data"),
    Output("val-fiscal-badge", "children"),
    Input("btn-val-year-current", "n_clicks"),
    Input("btn-val-year-next", "n_clicks"),
    prevent_initial_call=True,
)
def handle_val_year_toggle(n_current, n_next):
    """Toggle between Current Year and Next Year in Validation Dashboard."""
    curr_kv = KenvueCalendar.get_date_info(date.today())
    trig = callback_context.triggered_id
    if trig == "btn-val-year-next":
        badge_text = f"Fiscal: {curr_kv.kv_month_abbr} {curr_kv.kv_year + 1}"
        return "next", badge_text
    badge_text = f"Fiscal: {curr_kv.kv_month_abbr} {curr_kv.kv_year}"
    return "current", badge_text


clientside_callback(
    """
    function(n_current, n_next) {
        var ctx = window.dash_clientside.callback_context;
        if (!ctx || !ctx.triggered || ctx.triggered.length === 0) {
            return [window.dash_clientside.no_update, window.dash_clientside.no_update];
        }
        var trig = ctx.triggered[0].prop_id.split(".")[0];
        if (trig === "btn-val-year-next") {
            return ["nav-segmented-item", "nav-segmented-item active"];
        }
        return ["nav-segmented-item active", "nav-segmented-item"];
    }
    """,
    Output("btn-val-year-current", "className"),
    Output("btn-val-year-next", "className"),
    Input("btn-val-year-current", "n_clicks"),
    Input("btn-val-year-next", "n_clicks"),
    prevent_initial_call=True,
)
