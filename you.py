    ship_plan_variance = _sum_shipment_parent_drivers(drivers, SHIPMENT_VARIANCE_DRIVER_DEFINITIONS)
    # Next Year: plan row = base row + driver sum
    if plan_year_override is not None:
        for i in range(12):
            b = ship_base_variance[i] if ship_base_variance[i] is not None else 0.0
            p = ship_plan_variance[i] if ship_plan_variance[i] is not None else 0.0
            if ship_base_variance[i] is not None or ship_plan_variance[i] is not None:
                ship_plan_variance[i] = round(b + p, 9)
