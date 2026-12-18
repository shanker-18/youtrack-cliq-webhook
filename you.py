    pos_plan_variance = _sum_parent_drivers(drivers, CONSUMPTION_PARENT_DRIVER_NAMES)
    # Next Year: plan row = base row + driver sum
    if plan_year_override is not None:
        for i in range(12):
            b = pos_base_variance[i] if pos_base_variance[i] is not None else 0.0
            p = pos_plan_variance[i] if pos_plan_variance[i] is not None else 0.0
            if pos_base_variance[i] is not None or pos_plan_variance[i] is not None:
                pos_plan_variance[i] = round(b + p, 9)
