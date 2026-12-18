                                            ),
                                        ],
                                    ),
                                    # Year Selector (Right-aligned)
                                    html.Div(
                                        className="nav-segmented-control",
                                        style={"marginLeft": "auto", "marginRight": "12px"},
                                        children=[
                                            html.Button(
                                                "Current Year",
                                                id="btn-var-year-current",
                                                className="nav-segmented-item active",
                                                n_clicks=0,
                                                style={"border": "none"},
                                            ),
                                            html.Button(
                                                "Next Year",
                                                id="btn-var-year-next",
                                                className="nav-segmented-item",
                                                n_clicks=0,
                                                style={"border": "none"},
                                            ),
                                        ],
                                    ),
