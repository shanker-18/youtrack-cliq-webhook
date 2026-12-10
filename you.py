                                    # Year Selector (Right-aligned)
                                    html.Div(
                                        className="d-flex align-items-center gap-1",
                                        style={"marginLeft": "auto", "marginRight": "12px"},
                                        children=[
                                            html.Span("Year", style={"fontSize": "11px", "fontWeight": "600", "color": "#495057", "marginRight": "6px"}),
                                            html.Button(
                                                "Current Year",
                                                id="btn-sum-year-current",
                                                className="btn btn-sm text-white",
                                                n_clicks=0,
                                                style={
                                                    "fontSize": "11px",
                                                    "padding": "2px 10px",
                                                    "borderRadius": "4px",
                                                    "fontWeight": "600",
                                                    "backgroundColor": "#019881",
                                                    "borderColor": "#019881",
                                                },
                                            ),
                                            html.Button(
                                                "Next Year",
                                                id="btn-sum-year-next",
                                                className="btn btn-sm btn-outline-secondary",
                                                n_clicks=0,
                                                style={
                                                    "fontSize": "11px",
                                                    "padding": "2px 10px",
                                                    "borderRadius": "4px",
                                                    "fontWeight": "500",
                                                },
                                            ),
                                        ],
                                    ),
