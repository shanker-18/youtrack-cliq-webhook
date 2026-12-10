                                            # Year Selector Toggle
                                            html.Div(
                                                className="horizon-box",
                                                id="pill-sum-year",
                                                style={"marginLeft": "12px", "minWidth": "120px"},
                                                children=[
                                                    html.Div(
                                                        className="box-label",
                                                        children=[
                                                            html.I(className="bi bi-calendar3 me-1 text-success"),
                                                            html.Span("Year"),
                                                        ],
                                                    ),
                                                    html.Div(
                                                        className="d-flex gap-1",
                                                        children=[
                                                            html.Button(
                                                                f"{display_kv_year}",
                                                                id="btn-sum-year-current",
                                                                className="btn btn-sm text-white",
                                                                n_clicks=0,
                                                                style={
                                                                    "fontSize": "11px",
                                                                    "padding": "2px 12px",
                                                                    "borderRadius": "4px",
                                                                    "fontWeight": "600",
                                                                    "backgroundColor": "#019881",
                                                                    "borderColor": "#019881",
                                                                },
                                                            ),
                                                            html.Button(
                                                                f"{display_next_year}",
                                                                id="btn-sum-year-next",
                                                                className="btn btn-sm btn-outline-secondary",
                                                                n_clicks=0,
                                                                style={
                                                                    "fontSize": "11px",
                                                                    "padding": "2px 12px",
                                                                    "borderRadius": "4px",
                                                                    "fontWeight": "500",
                                                                },
                                                            ),
                                                        ],
                                                    ),
                                                ],
                                            ),
