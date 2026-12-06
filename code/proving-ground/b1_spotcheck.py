#!/usr/bin/env python3
"""b1_spotcheck.py — B-1 spot-check (independent): attribute the worst
forms' eigenspace content.

Purpose:
    For the top-K forms by merged worker residuals (K from argv,
    default 5), recomputes C'(v) from scratch using the INDEPENDENT
    rho-composition definition
        C'(M) = -sum_a rho(A_a)(rho(A_a)(M)),
        rho(A)M = A M + M A^T,
    and tests which eigenvalue explains each worst form:
    ||C'v - 48v||, ||C'v - 64v||, and ||C'v|| side by side. This is
    the cross-check that attributes the large residuals to a pure
    64-eigenspace component (C'(v) = 64v) rather than to worker error
    or a 48/64 mixture, and it validates the parallel workers'
    residual numbers by independent recomputation.

Dependencies:
    numpy and the standard library. Reads the B-1 checkpoint files
    from the hard-coded directory /home/hatch/workspace/wolfram/
    (b1_module12_forms.npy, b1_module12_resid_max.npy,
    b1_module12_resid_frob.npy); asserts the merged residuals are
    complete (all >= 0) before proceeding.

Side effects:
    None on disk: no files written. stdout only. No randomness.

Scope / status:
    CHECKED (numerical, independent formula). Together with
    b1_module12_image_check.py it closes B-1's numerical leg: the
    naive Module 12 claim REFUTED, the trichotomy 896 zero / 140
    pure-48 / 784 pure-64 / 0 mixed CHECKED.

Limitations:
    Examines only the top-K worst forms, by design; the full-census
    numbers come from the parent script and its workers. Float64
    throughout.
"""

import numpy as np, sys
from functools import reduce

W = "/home/hatch/workspace/wolfram/"
s1 = np.array([[0, 1], [1, 0]], complex)
s2 = np.array([[0, -1j], [1j, 0]], complex)
s3 = np.array([[1, 0], [0, -1]], complex)
I2 = np.eye(2, dtype=complex)

def gammaMat(k):
    j = (k + 1) // 2
    p = s1 if (k % 2 == 1) else s2
    return reduce(np.kron,
                  [p if i == j else (s3 if i < j else I2) for i in range(1, 9)])

gammas = [gammaMat(k) for k in range(1, 17)]
I256 = np.eye(256, dtype=complex)
g17 = reduce(np.dot, gammas)
wM, VM = np.linalg.eigh((I256 - g17) / 2)
P = VM[:, wM < 1e-8].conj().T
assert P.shape == (128, 256)

A = [P @ (gammas[i] @ gammas[j] / 2) @ P.conj().T
     for i in range(16) for j in range(i + 1, 16)]
assert len(A) == 120
# rho(A)M = A M + M A^T ; C'(M) = -sum_a rho(A_a)(rho(A_a)(M))
def cprime(M):
    R = np.zeros(M.shape, dtype=complex)
    for Aa in A:
        R -= (Aa @ (Aa @ M + M @ Aa.T) + (Aa @ M + M @ Aa.T) @ Aa.T)
    return R.real

m = np.load(W + 'b1_module12_resid_max.npy')
f = np.load(W + 'b1_module12_resid_frob.npy')
assert np.all(m >= 0) and np.all(f >= 0), "merge incomplete"
from itertools import combinations
quads = list(combinations(range(1, 17), 4))
forms = np.load(W + 'b1_module12_forms.npy')

K = int(sys.argv[1]) if len(sys.argv) > 1 else 5
top = np.argsort(m)[-K:][::-1]
print("global max over all 1820 forms: entrywise =", float(m.max()),
      "frobenius =", float(f.max()))
for t in top:
    v = forms[t]
    Cv = cprime(v)
    r48 = np.linalg.norm((Cv - 48 * v).ravel())
    r64 = np.linalg.norm((Cv - 64 * v).ravel())
    r0 = np.linalg.norm(Cv.ravel())
    nv2 = float(np.vdot(v, v).real)
    print(f"idx={int(t)} quad={quads[t]} worker_fro={f[t]:.6f} "
          f"||v||^2={nv2:.6f} ||C'v-48v||_F={r48:.3e} "
          f"||C'v-64v||_F={r64:.3e} ||C'v||_F={r0:.3e}")
