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


clientside_callback(
    """
    function(yearData) {
        var btnCurr = document.getElementById("btn-val-year-current");
        var btnNext = document.getElementById("btn-val-year-next");
        if (btnCurr && btnNext) {
            if (yearData === "next") {
                btnCurr.classList.remove("active");
                btnNext.classList.add("active");
            } else {
                btnCurr.classList.add("active");
                btnNext.classList.remove("active");
            }
        }
        return window.dash_clientside.no_update;
    }
    """,
    Output("filter-val-year", "data", allow_duplicate=True),
    Input("filter-val-year", "data"),
    prevent_initial_call=True,
)
