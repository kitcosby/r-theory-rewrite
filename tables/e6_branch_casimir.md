# E6-branch Casimir table

Computed 2026-12-23 for comparison with Cory Brent's E8 > E7 > E6 work
(Crystal Prism / BERPC), at his invitation: the Casimir-projector analysis
previously run on the D8 (so(16)) branch, run instead against the E6 branch
with the E7 middle step.

**Grade: CHECKED** — exact rational arithmetic (Sage Weyl-character-ring
decompositions and Weyl-formula Casimir eigenvalues, cross-checked by an
independent Python/fractions computation; every dimension sum verified).
Single-system, not dual-engine proved. All execution ran inside the Lampy
distro through the math pipeline.

**Normalization:** simply-laced, long roots of length² 2,
C2(λ) = (λ, λ + 2ρ), (ω_i, ω_j) = (A⁻¹)_ij. In this normalization
C2(adjoint) = 2h∨. The D8 control in this normalization reproduces the
banked so(16) spectrum exactly (0 / 48 / 64), so the branches are directly
comparable.

## Decompositions

| branch | piece | decomposition | dim-sum |
|---|---|---|---|
| E6 | Sym²(27) | 27̄ ⊕ 351 | 27 + 351 = 378 ✓ |
| E6 | Alt²(27) | 351′ | 351 ✓ |
| E6 | Sym²(78) | 1 ⊕ 650 ⊕ 2430 | 1 + 650 + 2430 = 3081 ✓ |
| E6 | Alt²(78) | 78 ⊕ 2925 | 78 + 2925 = 3003 ✓ |
| E7 | Sym²(56) | 133 ⊕ 1463 | 133 + 1463 = 1596 ✓ |
| E7 | Alt²(56) | 1 ⊕ 1539 | 1 + 1539 = 1540 ✓ |
| D8 | Sym²(128) | 1 ⊕ 1820 ⊕ 6435 | 1 + 1820 + 6435 = 8256 ✓ |
| D8 | Alt²(128) | 120 ⊕ 8008 | 120 + 8008 = 8128 ✓ |

Branching of the E8 adjoint under E6 × A2 (dim-sum 248 ✓):
248 = (78,1) + (1,8) + (27,3) + (27̄,3̄).

## Three-branch comparison — the Sym² Casimir spectra

| branch | module | Sym² decomposition | C2 spectrum (value × multiplicity) | reduced ratio | singlet in Sym²? |
|---|---|---|---|---|---|
| D8 (so(16)) | 128 | 1 ⊕ 1820 ⊕ 6435 | 0 ×1, 48 ×1820, 64 ×6435 | 0 : 3 : 4 | **yes** (C2 = 0) |
| E7 | 56 | 133 ⊕ 1463 | 36 ×133, 60 ×1463 | 3 : 5 | no (singlet is in Alt²) |
| E6 | 27 | 27̄ ⊕ 351 | 52/3 ×27, 112/3 ×351 | 13 : 28 | **no** |

## Notes

- **The singlet is a D8-only feature of the symmetric square.** On the E6
  branch the invariant bilinear pairs 27 with 27̄, so it lives in 27 ⊗ 27̄,
  not in Sym²(27); what Sym²(27) contains instead is the 27̄ itself (the E6
  cubic invariant). A Casimir-projector story transplanted from so(16) to
  the E6 branch therefore has **two** projectors on Sym²(27), not three,
  and no zero-eigenvalue projector. On the E7 step the 56 is pseudoreal and
  the singlet moves to Alt²(56).
- The E6 spectrum is fractional (52/3, 112/3) where the D8 spectrum is
  integral (0, 48, 64) — a normalization-independent contrast: the ratios
  are 13:28 (E6) vs 3:4 among the nonzero D8 values, and no rescaling can
  put a zero eigenvalue into the E6 Sym² spectrum.
- Full per-representation Casimir values: `e6_branch_casimir.csv`.
