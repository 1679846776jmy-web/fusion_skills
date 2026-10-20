#!/usr/bin/env python3
"""Parse a G-EQDSK (gfile) equilibrium file and print a summary.

Pure standard library — no numpy / MDSplus / OMFIT required.

The parser reads the standard G-EQDSK layout (see ../references/gfile-format.md).
Two line-1/line-2 dimension layouts are accepted:

    layout A (standard, e.g. EFIT):
        line 1  : 48-char identification string + idum, nw, nh (I4 columns
                  49-60, e.g. "   EFITD ...  3059  3 129 129")
        line 2  : rdim, zdim, rcentr, rleft, zmid
    layout B (bare header):
        line 1  : 48-char identification string only
        line 2  : nw, nh  (grid dimensions; optional trailing tokens ignored)
        line 3  : rdim, zdim, rcentr, rleft, zmid

    then    : rmaxis, zmaxis, psimag, psibry, bcentr
              ip  (plasma current; optional trailing tokens ignored)
              [optional DIII-D EFIT line: zmaxis, xdim, psibry, xlim, xlim2 —
               auto-detected and skipped]
              fpol(nw), pres(nw), ffprim(nw), pprime(nw),
              psirz(nw*nh), qpsi(nw),
              nbbbs, limitr,
              boundary (R,Z) x nbbbs, limiter (R,Z) x limitr
              (any trailing tokens after the limiter are ignored)
    line 4  : rmaxis, zmaxis, psimag, psibry, bcentr
    line 5  : ip  (plasma current; optional trailing tokens ignored)
    then    : fpol(nw), pres(nw), ffprim(nw), pprime(nw),
              psirz(nw*nh), qpsi(nw),
              nbbbs, limitr,
              boundary (R,Z) x nbbbs, limiter (R,Z) x limitr

Units follow the shared convention: length m, flux Wb/rad, pressure Pa,
magnetic field T, current A.

Usage:
    python read_eqdsk.py g060000.03000
    python read_eqdsk.py g060000.03000 --json

The module also exposes read_geqdsk(path) -> dict for programmatic use.
"""

from __future__ import annotations

import argparse
import json
import math


def read_geqdsk(path):
    """Read a G-EQDSK file and return a dict of fields plus derived quantities.

    Derived keys: psi, psi_n, phi, rho_tor, q0, q95, q_edge, shear, p_axis,
    p_edge, geom (approximate boundary geometry).
    """
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        first = f.readline().rstrip("\r\n")
        nw, nh, header = _read_dims(f, first)
        rdim, zdim, rcentr, rleft, zmid = _read_floats(f, 5)
        rmaxis, zmaxis, psimag, psibry, bcentr = _read_floats(f, 5)
        ip = _read_ip(f)
        rest = f.read()

    tokens = rest.split()

    # Locate nbbbs/limitr (the two integer tokens right after the profile
    # blocks).  Some files (e.g. DIII-D EFIT) carry one extra 5-value line
    # after the ip line (zmaxis, xdim, psibry, xlim, xlim2 per the STELLOPT
    # read_eqdsk_mod reader), shifting every following block by 5 tokens;
    # standard files have no such line.  Determine the shift from the token
    # position of the nbbbs/limitr pair and skip accordingly.
    base = 4 * nw + nw * nh + nw  # fpol + pres + ffprim + pprime + psirz + qpsi
    offset = None
    nbbbs = limitr = None
    for i in range(len(tokens) - 1):
        try:
            cand_nbbbs = int(tokens[i])
            cand_limitr = int(tokens[i + 1])
        except ValueError:
            continue
        if cand_nbbbs <= 0 or cand_limitr <= 0:
            continue
        extra = i - base
        if extra not in (0, 5):
            continue
        if i + 2 + 2 * cand_nbbbs + 2 * cand_limitr > len(tokens):
            continue  # would overrun the file; not the real pair
        if extra == 5:
            # The skipped 5-value line is the DIII-D separatrix line whose
            # third slot (psisep) equals psibry from the header.
            try:
                psisep = float(tokens[2])
            except ValueError:
                continue
            if abs(psisep - psibry) > 1e-4 * max(1.0, abs(psibry)):
                continue
        offset = extra
        nbbbs = cand_nbbbs
        limitr = cand_limitr
        break
    if offset is None:
        raise ValueError(
            "could not locate nbbbs/limitr tokens in G-EQDSK file"
            " (nw=%d, nh=%d, %d tokens after header)" % (nw, nh, len(tokens))
        )

    pos = [offset]

    def take(n, cast):
        if pos[0] + n > len(tokens):
            raise ValueError(
                "unexpected EOF in arrays: need %d more values, have %d"
                % (n, len(tokens) - pos[0])
            )
        out = [cast(tokens[pos[0] + i]) for i in range(n)]
        pos[0] += n
        return out

    fpol = take(nw, float)
    pres = take(nw, float)
    ffprim = take(nw, float)
    pprime = take(nw, float)
    psirz = take(nw * nh, float)
    qpsi = take(nw, float)
    nbbbs, limitr = take(2, int)
    bdry = take(2 * nbbbs, float)
    lim = take(2 * limitr, float)

    g = {
        "header": header,
        "nw": nw,
        "nh": nh,
        "rdim": rdim,
        "zdim": zdim,
        "rcentr": rcentr,
        "rleft": rleft,
        "zmid": zmid,
        "rmaxis": rmaxis,
        "zmaxis": zmaxis,
        "psimag": psimag,
        "psibry": psibry,
        "bcentr": bcentr,
        "ip": ip,
        "fpol": fpol,
        "pres": pres,
        "ffprim": ffprim,
        "pprime": pprime,
        "psirz": psirz,
        "qpsi": qpsi,
        "nbbbs": nbbbs,
        "limitr": limitr,
        "bdry": bdry,
        "lim": lim,
    }
    _add_derived(g)
    return g


