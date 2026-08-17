#!/usr/bin/env python3
"""Fit a radial plasma profile and compute the normalized gradient R/L_y.

Pure standard library (math only) — no numpy / scipy / MDSplus / OMFIT required.

Models:
    poly      y(r) = sum_k c_k r^k                       (degree d, default 3)
    tanh      y(r) = C + (H/2)*(1 - tanh((r - r0)/w))     (pedestal-like)
    gaussian  y(r) = C + A*exp(-(r - r0)^2/(2 sigma^2))

Weighted least squares with weights 1/yerr^2. Polynomial uses the normal
equations; tanh/gaussian use Gauss-Newton. The normalized gradient scale length
is R/L_y = -R * (dy/dr)/y, propagated through the parameter covariance matrix.

Usage:
    python fit_profile.py --file profile.dat --model tanh --R 1.85
    python fit_profile.py --r 0,0.2,0.4,0.6,0.8,1 --y 4.0,3.9,3.5,2.8,1.5,0.6 \
        --yerr 0.1,0.1,0.1,0.1,0.15,0.2 --model poly --degree 2

Input file: whitespace columns  r  y  [yerr]  (yerr column optional -> yerr=1).
"""

from __future__ import annotations

import argparse
import json
import math


# --------------------------------------------------------------------------- #
# Linear algebra (pure Python)
# --------------------------------------------------------------------------- #

def _solve(A, b):
    """Solve A x = b by Gaussian elimination with partial pivoting."""
    n = len(b)
    M = [list(row) + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[piv][col]) < 1e-15:
            raise ValueError("singular linear system (collinear data?)")
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= pv
        for r in range(n):
            if r != col:
                f = M[r][col]
                if f != 0.0:
                    for j in range(col, n + 1):
                        M[r][j] -= f * M[col][j]
    return [M[i][n] for i in range(n)]


def _invert(A, ridge=1e-9):
    """Invert a square matrix by Gauss-Jordan, with ridge regularization.

    The ridge term makes a positive-semidefinite normal matrix positive
    definite, so a nearly singular covariance degrades gracefully instead of
    crashing the fit.
    """
    n = len(A)
    M = [list(row) + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(A)]
    for i in range(n):
        M[i][i] += ridge
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[piv][col]) < 1e-16:
            raise ValueError("singular covariance matrix")
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, 2 * n):
            M[col][j] /= pv
        for r in range(n):
            if r != col:
                f = M[r][col]
                if f != 0.0:
                    for j in range(col, 2 * n):
                        M[r][j] -= f * M[col][j]
    return [M[i][n:] for i in range(n)]


# --------------------------------------------------------------------------- #
# Model functions: value, radial derivative, parameter Jacobian
# --------------------------------------------------------------------------- #

def _poly_value(r, c):
    v = 0.0
    for k, ck in enumerate(c):
        v += ck * (r ** k)
    return v


def _poly_deriv(r, c):
    v = 0.0
    for k in range(1, len(c)):
        v += k * c[k] * (r ** (k - 1))
    return v


def _poly_jac(r, c):
    return [r ** k for k in range(len(c))]


def _tanh_value(r, p):
    C, H, r0, w = p
    z = (r - r0) / w
    return C + (H / 2.0) * (1.0 - math.tanh(z))


def _tanh_deriv(r, p):
    C, H, r0, w = p
    z = (r - r0) / w
    sech2 = 1.0 - math.tanh(z) ** 2
    return -(H / (2.0 * w)) * sech2


def _tanh_jac(r, p):
    C, H, r0, w = p
    z = (r - r0) / w
    sech2 = 1.0 - math.tanh(z) ** 2
    return [
        1.0,
        0.5 * (1.0 - math.tanh(z)),
        (H / (2.0 * w)) * sech2,
        (H / 2.0) * sech2 * (r - r0) / (w * w),
    ]


def _gauss_value(r, p):
    C, A, r0, sigma = p
    z = (r - r0) / sigma
    return C + A * math.exp(-0.5 * z * z)


def _gauss_deriv(r, p):
    C, A, r0, sigma = p
    z = (r - r0) / sigma
    return -A * (z / sigma) * math.exp(-0.5 * z * z)


def _gauss_jac(r, p):
    C, A, r0, sigma = p
    z = (r - r0) / sigma
    e = math.exp(-0.5 * z * z)
    return [1.0, e, A * (z / sigma) * e, A * (z * z / sigma) * e]


MODELS = {
    "poly": {"value": _poly_value, "deriv": _poly_deriv, "jac": _poly_jac},
    "tanh": {"value": _tanh_value, "deriv": _tanh_deriv, "jac": _tanh_jac, "nparams": 4},
    "gaussian": {"value": _gauss_value, "deriv": _gauss_deriv, "jac": _gauss_jac, "nparams": 4},
}

