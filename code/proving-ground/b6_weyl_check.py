"""b6_weyl_check.py — B-6 support: independent EXACT check of the D8
Weyl dimensions and Casimir eigenvalues used in PROOFS_Casimir.md
K-7/K-9.

Purpose:
    Fresh implementation in exact rational arithmetic (fractions.
    Fraction) of the Weyl dimension formula for D8: positive roots
    e_i +/- e_j (1 <= i < j <= 8), rho = (7,6,5,4,3,2,1,0),
    dim V(lam) = prod_{a>0} <lam+rho, a> / <rho, a>. Also evaluates
    <lam, lam + 2 rho>, the Casimir eigenvalue up to the kappa
    normalization pinned in K-9.
    Expected: dim V(omega_8) = 128, dim V(omega_4) = 1820,
    dim V(2 omega_8) = 6435; eigenvalues 30 (the pinning value),
    48, 64.

Dependencies:
    Python standard library only (fractions). No numpy, no files,
    no randomness: the computation is exact and deterministic.

Side effects:
    None: stdout only.

Scope / status:
    This script is an exact-arithmetic verification (CHECKED, in
    exact rational arithmetic — no rounding anywhere) of the
    dimension and eigenvalue INPUTS to the analytic argument. The
    B-6 spectrum result itself is PROVED analytically
    (PROOFS_Casimir.md, closed 2026-09-24; recorded in
    modules7_12_replacements.md); this check independently
    re-derives the Weyl-side numbers that proof uses, so an
    arithmetic slip in K-7/K-9 would be caught here.

Limitations:
    Verifies the three named weights only, and the eigenvalue
    pairing only up to the K-9 normalization (kappa), which is
    pinned analytically, not by this script.
"""

from fractions import Fraction

rho = [7, 6, 5, 4, 3, 2, 1, 0]


def weyl_dim(lam):
    a = [lam[i] + rho[i] for i in range(8)]
    num = den = Fraction(1)
    for i in range(8):
        for j in range(i + 1, 8):
            num *= a[i] - a[j]
            den *= rho[i] - rho[j]          # e_i - e_j : j - i
            num *= a[i] + a[j]
            den *= rho[i] + rho[j]          # e_i + e_j : 16 - i - j
    assert den != 0 and num % den == 0
    return num // den


def casimir_eig(lam):
    return sum(lam[i] * (lam[i] + 2 * rho[i]) for i in range(8))


half = Fraction(1, 2)
checks = {
    "omega_8 (spinor S_+)": [half] * 8,
    "omega_4 (Lambda^4)": [1, 1, 1, 1, 0, 0, 0, 0],
    "2*omega_8": [1] * 8,
}
expected = {"omega_8 (spinor S_+)": (128, 30),
            "omega_4 (Lambda^4)": (1820, 48),
            "2*omega_8": (6435, 64)}
ok = True
for name, lam in checks.items():
    d, e = weyl_dim(lam), casimir_eig(lam)
    exp_d, exp_e = expected[name]
    status = "OK" if (d == exp_d and e == exp_e) else "MISMATCH"
    ok &= status == "OK"
    print(f"{name}: dim={d} (expect {exp_d}), <l,l+2r>={e} (expect {exp_e}) -> {status}")
print("ALL EXACT MATCH" if ok else "FAILURE")
