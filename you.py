def _render_year_selector_control(current_year: int, next_year: int) -> html.Div:
    """Render the Current Year / Next Year segmented control for the horizon bar."""
    return html.Div(
        className="d-flex align-items-center gap-1",
        style={"marginLeft": "auto"},
        children=[
            html.Nav(
                className="nav-segmented-control",
                children=[
                    html.Button(
                        f"Current Year ({current_year})",
                        id="btn-var-year-current",
                        className="nav-segmented-item active",
                        n_clicks=0,
                        style={"border": "none"},
                    ),
                    html.Button(
                        f"Next Year ({next_year})",
                        id="btn-var-year-next",
                        className="nav-segmented-item",
                        n_clicks=0,
                        style={"border": "none"},
                    ),
                ],
            ),
        ],
    )
