                                    # Year Selector (Right-aligned, nav-bar style)
                                    html.Div(
                                        className="nav-segmented-control",
                                        style={"marginLeft": "auto", "marginRight": "12px"},
                                        children=[
                                            html.Button(
                                                "Current Year",
                                                id="btn-sum-year-current",
                                                className="nav-segmented-item active",
                                                n_clicks=0,
                                            ),
                                            html.Button(
                                                "Next Year",
                                                id="btn-sum-year-next",
                                                className="nav-segmented-item",
                                                n_clicks=0,
                                            ),
                                        ],
                                    ),
