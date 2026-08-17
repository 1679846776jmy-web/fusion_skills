#!/usr/bin/env python3
"""Compute power-balance terms and check energy-conservation closure.

    P_loss = P_ohm + P_aux - dW/dt - P_rad

P_aux is the sum of the individual auxiliary heating powers (NBI + ECRH + ICRH
+ LHCD). Optionally provide W (stored energy, MJ) to derive tau_E, and an
independently estimated P_loss to check closure.

All powers in MW, W in MJ (so tau_E = W / P_loss comes out in seconds).

Usage:
    python power_balance.py --p_ohm 0.3 --p_aux 6.5 --p_rad 2.0 --dWdt 0.5 --W 1.2
    python power_balance.py --p_ohm 0.3 --p_nbi 4.0 --p_ech 1.0 --p_ich 1.5 \
        --p_rad 2.0 --dWdt 0.5 --W 1.2 --ploss_expected 4.3
    python power_balance.py --input balance.json
"""

from __future__ import annotations

import argparse
import json


def compute(p_ohm=0.0, p_aux=None, p_nbi=0.0, p_ech=0.0, p_ich=0.0, p_lh=0.0,
            p_rad=0.0, dWdt=0.0, W=None, ploss_expected=None):
    """Return a dict with every balance term and closure check."""
    aux_terms = [
        ("P_NBI", p_nbi),
        ("P_ECRH", p_ech),
        ("P_ICRH", p_ich),
        ("P_LHCD", p_lh),
    ]
    if p_aux is None:
        p_aux = sum(v for _, v in aux_terms)

    p_heat = p_ohm + p_aux
    p_loss = p_heat - dWdt - p_rad

    result = {
        "p_ohm": p_ohm,
        "aux_terms": aux_terms,
        "p_aux": p_aux,
        "p_heat": p_heat,
        "p_rad": p_rad,
        "dWdt": dWdt,
        "p_loss": p_loss,
    }

    if W is not None:
        result["W"] = W
        result["tau_E_loss"] = W / p_loss if p_loss > 0 else None
        denom = p_heat - dWdt
        result["tau_E_transient"] = W / denom if denom > 0 else None

    if ploss_expected is not None:
        residual = p_heat - dWdt - p_rad - ploss_expected
        rel = (residual / p_heat * 100.0) if p_heat != 0 else float("inf")
        result["ploss_expected"] = ploss_expected
        result["residual"] = residual
        result["residual_pct"] = rel

    return result


def _fmt(x):
    return "% .4g" % x if x is not None else "  n/a"


def _print_table(res):
    print("Power balance (MW)")
    print("  P_ohm           : %s" % _fmt(res["p_ohm"]))
    for name, v in res["aux_terms"]:
        print("  %-14s: %s" % (name, _fmt(v)))
    print("  P_aux (sum)     : %s" % _fmt(res["p_aux"]))
    print("  P_heat = ohm+aux: %s" % _fmt(res["p_heat"]))
    print("  P_rad           : %s" % _fmt(res["p_rad"]))
    print("  dW/dt           : %s" % _fmt(res["dWdt"]))
    print("  ----------------------------------")
    print("  P_loss          : %s" % _fmt(res["p_loss"]))

    if "W" in res:
        print("")
        print("Stored energy W = %s MJ" % _fmt(res["W"]))
        if res.get("tau_E_loss") is not None:
            print("  tau_E = W / P_loss            = %.4f s" % res["tau_E_loss"])
        if res.get("tau_E_transient") is not None:
            print("  tau_E = W / (P_heat - dW/dt)  = %.4f s" % res["tau_E_transient"])

    if "ploss_expected" in res:
        print("")
        print("Closure check vs expected P_loss = %s MW" % _fmt(res["ploss_expected"]))
        print("  residual = P_heat - dW/dt - P_rad - P_loss = %s MW" % _fmt(res["residual"]))
        print("  relative residual = %.3f %% of P_heat" % res["residual_pct"])
        r = res["residual_pct"]
        verdict = "OK (closed)" if abs(r) < 5 else ("LOOSE" if abs(r) < 15 else "OPEN (investigate)")
        print("  verdict: %s" % verdict)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Power balance and closure check.")
    ap.add_argument("--p_ohm", type=float, default=0.0)
    ap.add_argument("--p_aux", type=float, default=None)
    ap.add_argument("--p_nbi", type=float, default=0.0)
    ap.add_argument("--p_ech", type=float, default=0.0)
    ap.add_argument("--p_ich", type=float, default=0.0)
    ap.add_argument("--p_lh", type=float, default=0.0)
    ap.add_argument("--p_rad", type=float, default=0.0)
    ap.add_argument("--dWdt", type=float, default=0.0)
    ap.add_argument("--W", type=float, default=None, help="stored energy (MJ)")
    ap.add_argument("--ploss_expected", type=float, default=None,
                    help="independently estimated P_loss (MW) for closure check")
    ap.add_argument("--input", help="JSON file with the same keys as the -- flags")
    ap.add_argument("--json", action="store_true", help="print JSON instead of a table")
    args = ap.parse_args(argv)

    if args.input:
        with open(args.input, "r", encoding="utf-8") as f:
            cfg = json.load(f)
        res = compute(**cfg)
    else:
        res = compute(
            p_ohm=args.p_ohm,
            p_aux=args.p_aux,
            p_nbi=args.p_nbi,
            p_ech=args.p_ech,
            p_ich=args.p_ich,
            p_lh=args.p_lh,
            p_rad=args.p_rad,
            dWdt=args.dWdt,
            W=args.W,
            ploss_expected=args.ploss_expected,
        )

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        _print_table(res)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
