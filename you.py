    active_cycle_month = _resolve_active_cycle_month(c_mo, s_mo)
    logger.info("SNAP_IDS year=%s: bp_cs=%s bp_ss=%s curr_ss=%s prior_ss=%s",
                year, bp_cs_id, bp_ss_id, curr_ss_id, prior_ss_id)
    info = CycleSnapshotInfo(
        curr_cs_id, prior_cs_id, curr_ss_id, prior_ss_id, bp_cs_id, bp_ss_id, active_cycle_month
    )
    if not is_mocked:
        with _VAR_SNAP_LOCK:
            _VAR_SNAP_CACHE[year] = (time.monotonic(), info)
    return info
