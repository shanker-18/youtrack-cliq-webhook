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
