def _render_summary_calc_error(err: Exception) -> html.Div:
    err_str = str(err).lower()
    is_timeout = "timeout" in err_str or "timed out" in err_str or "connection" in err_str
    if is_timeout:
        title = "Data Loading Timeout"
        message = "Snowflake data query timed out. Please refresh the browser (Ctrl+Shift+R) to try again."
    else:
        title = "Calculation / Database Connection Notice"
        message = str(err)
    return html.Div(
        html.Div([
            html.H6(title, style={"color": "#D9534F", "fontWeight": "700"}),
            html.P(message, style={"color": "#721c24", "fontSize": "13px"}),
        ], style={
            "textAlign": "center", "padding": "32px", "backgroundColor": "#f8d7da",
            "borderRadius": "10px", "border": "1px solid #f5c6cb"
        }),
        style={"padding": "16px"}
    )