def _read_dims(f, first_line=None):
    """Return (nw, nh, header).

    Standard G-EQDSK puts nw/nh at the end of line 1 (I4 columns 49-60 after
    the 48-character identification string, e.g. ``... 3059  3 129 129``);
    some files keep a bare header on line 1 and place nw/nh on line 2.
    Both layouts are accepted.
    """
    header = first_line if first_line is not None else ""
    if first_line is not None:
        tail = first_line[48:].split()
        if len(tail) >= 2:
            try:
                nw, nh = int(tail[-2]), int(tail[-1])
                if nw > 0 and nh > 0:
                    return nw, nh, first_line[:48].rstrip()
            except ValueError:
                pass  # not the line-1 layout; fall through to line 2
    while True:
        line = f.readline()
        if line == "":
            raise ValueError("unexpected EOF reading nw/nh")
        parts = line.split()
        if parts:
            return int(parts[0]), int(parts[1]), header


def _read_floats(f, n):
    vals = []
    while len(vals) < n:
        line = f.readline()
        if line == "":
            raise ValueError(
                "unexpected EOF reading header floats (%d missing)" % (n - len(vals))
            )
        for tok in line.split():
            if len(vals) < n:
                vals.append(float(tok))
    return vals


def _read_ip(f):
    while True:
        line = f.readline()
        if line == "":
            raise ValueError("unexpected EOF reading plasma current ip")
        parts = line.split()
        if parts:
            return float(parts[0])