PARAM_NAMES = {
    "poly": None,  # c0, c1, ... generated at runtime
    "tanh": ["C", "H", "r0", "w"],
    "gaussian": ["C", "A", "r0", "sigma"],
}


# --------------------------------------------------------------------------- #
# Fitting
# --------------------------------------------------------------------------- #

def _guess(r, y, model):
    rmid = 0.5 * (min(r) + max(r))
    span = (max(r) - min(r)) or 1.0
    if model == "tanh":
        # f -> C + H at the core side (r << r0) and -> C at the edge side.
        # A falling profile (core high, edge low) needs H > 0; rising needs H < 0.
        C = y[-1]
        H = y[0] - y[-1]
        return [C, H, rmid, 0.1 * span]
    if model == "gaussian":
        ymin, ymax = min(y), max(y)
        return [ymin, ymax - ymin, rmid, 0.2 * span]
    raise ValueError("no initial guess for model %r" % model)


def fit(r, y, yerr, model="poly", degree=3, p0=None, max_iter=200, tol=1e-8):
    """Weighted least-squares fit. Returns dict with params, cov, chi2, dof."""
    n = len(r)
    if len(y) != n or len(yerr) != n:
        raise ValueError("r, y, yerr must have equal length")

    if model == "poly":
        k = degree + 1
        Phi = [[r[i] ** j for j in range(k)] for i in range(n)]
        A = [[0.0] * k for _ in range(k)]
        bvec = [0.0] * k
        for i in range(n):
            wi = 1.0 / (yerr[i] * yerr[i]) if yerr[i] > 0 else 1.0
            for jj in range(k):
                bvec[jj] += Phi[i][jj] * wi * y[i]
                for ll in range(k):
                    A[jj][ll] += Phi[i][jj] * wi * Phi[i][ll]
        params = _solve(A, bvec)
        cov = _invert(A)
    else:
        m = MODELS[model]
        np_ = m["nparams"]
        if p0 is None:
            p0 = _guess(r, y, model)
        p = list(p0)
        lam = 1e-3  # Levenberg-Marquardt damping
        for _ in range(max_iter):
            J = [[m["jac"](r[i], p)[j] / yerr[i] for j in range(np_)] for i in range(n)]
            res = [(y[i] - m["value"](r[i], p)) / yerr[i] for i in range(n)]
            JJ = [[0.0] * np_ for _ in range(np_)]
            Jr = [0.0] * np_
            for i in range(n):
                for jj in range(np_):
                    Jr[jj] += J[i][jj] * res[i]
                    for ll in range(np_):
                        JJ[jj][ll] += J[i][jj] * J[i][ll]
            chi2 = sum(v * v for v in res)
            step = None
            for _ in range(30):
                JJd = [[JJ[jj][ll] + (lam if jj == ll else 0.0) for ll in range(np_)] for jj in range(np_)]
                try:
                    delta = _solve(JJd, Jr)
                except ValueError:
                    lam *= 10.0
                    continue
                p_new = [p[j] + delta[j] for j in range(np_)]
                chi2_new = sum(
                    ((y[i] - m["value"](r[i], p_new)) / yerr[i]) ** 2 for i in range(n)
                )
                if chi2_new < chi2:
                    p = p_new
                    lam = max(lam / 10.0, 1e-9)
                    step = delta
                    break
                lam *= 10.0
            if step is None:
                break
            if max(abs(d) for d in step) < tol:
                break
        params = p
        J = [[m["jac"](r[i], p)[j] / yerr[i] for j in range(np_)] for i in range(n)]
        JJ = [[sum(J[i][jj] * J[i][ll] for i in range(n)) for ll in range(np_)] for jj in range(np_)]
        cov = _invert(JJ)

    chi2 = sum(((y[i] - MODELS[model]["value"](r[i], params)) / yerr[i]) ** 2 for i in range(n))
    dof = n - len(params)
    return {
        "model": model,
        "params": params,
        "cov": cov,
        "chi2": chi2,
        "dof": dof,
        "reduced_chi2": chi2 / dof if dof > 0 else float("inf"),
    }


# --------------------------------------------------------------------------- #
# Gradient R/L_y
# --------------------------------------------------------------------------- #

def _gfunc(r, R, value, deriv, params):
    yv = value(r, params)
    if yv == 0:
        return float("inf")
    return -R * deriv(r, params) / yv


