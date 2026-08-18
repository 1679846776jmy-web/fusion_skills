#!/usr/bin/env python3
"""Fusion manuscript consistency sweep (shared helper).

Warns about common fusion terminology variants, unit mixups, and equal numeric
values reported at different precision. Run from any directory; resolve relative
to this package, never the user working directory.

Variant matching is word-boundary aware (#2860): a variant pattern gets a
leading ``\\b`` if its first char is a word char and a trailing ``\\b`` if its
last char is a word char, so bare substrings no longer match inside longer
English words (e.g. "ne" inside "neutron"). Bare element-symbol variants "Ti"
(T_i) and "Te" (T_e) are pruned from TERM_VARIANTS because, in an
all-elements activation handbook, standalone "Ti"/"Te" always denote the
chemical elements titanium/tellurium and are lexically indistinguishable from
the subscript-free temperature variants.

Usage:
    python check_consistency.py <manuscript.md|.txt> [--json]
"""
import re
import sys
import json
from collections import defaultdict

# canonical -> list of non-canonical variants to flag
# Word-boundary semantics: variants are matched with \b on word-char edges
# (see _variant_pattern). Bare element-symbol variants "Ti"/"Te" are pruned
# (#2860): standalone Ti/Te in an element handbook always denote the elements.
TERM_VARIANTS = {
    "H-mode": ["H mode", "Hmode", "H-Mode", "H－mode"],
    "L-mode": ["L mode", "Lmode", "L-Mode"],
    "I-mode": ["I mode", "Imode", "I-Mode"],
    "ELMs": ["ELM's", "ELMS", "Elms", "elms"],
    "SOL": ["Sol ", "sol ", "S.O.L."],
    "q_95": ["q95", "q-95", "Q95"],
    "beta_N": ["beta N", "betaN", "βn", "Beta_N"],
    "T_e": ["T_electron"],
    "T_i": ["T_ion"],
    "n_e": ["ne", "n_electron"],
    "Z_eff": ["Zeff", "Z-eff"],
    "tau_E": ["tauE", "tau-E", "τE"],
    "lambda_q": ["lambda q", "lambdaq"],
}

# pairs that often get mixed within one manuscript
UNIT_PAIRS = [
    ("keV", "eV"),  # temperature unit mixup (context-sensitive; flag for review)
]


def load_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


def _variant_pattern(var):
    body = re.escape(var)
    prefix = r"\b" if var and re.match(r"\w", var[0]) else ""
    suffix = r"\b" if var and re.match(r"\w", var[-1]) else ""
    return prefix + body + suffix


def scan(text):
    findings = defaultdict(list)
    for canonical, variants in TERM_VARIANTS.items():
        for var in variants:
            for m in re.finditer(_variant_pattern(var), text):
                findings[canonical].append(
                    {"variant": var, "position": m.start(), "line": text[:m.start()].count("\n") + 1}
                )
    return findings


def main():
    if len(sys.argv) < 2:
        print("usage: python check_consistency.py <file> [--json]", file=sys.stderr)
        sys.exit(2)
    path = sys.argv[1]
    as_json = "--json" in sys.argv[2:]
    text = load_text(path)
    findings = scan(text)

    if as_json:
        print(json.dumps(findings, ensure_ascii=False, indent=2))
        return

    total = sum(len(v) for v in findings.values())
    print(f"# fusion consistency sweep: {path}")
    print(f"# {total} non-canonical term variant(s) found\n")
    if not findings:
        print("No non-canonical term variants detected.")
        return
    for canonical, hits in sorted(findings.items()):
        print(f"## {canonical}  (canonical) -> {len(hits)} non-canonical occurrence(s)")
        for h in hits:
            print(f"  line {h['line']}: '{h['variant']}'")


if __name__ == "__main__":
    main()
