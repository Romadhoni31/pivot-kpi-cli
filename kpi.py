def pareto_table(rows: list[dict], dim: str, metric: str) -> list[dict]:
    totals: dict[str, float] = {}
    for r in rows:
        k = str(r[dim])
        totals[k] = totals.get(k, 0.0) + float(r[metric])
    grand = sum(totals.values()) or 1.0
    ordered = sorted(totals.items(), key=lambda x: x[1], reverse=True)
    out = []
    cum = 0.0
    for k, val in ordered:
        share = (val / grand) * 100.0
        cum += share
        out.append({dim: k, metric: val, 'share_pct': share, 'cum_pct': cum})
    return out

def period_delta(current: float, previous: float) -> dict:
    delta = current - previous
    pct = (delta / previous * 100.0) if previous != 0 else None
    return {'current': current, 'previous': previous, 'delta': delta, 'delta_pct': pct}