def _grad_of_gradient(r, R, value, deriv, params):
    """Numeric gradient of g(p) = -R f'(r;p)/f(r;p) w.r.t. each parameter."""
    n = len(params)
    g0 = _gfunc(r, R, value, deriv, params)
    grads = []
    for j in range(n):
        h = 1e-6 * max(1.0, abs(params[j]))
        pp = list(params)
        pm = list(params)
        pp[j] += h
        pm[j] -= h
        grads.append((_gfunc(r, R, value, deriv, pp) - _gfunc(r, R, value, deriv, pm)) / (2 * h))
    return grads


def gradient_profile(r_grid, fit_result, R=1.0):
    """Return list of (r, y_fit, dy/dr, R/L_y, sigma(R/L_y)) on r_grid."""
    model = fit_result["model"]
    m = MODELS[model]
    params = fit_result["params"]
    cov = fit_result["cov"]
    out = []
    for r in r_grid:
        yv = m["value"](r, params)
        dydr = m["deriv"](r, params)
        g = _gfunc(r, R, m["value"], m["deriv"], params)
        dg = _grad_of_gradient(r, R, m["value"], m["deriv"], params)
        var = 0.0
        for jj in range(len(params)):
            for ll in range(len(params)):
                var += dg[jj] * cov[jj][ll] * dg[ll]
        out.append((r, yv, dydr, g, math.sqrt(max(0.0, var))))
    return out


# --------------------------------------------------------------------------- #
# Data loading & CLI
# --------------------------------------------------------------------------- #

def load_data(file=None, r=None, y=None, yerr=None):
    if file:
        rs, ys, es = [], [], []
        with open(file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split()
                rs.append(float(parts[0]))
                ys.append(float(parts[1]))
                es.append(float(parts[2]) if len(parts) > 2 else 1.0)
        return rs, ys, es
    rs = [float(x) for x in r.split(",")]
    ys = [float(x) for x in y.split(",")]
    es = [float(x) for x in yerr.split(",")] if yerr else [1.0] * len(ys)
    return rs, ys, es


def main(argv=None):
    ap = argparse.ArgumentParser(description="Fit a radial profile and compute R/L_y.")
    ap.add_argument("--file", help="input file: columns r y [yerr]")
    ap.add_argument("--r", help="comma-separated radial coordinates")
    ap.add_argument("--y", help="comma-separated profile values")
    ap.add_argument("--yerr", help="comma-separated uncertainties (optional)")
    ap.add_argument("--model", choices=sorted(MODELS), default="poly")
    ap.add_argument("--degree", type=int, default=3, help="polynomial degree (poly only)")
    ap.add_argument("--R", type=float, default=1.0, help="major radius for R/L_y (m)")
    ap.add_argument("--ngrid", type=int, default=50, help="gradient grid points")
    ap.add_argument("--json", action="store_true", help="print JSON instead of a table")
    args = ap.parse_args(argv)

    r, y, yerr = load_data(args.file, args.r, args.y, args.yerr)

    fit_result = fit(r, y, yerr, model=args.model, degree=args.degree)
    params = fit_result["params"]
    cov = fit_result["cov"]

    names = PARAM_NAMES[args.model] or ["c%d" % i for i in range(len(params))]
    sigma = [math.sqrt(max(0.0, cov[j][j])) for j in range(len(params))]

    rlo, rhi = min(r), max(r)
    grid = [rlo + (rhi - rlo) * i / max(args.ngrid - 1, 1) for i in range(args.ngrid)]
    grad = gradient_profile(grid, fit_result, R=args.R)

    if args.json:
        print(json.dumps({
            "model": args.model,
            "params": {names[j]: params[j] for j in range(len(params))},
            "param_sigma": {names[j]: sigma[j] for j in range(len(params))},
            "chi2": fit_result["chi2"],
            "dof": fit_result["dof"],
            "reduced_chi2": fit_result["reduced_chi2"],
            "gradient": [{"r": g[0], "y": g[1], "dydr": g[2], "RL": g[3], "RL_sigma": g[4]} for g in grad],
        }, indent=2))
        return 0

    print("Model       : %s" % args.model)
    print("Parameters  :")
    for j in range(len(params)):
        print("  %-6s = % .6g +/- % .6g" % (names[j], params[j], sigma[j]))
    print("chi2 = %.4g   dof = %d   reduced chi2 = %.4g" % (fit_result["chi2"], fit_result["dof"], fit_result["reduced_chi2"]))
    print("")
    print("   r        y_fit       dy/dr      R/L_y      sigma(R/L_y)")
    for (rr, yv, dydr, g, sg) in grad:
        print("  %.4f   % .6g   % .6g   % .6g   % .6g" % (rr, yv, dydr, g, sg))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