def _add_derived(g):
    nw = g["nw"]
    qpsi = g["qpsi"]
    psimag, psibry = g["psimag"], g["psibry"]

    # Uniform psi grid along the 1D profiles (axis -> boundary).
    dpsi = (psibry - psimag) / max(nw - 1, 1)
    psi = [psimag + dpsi * i for i in range(nw)]
    psi_n = [0.0 if psibry == psimag else (p - psimag) / (psibry - psimag) for p in psi]

    # Toroidal flux Phi(psi) = integral q dpsi (trapezoid).
    phi = [0.0] * nw
    for i in range(1, nw):
        phi[i] = phi[i - 1] + 0.5 * (qpsi[i - 1] + qpsi[i]) * dpsi
    phi_edge = phi[-1] if phi[-1] > 0 else 1.0
    rho_tor = [math.sqrt(max(0.0, p / phi_edge)) for p in phi]

    q0 = qpsi[0]
    q_edge = qpsi[-1]
    q95 = _interp(psi_n, qpsi, 0.95)

    # Magnetic shear s = (r/q)(dq/dr) on the rho_tor grid.
    shear = [0.0] * nw
    for i in range(nw):
        r = rho_tor[i] if rho_tor[i] > 0 else 1e-12
        q = qpsi[i]
        if i == 0:
            dqdr = (qpsi[1] - qpsi[0]) / (rho_tor[1] - rho_tor[0])
        elif i == nw - 1:
            dqdr = (qpsi[-1] - qpsi[-2]) / (rho_tor[-1] - rho_tor[-2])
        else:
            dqdr = (qpsi[i + 1] - qpsi[i - 1]) / (rho_tor[i + 1] - rho_tor[i - 1])
        shear[i] = (r / q) * dqdr if q != 0 else 0.0

    g["psi"] = psi
    g["psi_n"] = psi_n
    g["phi"] = phi
    g["rho_tor"] = rho_tor
    g["q0"] = q0
    g["q95"] = q95
    g["q_edge"] = q_edge
    g["shear"] = shear
    g["p_axis"] = g["pres"][0]
    g["p_edge"] = g["pres"][-1]

    # Approximate boundary geometry from the LCFS (R,Z) point list.
    if g["nbbbs"] >= 2:
        Rs = g["bdry"][0::2]
        Zs = g["bdry"][1::2]
        R_out, R_in = max(Rs), min(Rs)
        Z_top, Z_bot = max(Zs), min(Zs)
        a = (R_out - R_in) / 2.0
        R_geo = (R_out + R_in) / 2.0
        kappa = (Z_top - Z_bot) / (2.0 * a) if a > 0 else None
        g["geom"] = {
            "R_out": R_out,
            "R_in": R_in,
            "Z_top": Z_top,
            "Z_bot": Z_bot,
            "a": a,
            "R_geo": R_geo,
            "kappa": kappa,
        }
    else:
        g["geom"] = {}


def _interp(xs, ys, x):
    """Linear interpolation on a monotonic grid."""
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            t = (x - xs[i]) / (xs[i + 1] - xs[i])
            return ys[i] + t * (ys[i + 1] - ys[i])
    return ys[-1]


def summarize(g):
    a = []
    add = a.append
    add("Header        : %s" % g["header"])
    add("Grid          : nw=%d x nh=%d   rdim=%.4f m, zdim=%.4f m" % (g["nw"], g["nh"], g["rdim"], g["zdim"]))
    add("Reference     : rcentr=%.4f m, bcentr=%.4f T" % (g["rcentr"], g["bcentr"]))
    add("Magnetic axis : R=%.4f m, Z=%.4f m" % (g["rmaxis"], g["zmaxis"]))
    add("Flux          : psi_axis=%.6g Wb/rad, psi_bry=%.6g Wb/rad" % (g["psimag"], g["psibry"]))
    add("Plasma current: %.4f MA" % (g["ip"] / 1e6))
    add("Safety factor : q0=%.4f, q95=%.4f, q_edge=%.4f" % (g["q0"], g["q95"], g["q_edge"]))
    add("Pressure      : p_axis=%.3f kPa, p_edge=%.3f kPa" % (g["p_axis"] / 1e3, g["p_edge"] / 1e3))
    if g["geom"]:
        gm = g["geom"]
        add("Boundary      : a=%.4f m, R_geo=%.4f m, kappa=%.4f (boundary estimate)"
            % (gm["a"], gm["R_geo"], gm["kappa"]))
    add("Boundary/limiter points: %d / %d" % (g["nbbbs"], g["limitr"]))
    add("")
    add("rho_tor      q        shear s")
    for rho_target in (0.0, 0.25, 0.5, 0.75, 0.9, 0.95, 1.0):
        q = _interp(g["rho_tor"], g["qpsi"], rho_target)
        ss = _interp(g["rho_tor"], g["shear"], rho_target)
        add("  %-9.3f %-8.4f %-8.4f" % (rho_target, q, ss))
    return "\n".join(a)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Parse a G-EQDSK file and summarize it.")
    ap.add_argument("file", help="G-EQDSK (gfile) path")
    ap.add_argument("--json", action="store_true", help="print the full dict as JSON")
    args = ap.parse_args(argv)

    g = read_geqdsk(args.file)
    if args.json:
        print(json.dumps(g, indent=2))
    else:
        print(summarize(g))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
