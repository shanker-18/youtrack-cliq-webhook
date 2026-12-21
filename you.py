def _render_year_selector_control(current_year: int, next_year: int) -> html.Div:
    """Render the Current Year / Next Year segmented toggle control."""
    return html.Div(
        className="nav-segmented-control",
        children=[
            html.Nav(
                children=[
                    html.Button(
                        f"Current Year ({current_year})",
                        id="btn-val-year-current",
                        className="nav-segmented-item active",
                        n_clicks=0,
                        style={"border": "none"},
                    ),
                    html.Button(
                        f"Next Year ({next_year})",
                        id="btn-val-year-next",
                        className="nav-segmented-item",
                        n_clicks=0,
                        style={"border": "none"},
                    ),
                ],
            ),
        ],
    )
