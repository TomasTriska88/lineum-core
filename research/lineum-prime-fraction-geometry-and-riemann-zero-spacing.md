# Prime-fraction geometry, wave descriptions, and Riemann-zero spacings in Lineum

**Status:** active (preregistered, not validated)  
**Version:** 0.1.50\
**Evidence cutoff:** 2026-12-19\
**Programme membership:** standalone; no inherited root programme is asserted  
**Repository / branch at registration:** `TomasTriska88/lineum-core` / `develop`  
**Prior HEAD:** `c03b9746f8b5867c35265ee79810433706eab3c7`  
**Confidence:** high in the elementary mathematical identities, low/unknown in any connection to Riemann-zero gaps or emergent Lineum outputs  
**Root scientific question:** Can a genuinely scale-consistent, independently predictive relationship connect prime-derived fractional geometric layers, spacing of nontrivial zeta zeros, and *uninjected* emergent spectral modes from the Lineum engine?

## Owner's original intuition (not a scientific finding)

The project owner proposes that fractions or decompositions associated with each prime may have a geometric length/structure that could "fit" within gaps between successive Riemann zeros, and that frequency, interference, and phase might explain why. The owner points to the 2D prime-grid intersections in Vlastimil Smeták's public presentation. **The owner's intent is not limited to base-10 repeating decimals**; earlier conversations about fractional expansions should not replace the actual prime-grid motivation. The objective is to learn about Lineum, not to establish priority for the presentation's author or to recreate an unrelated prime detector.

## Third-party research intake and boundaries

- **Public source actually discussed:** Vlastimil Smeták (lead author), Jiří Chlebníček and Boris Koštel (co-authors as credited on title slide), *Detekce prvočísel pomocí π*, video: https://www.youtube.com/watch?v=7ardq_YdtVQ; user-supplied screenshots of 80 video frames, inspected in discussion on 2026-11-22. This is **not** a complete video transcript or a review of unpublished material.
- **Rights holder / license:** slide copyright and redistribution license not established. Publicly discuss high-level mathematical facts, independent derivations, and source attribution; **do not copy or republish screenshots, slides, distinctive figures or equations as expressed in the presentation into public Core** until rights permit it. This report contains independently expressed mathematics rather than presentation text.
- **Prior provisional Git history (NOT on develop):** `research/smetak-pi-review-20261122`, with a source-description Markdown document, separate toy arithmetic/Fourier code and an 80-frame hash list. These prior commits are not evidence that the images themselves were saved in Git, nor that those calculations were independently rerun in this checkpoint. Keep that branch as provenance; do not silently promote its claims or copy restricted images.
- **External mathematics:** the Euler product for ζ(s) at Re(s)>1, 2D visibility/coprimality of integer lattice points (density 1/ζ(2)=6/π²), and the Riemann explicit formula relating zero ordinates and prime powers are established mathematical background, not Lineum discoveries. Accessible references: B. Green, *The Prime Numbers* (Oxford lecture notes), https://people.maths.ox.ac.uk/greenbj/papers/primenumbers.pdf ; J. C. Baez, *Riemann's explicit formula, one zero at a time*, https://math.ucr.edu/home/baez/mathematical/riemann_explicit_formula/riemann_explicit_formula.html .
- **Scope:** independent analytic arithmetic, toy grids, basic nulls and measurement-design preregistration only. No copying third-party implementation, no broad Lineum run, no Canonical Core change, no whitepaper promotion, no claim about real physical waves.

## Historical Lineum evidence and negative gates

The current `develop` whitepaper `whitepapers/3-ontology/hypotheses/03-ontology-hyp-zeta-resonance.md` (status on 2026-11-22: **CLOSED_NEGATIVE / AUDIT_FAILED_INTEGRABILITY_BLOCK**) records that early RNB/zeta positional alignment, including correlation 0.9842, was not established after controls. Its RZ-0 separable Hamiltonian produced integrable/Poisson behavior; tested RZ-1 nonseparable variants lost apparent GUE structure and failed random-weight controls at larger sizes. The tested Eq-12 coupling remains blocked. Related `whitepapers/2-cosmology/hypotheses/06-cosmo-hyp-law-transition.md` marks previous zeta/GUE overlays as look-elsewhere density artifacts. These failures remain binding **for those tested constructions**, not for every possible prime-related observable.

Core v1 is a 2D periodic numerical model with explicit equations and audited boundaries; the main whitepaper expressly excludes quantitative Riemann-zero correlations. The proposed fraction–gap bridge must not be manufactured by injecting primes, zero ordinates, spectral target frequencies, or trained matching into the Lineum state.

## Registered distinct candidate mechanisms (before any scoring)

- **G0 — direct fraction-to-gap tiling [untested]:** use the new uncovered area contribution of each successive prime `p`, `ΔA(p)=A_previous/p²` with `A_previous=∏_{q<p, q prime}(1−1/q²)`, as an intrinsic geometric quantity. Ask whether an *a priori* mapping to consecutive zero gaps exists. A mismatch of dimensions, indexing or arbitrary scale is a **non-identifiability** result, not a refutation of all connections.
- **G1 — repeat lengths of reciprocals [untested]:** if a base-`b` expansion `1/p` is used, measure its cycle period `ord_p(b)` when `gcd(p,b)=1`. Change base as a negative control; base-specific digit cycles alone cannot imply an intrinsic scale-free property of zeros.
- **G2 — Fourier geometry of divisibility grids [known identity; no scored Lineum test]:** a grid that selects coordinates divisible by `p` has a spatial Fourier mode lattice with fundamental period `p`, i.e. characteristic wavenumbers `2πk/p`. A Fourier representation is **not a traveling physical wave**, an emergence proof or a zeta zero.
- **G3 — arithmetic prime frequencies [established mathematical bridge; untested in Lineum]:** zeta's explicit formula uses contributions from prime powers with logarithmic `log p` phase structure. **`log(p)` and `1/p` are different frequency laws.** Determine what additional transform or operator (if any) could relate them; never quietly replace one with the other.
- **G4 — actual Lineum-native spectrum [deferred, closed historical formulations respected]:** select a spectral observable solely from the current engine, lock observer, normalization and seed before zeta comparison, then compare with shuffled/noise and appropriate Poisson/GOE/GUE nulls. This is **not** authorized merely by finding a toy correspondence.
- **G5 — conventional null and generic periodic masks [required controls]:** scrambled spacing, evenly spaced lattices, composite moduli and randomized prime-label assignments; they may reproduce visual regularity with no arithmetic signal.

## Frozen first-step protocol (analytic sanity check; no fit)

**Question:** Are the numerical objects proposed for "a fraction fitting in a zero gap" intrinsically comparable before any Lineum run?

1. Prime set, fixed before analysis: `P=(2,3,5,7,11)`. Compare exact finite grid densities `A_k=∏_{i≤k}(1−1/p_i²)` and uncovered increments `ΔA_k=A_{k−1}−A_k`. Calculate independently using (a) integer enumeration over a full period `L=2·3·5·7·11=2310` *per spatial axis if computationally practical* or a smaller valid subset with declared scope; and (b) algebraic inclusion–exclusion. A full 2310² Boolean grid is optional, not necessary for first-step reasoning.
2. Compare dimensionless prime-stage quantities with **no fitted free scale**; do not assign a prime index `k` to a zeta gap index `n` unless a causal, prespecified mapping is given. The existence of mathematical points in both sequences is not such a mapping.
3. For reciprocal periods use bases `b=2,10,12`; omit `p` when not coprime with a chosen base. If the digit period changes under a base change while prime geometry and zeta zeros stay fixed, classify **that decimal-period version** as coordinate dependent, without overgeneralization to grid fractions.
4. For log-prime versus reciprocal geometry, compare the first five normalized candidate frequencies `1/p` and `log(p)`; log and reciprocal trends are opposite. Record exact sample values but do not label this a test of Riemann alignment.
5. Real zeros: optional reference ordinates are `γ_1≈14.134725`, `γ_2≈21.022040`, `γ_3≈25.010858`; the first two gaps are about 6.8873 and 3.9888. Comparing them numerically to arbitrary fractions without a unit/scale and indexed matching rule cannot yield a valid scientific test.
6. **Pass for this checkpoint:** exact agreement of area algebra with independent integer counting, complete dimensional/scale/observer inventory and an explicit next noncircular test. **Fail:** mathematical inconsistency, ambiguous coordinate convention, or a reported "match" that requires retrospectively tuned scaling. **Not tested:** Lineum's wave dynamics or a zero-spacing mechanism.

**Minimal exact recipe, standard Python (no Lineum dependency):**

```python
from fractions import Fraction
from math import gcd, log

primes = (2, 3, 5, 7, 11)
remaining = Fraction(1)
for p in primes:
    removed = remaining / (p * p)
    remaining -= removed
    print(p, removed, remaining, 1 / p, log(p))
# For a p×p prime grid on integer coordinates 1..p, exactly
# one of p² sites has both coordinates divisible by p.
for p in (2, 3, 5, 7, 11):
    brute = sum(x % p == 0 and y % p == 0
                for x in range(1, p + 1)
                for y in range(1, p + 1))
    assert brute == 1
```

## Three-layer physical claim boundary

1. **Code:** no new Lineum observation is produced by this preregistration; known whitepaper audit exclusions and negative spectral history remain unchanged.
2. **Known mathematics / reality:** exactly defined prime factorizations, Euler products and Riemann zero ordinates are abstract numerical structures. A spatial Fourier decomposition is a descriptive identity, not a real-world electromagnetic or fluid mechanism.
3. **Open Lineum hypothesis:** emergent, non-injected field modes may have nontrivial relation to arithmetic spectra, but this remains **unresolved** without a dimensionally meaningful, independent observable and controls.

## Reopenable coverage, forbidden inference, and next checkpoint

All G0–G5 variants remain registered; G0/G1 are owner-motivated possible interpretations, G2/G3 are known mathematical baselines, G4 is a deferred empirical-scoring lane, G5 is the negative-control family. Historical RZ-0/RZ-1 negatives cannot be silently overwritten or "repaired" by changing the metric after seeing a desirable overlap.

This checkpoint does **not** claim a discovery, a prime decomposition law for Riemann gaps, a formal proof, a physical wave, or a corrected Lineum result.

**Next permitted step after verifying this report in Git:** run the frozen first-step numerical sanity checks, independently verify key counts by direct enumeration, append the exact results/limitations to THIS same report and commit them before considering any further experiment. If the check produces a material negative, preserve it and trigger the required owner-intuition gate before selecting a replacement mechanism. Canonical whitepapers stay unchanged unless a separately validated Lineum result passes their promotion gate.

**ClickUp:** one narrow search in workspace `90121717552` retrieved task `869ek96jb`, but its explicit prerequisite restricts a distinct future rank–trace Lineum-native audit. No task or status changes were made; this arithmetic preflight is not authorization to bypass that prerequisite. ClickUp mode = unsynchronized for this standalone programme.

## Executed checkpoint 1: finite-prime layers, coordinate dependence, and an independent integer control (2026-11-22)

**Report version:** 0.1.1  
**Execution environment:** isolated Python 3.13.5, Python standard library only; no repository checkout, no Lineum runtime, no source video processing during this run.  
**Frozen input:** P = (2, 3, 5, 7, 11), residue square 1..2310 in each coordinate, reciprocal digit bases 2, 10 and 12.  
**Execution command:** `python /mnt/data/.scratch/lineum-prime-fraction/sanity.py` in the disposable runtime. Script SHA-256 was `da1879a57f475b361439842fee853eca02d661d1fdb9295cb242acc87b10e36e`. The exact standalone reimplementation follows below; ephemeral paths are **not** required to repeat the result.

### Exact arithmetic results

Each prime layer `p` removes precisely those 2D points at which **both** coordinates are divisible by `p`. At a complete period, its independent area fraction is `1/p²`. Inclusion/exclusion gives the following *incremental fractions*; these are exact rational numbers, **not** a decimal expansion of `1/p`:

| Newly added prime | Fraction of whole plane newly covered | Fraction still uncovered |
| ---: | ---: | ---: |
| 2 | 1/4 | 3/4 |
| 3 | 1/12 | 2/3 |
| 5 | 2/75 | 16/25 |
| 7 | 16/1225 | 768/1225 |
| 11 | 768/148225 | 18432/29645 |

The combined grid repeats after 2310 integer steps on each axis. Of its `2310² = 5,336,100` points, precisely **3,317,760** remain uncovered.

**Independent check:** direct integer enumeration over every pair of 2310² lattice coordinates produced 3,317,760, independently matching the Chinese-remainder/counting identity `∏(p²−1)=3,317,760`. These checks agree *exactly*, without a graph, fitting or numerical tolerance.

The same checkpoint recomputed the visible presentation's finite-grid counts by a separate Euler-totient sieve:

- `N=5000`: **15,200,915** coprime ordered-coordinate pairs, exactly the slide count.
- `N=20,000`: **243,180,791** pairs, whereas the supplied slide shows **243,180,790**; the unexplained difference of **one** can arise from pixel coordinate/boundary convention and is not proof of an error in the author's construction. It is a reconciliation item, not new mathematics.

The density `18432/29645≈0.62175746` for only the first five prime layers is expected to exceed the all-prime limit `6/π²≈0.60792710`. The observed sequence is the classical finite Euler product, not evidence of a new Riemann-zero-spacing law.

### Reciprocal digit-period coordinate control

For `1/7`, the repeating period is **3** digits in base 2 and **6** digits in base 10; for `1/11`, it is **2** digits in base 10 but **1** digit in base 12. These are calculated multiplicative orders `ord_p(b)`. Therefore **a specific decimal (or other fixed-base) digit-cycle length is not a base-invariant physical or zeta-gap length**. This is a bounded negative for *G1 if interpreted as a base-independent digit-period identity*. It does **not** falsify the owner's geometric fractional-layer intuition G0.

### Different meanings of frequency (important anti-conflation)

For the first primes `2,3,5,7,11`, spatial divisor-grid scales `1/p` are `0.5,0.333333,0.2,0.142857,0.090909`, whereas the prime frequencies used in zeta explicit-formula phases `log p` are `0.693147,1.098612,1.609438,1.945910,2.397895`. The former decrease as p grows while the latter increase. **No single positive scale factor maps these two ordered sequences term by term.** A nonlinear transform or newly defined operator must be stated explicitly before suggesting they represent the same physical rhythm.

For reference, the first two nontrivial-zeta-zero gaps from standard published ordinates are `γ₂−γ₁≈6.8873144970` and `γ₃−γ₂≈3.9888179414`. The present test **did not** pair prime fraction `k` with zeta gap `k` or optimize a fit. There is not yet a defensible shared unit, indexing rule, prediction or null distribution that would make such a "fraction fits the gap" claim falsifiable.

### Standalone verification code (standard Python)

```python
from fractions import Fraction
from math import gcd, log, pi, prod

P = (2, 3, 5, 7, 11)
remaining = Fraction(1)
for p in P:
    new_coverage = remaining / (p * p)
    remaining -= new_coverage
    print(p, new_coverage, remaining)

L = prod(P)
direct = 0
for x in range(1, L + 1):
    factors = [p for p in P if x % p == 0]
    direct += sum(
        all(y % p != 0 for p in factors)
        for y in range(1, L + 1)
    )
crt = prod(p * p - 1 for p in P)
assert direct == crt == 3_317_760
assert remaining * L * L == crt

def period(p, b):
    if gcd(p, b) != 1:
        return None
    v = b % p
    n = 1
    while v != 1:
        v = v * b % p
        n += 1
    return n

assert period(7, 2) == 3 and period(7, 10) == 6
assert period(11, 10) == 2 and period(11, 12) == 1
print("period controls:", period(7, 2), period(7, 10),
      period(11, 10), period(11, 12))

N = 20_000
phi = list(range(N + 1))
for p in range(2, N + 1):
    if phi[p] == p:
        for k in range(p, N + 1, p):
            phi[k] -= phi[k] // p

def coprime_pairs(n):
    return 2 * sum(phi[1:n + 1]) - 1

assert coprime_pairs(5_000) == 15_200_915
assert coprime_pairs(20_000) == 243_180_791
print("finite grid controls:", coprime_pairs(5_000),
      coprime_pairs(20_000))
print("finite density:", float(remaining), "all-prime limit:", 6 / pi**2)
print("prime scale directions:", [(p, 1 / p, log(p)) for p in P])
```

### Independent-check scope, adversarial review and verdict

- Integer enumeration versus a CRT product is an independently implemented exact count. The totient sieve is a separate known-identity check of the finite-grid slide values.
- This is **not** a statistical randomization test. It establishes arithmetic consistency, not causal emergence, not a spectral fit and not evidence for a Lineum universe.
- The arbitrary orientation and coordinate origin of a rendered grid are observer choices; the residues, density and counting identities are intrinsic to the explicitly selected integer-coordinate construction, not to every possible geometry.
- The 20,000-side count mismatch remains unresolved pending boundary and pixel-coordinate conventions.
- **G0:** open/untested as a zero-gap mapping; **G1:** fixed-base digit-cycle interpretation is not coordinate independent; **G2:** known Fourier identity, not a new result; **G3:** known log-prime arithmetic oscillations, not yet linked to a geometric operator here; **G4:** deferred genuine Lineum-native evidence; **G5:** controls still required before any scored fit.
- **Local verdict:** supported_within_tested_domain for the exact prime-layer counts; unresolved for a geometrically defined zero-gap connection; no claim about actual Lineum output.
- **Canonical impact:** the existing Zeta–RNB negative audit stays closed; no whitepaper or engine change is justified.
- **Root-programme relationships:** independent of continuous-source cosmology; related arithmetic/spectral motif does not grant membership in that programme. No cross-programme physical equivalence is claimed.

**Next authorized scientific checkpoint:** define a base-independent length/phase observable from the *2D intersection geometry*, and derive an explicit **non-fitted** prediction (including which zeta-gap index, which normalization and what would constitute a failed prediction) before touching Lineum data. Predeclare shuffled/composite/Poisson-like controls. Do **not** re-use earlier RZ-0/RZ-1 operators or silently reopen Eq-12. If this definition cannot be made without target-dependent tuning, record a bounded non-identifiability result and open the owner-intuition failure gate rather than trying random scales.

**Persistence receipt:** this complete standalone method, results and interpretation are being retained directly as ordinary Git Markdown; the original presentation screenshots are not embedded or redistributed.

## Checkpoint 2 — geometric two-point spacing: frozen protocol (2026-11-22)

**Status:** preregistered; no checkpoint-2 computation has been performed at this Git checkpoint.  
**Version:** 0.1.2 (protocol only)  
**Purpose:** construct a *base-independent geometric spacing observable* from the finite prime layers that does not assume a prior connection to zeta zeros. Distinguish scalar Euclidean distance from divisibility-dependent separation **before** any numerical comparison to Riemann zeros or Lineum states.

### Fixed geometry and exact prediction

Use the first four primes `P=(2,3,5,7)`, giving full period `L=210`, grid size `N=L²=44,100`, coordinate residues `x,y∈{0,...,209}` with periodic wrap, and binary occupancy

`M(x,y)=∏_{p∈P}(1−1_{p|x and p|y})`.

For a fixed displacement `h=(a,b)`, define two-point joint-occupancy count

`T(a,b)=Σ_{x=0}^{209} Σ_{y=0}^{209} M(x,y) M((x+a) mod L,(y+b) mod L)`.

Preregister the independently derived, *exact* Chinese-remainder prediction

`T(a,b)=∏_{p∈P}[p²−2+1_{p|a and p|b}]`.

Reason: modulo each `p`, two forbidden residue pairs, `(0,0)` and `(−a,−b)`, coincide iff both displacement coordinates are divisible by `p`. This equation is an ordinary consequence of divisibility and the Chinese remainder theorem, **not a new physical or mathematical theorem**.

**Fixed displacements**, all selected before executing: `(0,0),(1,0),(2,0),(3,4),(5,0),(6,0),(30,0),(210,0)`. Pair `(3,4)` and `(5,0)` has equal Euclidean distance `5`, but `5` divides both components of only the second shift; if geometric autocorrelation differs, it exposes arithmetic rather than merely radial spacing.

### Controls, decision and limitations

- **Independent primary check:** (i) explicit enumeration of the entire `210×210` grid with periodic wrap using integer modular arithmetic; (ii) separate prime-factor product count above. Require **exact integer agreement for every fixed shift**.
- **Null control:** preserve the same count of occupied sites, randomly permute all `44,100` positions for `100` independent permutations using random seed `20261122`. For every nonzero displacement modulo 210, the exact randomized-layout expected count is `K(K−1)/(N−1)` (`K=ΣM`). Use permutations only as a qualitative demonstration; do not infer novel arithmetic discovery from their difference.
- **Symmetry:** `T(a,b)=T(b,a)=T(−a,−b)`. Also compare `T(3,4)` and `T(5,0)` as a matched-distance counterexample to a purely radial spacing function.
- **Pass:** all exact arithmetic identities agree, and known symmetries hold. **Failure:** mismatched integer counts or violated symmetry means an implementation or derivation problem; preserve it before proceeding. **No new zeta claim on either outcome.**
- **Nondimensionalization and falsifiability gate:** the finite periodic 2D field yields displacement-indexed counts, not an ordered scalar sequence `γ_{n+1}−γ_n`. No unique zero index `n`, mapping of a 2D shift to a 1D gap, or unit conversion follows from the construction. Any future bridge must explicitly and **before fitting** state the invariant scalar extraction, index mapping and predicted tolerance, then test out-of-sample against shuffled/composite and Poisson/GOE/GUE-relevant controls. Do not retrofit free scales to apparent matches.
- **Predeclared outcome classification:** exact verified geometry supports only G0/G2 as arithmetic reference observables; inability to identify a unique gap-mapping constrains this *specific direct-tiling proposal*, not all possible emergence or spectral hypotheses. If a material negative is verified, document the scope and use the owner's mandatory non-leading intuition gate before replacing the mechanism.

**Source-priority comparison:** M. Baake, U. Grimm and D. H. Warrington, "Some remarks on the visible points of a lattice", *J. Phys. A* **27** (1994), 2669–2674, https://pure.uva.nl/ws/files/2898658/508_5280y.pdf; M. Baake, R. V. Moody and P. A. B. Pleasants, "Diffraction from visible lattice points and k-th power free integers", *Discrete Mathematics* **221** (2000), 3–42, https://arxiv.org/abs/math/9906132; M. Baake and C. Huck, "Ergodic properties of visible lattice points" (2015), https://arxiv.org/abs/1501.01198. These works show that lattice autocorrelation and diffraction were previously studied. No novelty claim is permitted.

**Execution gate:** commit and verify this frozen protocol first; run the smallest independent check locally; then record exact outputs, code and interpretation back into this same authoritative report before any next lane.

## Checkpoint 2 — retained result and owner-interpretation gate (2026-11-22)

**Report version:** 0.1.3, append-only result checkpoint.  
**Execution classification:** isolated, preregistered toy arithmetic test; **not** a Lineum-engine run, a Riemann-zero gap match or a physical demonstration.  
**Runtime:** Python 3.13.5, NumPy 2.3.5 (local runtime; the repository's `requirements.txt` specifies NumPy <2, so this was **not** an environment-conformant full Core regression).  
**Executed code:** `/mnt/data/.scratch/lineum-prime-fraction/autocorr_20261122.py` (disposable scratch original SHA-256 `5514833c55826d1f0e4e0aa06127dc8ea590798d66aac16cb62a7c1494f1f8af`); locally retained output SHA-256 `30f741270a0cb1e493583699a2953c86e61c6af0f61bfdb4f5021e4b83e448af`. These hashes are **provenance only**, not evidence of a Git-committed scratch artifact. An executable standalone reconstruction appears below, so no scratch file or chat state is needed to rerun the science.

### All exact shifts: independent CRT vs direct grid enumeration

The 210×210 mask has `N=44,100` total positions and `K=27,648` surviving positions. Pair counts are over **all** periodically wrapped grid positions; they are not nearest-neighbor distances.

| Shift (a,b) | Distance in grid steps | Exact prime-factor prediction | Direct counted pairs | Fixed-occupancy shuffled control mean, 100 runs |
| --- | ---: | ---: | ---: | ---: |
| (0,0) | 0 | 27,648 | 27,648 | self-overlap, not shuffled |
| (1,0) | 1 | 15,134 | 15,134 | 17,331.09 |
| (2,0) | 2 | 22,701 | 22,701 | 17,325.92 |
| (3,4) | 5 | 15,134 | 15,134 | 17,326.27 |
| (5,0) | 5 | 15,792 | 15,792 | 17,334.50 |
| (6,0) | 6 | 25,944 | 25,944 | 17,335.89 |
| (30,0) | 30 | 27,072 | 27,072 | 17,342.05 |
| (210,0) | 210 ≡ 0 modulo period | 27,648 | 27,648 | self-overlap, not shuffled |

Analytic random-shuffle expectation for any nonzero shift modulo 210 is `K(K−1)/(N−1) = 17333.36937345518` pairs; finite empirical means fluctuate around it. All **eight** independently calculated exact counts matched direct enumeration with zero discrepancy. Axis-exchange and sign-reversal identities also passed. Each of 100 random permutations used RNG seed `20261122` and preserved K.

**Key geometric observation (mathematical, not novel):** shifts `(3,4)` and `(5,0)` have exactly equal Euclidean length `5`, yet one has **15,134** coinciding surviving-point pairs and the other **15,792**, a difference of **658**. An arithmetic grid therefore "remembers" number divisibility *in addition to* geometric distance. Shifts aligned with multiples of 2 and 3 yield much larger coincidences. This precisely verifies a **number-theoretic spacing fingerprint**, not actual wave propagation. Randomized masks do not preserve that particular fingerprint, as expected.

### Independent exact derivation (why those numbers must occur)

For every prime `p` there are `p²` coordinate residue pairs. Two translated masks forbid two residue pairs unless the displacement is divisible by p **in both coordinates**, in which case the forbidden pairs coincide. Thus the number of allowed residue pairs is exactly `p²−2+I(p|a and p|b)`. The Chinese remainder theorem makes the prime factors independent over one complete period, giving the exact integer prediction. The equal-distance difference specifically changes the p=5 factor from 23 to 24:

`T(3,4)=(4−2)(9−2)(25−2)(49−2)=15134`  
`T(5,0)=(4−2)(9−2)(25−1)(49−2)=15792`.

This derivation is methodologically independent of the direct full-grid count, but both intentionally use the same grid definition.

### Fully reproducible executable check (Python + NumPy)

The source below implements the fixed inputs, exact predictions, direct grid counting, symmetry checks, randomized fixed-occupancy controls and diagnostic means. It is a compact independently readable reproduction of the actual procedure; the original disposable scratch file is not a durable dependency.

```python
import math
import numpy as np

P = (2, 3, 5, 7)
L = math.prod(P)
SHIFTS = ((0, 0), (1, 0), (2, 0), (3, 4),
          (5, 0), (6, 0), (30, 0), (210, 0))
SEED = 20261122
N_NULL = 100

coords = np.arange(L)
grid = np.ones((L, L), dtype=bool)
for p in P:
    grid &= ~((coords[:, None] % p == 0) &
              (coords[None, :] % p == 0))
K = int(grid.sum())
assert grid.size == 44100 and K == 27648

def predicted(a, b):
    return math.prod(p*p - 2 + int(a % p == 0 and b % p == 0)
                     for p in P)

def counted(mask, a, b):
    return int(np.count_nonzero(
        mask & np.roll(mask, (-a, -b), axis=(0, 1))))

for a, b in SHIFTS:
    result = counted(grid, a, b)
    assert result == predicted(a, b)
    assert result == predicted(b, a)
    assert result == predicted(-a, -b)
    print((a, b), math.hypot(a, b), result)

rng = np.random.default_rng(SEED)
nonzero = [(a,b) for a,b in SHIFTS if a % L or b % L]
controls = {h: [] for h in nonzero}
for _ in range(N_NULL):
    null_mask = rng.permutation(grid.ravel()).reshape(L, L)
    assert int(null_mask.sum()) == K
    for a, b in nonzero:
        controls[(a,b)].append(counted(null_mask, a, b))
print("random-shuffle analytic mean", K*(K-1)/(grid.size-1))
for shift in nonzero:
    print("null", shift, float(np.mean(controls[shift])))
```

**Execution command in a compatible local environment:** `python autocorr_20261122.py` (using the inline code as the file body). No full repo test suite, formal prover, laboratory hardware or actual Lineum numerical solver was executed. Repository dependency mismatch is declared rather than concealed.

### Verdict, limitations, and exact next gate

1. **Geometry identity: supported_within_tested_domain.** Divisibility creates objectively different 2D pair-coincidence statistics even for equal scalar separation. This is known number theory, not a new discovery by Lineum or proof of presentation originality.
2. **Original owner "fraction fits zero gap" proposal: unresolved.** A 2D vector displacement produces arithmetic pair counts; the Riemann-zero data are a scalar **ordered sequence** of positive real gaps. The construction contains **no unique rule** selecting which vector, which zero index `n`, or which dimensionless scaling represents a particular gap. A non-fitted `n`-indexed prediction is therefore *not identifiable from these inputs alone*. This is a specific **methodological negative at the preregistered mapping gate**, not a mathematical proof that no other bridge exists.
3. **Random controls:** all null permutations show counts centered around the fixed-occupancy expectation, not the grid's prime-divisibility-specific sequence; the control verifies only deliberate arithmetic structuring, not statistical resemblance to zeta zero gaps, GUE or emergent fields.
4. **Riemann/Lineum scientific claims: unchanged negative/open.** No zero-gap matching was scored; no Lineum trajectory was measured; RZ-0 and RZ-1 closed-negative remain closed; Eq-12 stays blocked. Spectral analogies in the 1994/2000 visible-lattice literature predate this work.
5. **Whitepaper handoff:** no promotion now. The existing negative Zeta–RNB whitepaper already correctly quarantines overstrong claims; if a *later independently discriminating* result genuinely changes it, promote only the bounded verified claim with full provenance. Do not update the whitepaper with this arithmetic-only demonstration.
6. **Owner intuition gate:** the preregistered direct scalar-gap mapping cannot be specified without arbitrary choices. Stop mechanism selection and parameter fitting here; request the project owner's **non-leading, plain-language** intuition about how the 2D geometrical pattern should correspond to a concrete 1D sequence of zero gaps. The user's own picture must be captured in this report *before* a different proposed bridge is selected or run.
7. **Next permitted action:** wait for the owner's answer to the mapping question; then freeze its operational interpretation and the smallest fair discriminator (including non-prime/composite and shuffled controls) as the next report version, without modifying Lineum engine code or canonical whitepapers.

**Research integrity:** this result is the expected consequence of an explicitly constructed prime mask and is entirely consistent with pre-existing literature on visible lattice points and diffraction. It does not establish the existence of a naturally prime-coded geometric carrier in the physical universe.

## Checkpoint 3 — the November 2026 AI-assisted RH proof, source audit and Lineum-first decision

**Report version:** 0.1.4; **evidence cutoff:** 2026-11-22, after 04:35 UTC.  
**Status:** documented source verification and research direction decision; *no new mathematical, Lineum-simulation, or formal proof execution in this checkpoint*.

### Owner answer to the previous intuition gate

The owner **does not have a concrete rule** that maps a 2D prime-grid displacement to a particular 1D zeta-zero gap. The owner's requirement is explicit: **research must benefit the Lineum engine itself**, and the original news article about the Anthropic/Claude Riemann-hypothesis proof must remain part of the evidence base. The earlier external prime-grid presentation is a possible arithmetic/geometric reference, **not the controlling research objective**. This answer resolves the prior owner question without manufacturing a geometric mapping or treating the absence of one as owner failure.

**Decision:** retain G0/G1 as dormant, explicitly unresolved *candidate* mathematical mappings; discontinue unguided searching for visually impressive prime-grid/zero alignments. Refocus on non-circular, source-blind **Lineum-native** observables after the already declared causal-physics prerequisite. Do not change the current equation or reopen previously falsified RZ-0/RZ-1 operators from analogy alone.

### Mandatory external source intake: original news, released proof, independent verification

1. **Original requested Czech news source:** Root.cz, "Matematik z Anthropicu s pomocí AI údajně dokázal Riemannovu hypotézu," https://www.root.cz/zpravicky/matematik-z-anthropicu-s-pomoci-ai-udajne-dokazal-riemannovu-hypotezu/ . Inspected on 2026-11-22 through its search-indexed headline and excerpt; direct full article fetch was not accessible. The indexed report says Levent Alpöge announced a Claude-assisted proof and that independent verification remained outstanding **at the time of the article**. Its cautious headline must not be mistaken for the status on 22 November.
2. **Author announcement:** Levent Alpöge, *A remark*, 2026-11-20, https://alpo.ge/remark.pdf . Public primary source identified and independently reported; the formal proof is distributed as a large Lean archive linked by the author. No source archive has been downloaded, imported, modified or independently checked in Lineum. The reported extension covers the generalized Riemann hypothesis for **Dirichlet L-functions**, not every conceivable automorphic L-function.
3. **Current authoritative verification:** Lean and Mathlib communities, "Lean verification of the Riemann Hypothesis," joint statement **2026-11-21 13:55**, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ . They explicitly certify the statement and proof, reporting: a correct Mathlib RH target; successful compilation of the large Lean development; independent tools verifying that the proved statement matches Mathlib's RH; acceptance of the raw proof by multiple independently implemented checkers. This is stronger evidence than the older unverified-news framing. We have inspected the *statement of verification*, not reproduced its computation ourselves.
4. **Independent technical receipt:** Andrew Sutherland (MIT), "RH Lean proof: verification files," updated **2026-11-22 04:35 UTC**, https://math.mit.edu/~drew/grh/ . Reports 175,187 modules compiling, only three standard foundational axioms, independent kernel checks (`nanoda`, `con-leche`), successful theorem-statement comparison, and a byte-identical proof export from an independent sandboxed build. It also lists several long-running additional checks and a nondeterministic naming artifact in one compiled module that does **not** affect the proof export. This is an audit by the named independent investigators, not a run by Lineum.
5. **Human-readable, still-developing exposition:** Michael Rubinstein and collaborators, "The Alpöge–Claude proof of the Riemann hypothesis explained for the Riemann zeta function," working draft **2026-11-21**, https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper.pdf . The document explains the path from an arithmetic inequality involving primes to the RH and clearly labels substantial subarguments that are still *quoted* from the certified Lean code rather than independently established in its prose. An incomplete human-language exposition does not negate the separately checked formal proof.

**License/provenance boundary:** All five are publicly accessible sources (the full Root article was not directly retrievable). The original slide presentation and source-code archive have **no established republication license in this review**; the news article and proof text are also not licensed for copying here. Permitted use in this report: independently formulated public factual review, external citations, and methodological comparison. Explicitly excluded: storing third-party news/proof/Lean files, copying distinctive technical code, reprinting slides, or implying that permission follows from public availability. No external binary or complete source document was retained, so a retained-file hash is **not applicable**. Target: this public `lineum-core` research report only. External licence, trademark, priority, and attribution issues remain open for any future copying or implementation reuse.

### What the proof establishes and what it does NOT establish for Lineum

**Formal mathematics, independently certified:** the nontrivial zeros of the Riemann zeta function have real part 1/2 (for the precisely stated Mathlib theorem); the Lean archive also contains separately checked Dirichlet-L generalizations. These mathematical results now have much stronger independent verification than was available to the earlier Root.cz article.

**Not established by RH itself:** exact individual spacings between zero ordinates, a particular GUE/random-matrix statistical law, a geometrical packing of the author's prime-grid fractions into zeta-zero gaps, a physical wave carrier, or any connection to Lineum field dynamics. A theorem about **where zeros lie horizontally** is not a theorem about **how far apart consecutive zeros are vertically**. Historical spectral-overlap negatives in the Lineum whitepapers are therefore **not overturned** by certification of RH.

**Reasonably transferable research method, NOT an imported physics mechanism:** isolate the exact proposition; check whether measurements correspond to that proposition; verify relevant algebraic invariants independently; compare against controls and inspect whether a result merely reflects the construction. The proof literature's use of rank, trace, inequalities, bounds and exact statement matching motivates a measurement protocol, but **does not authorize copying the 17-million-line Lean development or claiming that these quantities are physically explanatory for Lineum**.

### Practical Lineum benefit and decision hierarchy

**Priority A — correctness of the engine's own predictions:** only a Lineum-native signal can establish a mechanism. Use a controlled comparison of the current slow `phi` state against zeroed/reset, frozen and spatially shuffled `phi`, with the fast field held fixed, and compare conservation/source accounting and persistence. This tests whether the internal physics carries reproducible information, which is useful to Lineum **even if no Riemann connection exists**.

**Priority B — if A yields a bounded result:** audit a rank/trace/spectral diagnostic *derived solely from actual Lineum trajectories*, with exact definitions, blinded choices, synthetic checks, shuffled and appropriate random-matrix controls, and scale/seed robustness. Its value is to distinguish genuine dynamics from observer artifacts; zeta-zero comparisons remain **held out**.

**Priority C — optional arithmetic bridge only after B:** test predeclared fraction-grid, `log(p)`, and zero-gap predictions as *external benchmarks*, with composite-modulus, base-change and randomized controls. A visual match, high correlation of sorted data, or the newly certified mathematical RH is **not** enough to promote a physical claim.

**Task and authorization gate:** on 2026-11-22, read-only ClickUp task `869ek96jb` ("Preflight: Lineum-native rank–trace spectral audit") remained **to do** with an explicit condition: do not start until the slow-medium causal `phi` ablation P4 in `869dpg9hb` has a bounded result. The parent `869dpg9hb` also displayed **to do**; this is *not by itself a proof* that its particular P4 substep is incomplete, but completion of the prerequisite was **not verified**. No scored Lineum run, task update, or change to task priority is authorized by this source audit. `ClickUp mode = read-only / no synchronization write`.

### Evidence classification, contradiction ledger and next permitted action

- **Source finding:** independently published Lean and Mathlib certification supersedes the Root article's early "not yet independently checked" wording *as of 21 November 2026*. This is an external mathematical result, **not** a Lineum experimental outcome.
- **Previously retained toy grid results:** still arithmetically true, but do not establish novelty or relevance to RH zero spacing. The earlier direct fraction-to-gap gate remains unresolved, not disproven for all mechanisms.
- **Owner reply:** no concrete geometric mapping; do not ask the owner to invent one. Shift attention to testable, useful Lineum-native behavior and retain the article as a permanent cited source.
- **Existing negative evidence:** `whitepapers/3-ontology/hypotheses/03-ontology-hyp-zeta-resonance.md` and `whitepapers/2-cosmology/hypotheses/06-cosmo-hyp-law-transition.md` remain negative/quarantined for tested zeta-alignment formulations. No whitepaper claims or engine code are promoted from this checkpoint.
- **Next permitted action:** retrieve the precise P4 `phi` ablation result, if it has since been recorded in the canonical Lineum report/task; verify its input/output/checkers and prerequisites. If absent, support that existing causal programme rather than initiating a premature Riemann spectral run. If present and independently checked, preregister a narrowly scoped Lineum-native rank/trace preflight under the already existing ClickUp task. The external prime-grid and verified RH remain reference/control evidence, not input data injected into the solver.
- **No new experiments, tests, Lean proof checks or production changes** in this checkpoint; only primary-source verification, current task-state reads and Git documentation. Full repository tests were not run for this documentation-only amendment.

## Checkpoint 4 — cross-project inspiration boundary (2026-11-22)

**Report version:** 0.1.5; **classification:** owner-directed research constraint and privacy-safe methodology handoff only; **not** a simulation, numerical discovery, algorithm port, experiment acceptance or change of the next execution gate.

**Owner directive:** When investigating Lineum's intrinsic physics, regularly reconsider useful *generic scientific lessons* from the newest separate Lina EI Grid development, not just prime-grid artwork or external Riemann-hypothesis methods. This is an ongoing **methodological inspiration** requirement, not authority to treat the application Grid as the Lineum Engine, or to equate their governing dynamics.

**Source and confidentiality boundary:** The separate Grid's repository was inspected read-only in its current development context as of this checkpoint. That source and its engineering evidence are **private** and were not publicly relicensed or made a Core dependency. Accordingly, this public report intentionally **does not include private code, file names, commit identities, unique implementation details, raw observations, numerical outcomes, issue content, runtime identities or direct links to the private repository**. The general scientific ideas below are independently intelligible from standard computational-field practice and are *not* claimed as public evidence from the private project.

**Relevant generic physics and testing principles to consider in Lineum, without changing its equation:**

1. Distinguish local propagation, bidirectional transport, reflection and damping through actual conserved quantities and boundary checks; separate a visually appealing interference pattern from transport or a propagating signal.
2. Distinguish short-lived field perturbations from slowly retained state or history dependence using *same subsequent input, different controlled prior histories*; quantify the response before a later consequence and after it, rather than inferring causality from a final image.
3. Use explicit nonlinear interaction and finite-resource / energy accounting as independent falsifiers, not as permission to infer emergence. Compare additive and joint inputs with calibrated equal-energy controls.
4. Require genuine *functional prediction* beyond trivial baselines, with frozen, reset, shuffled and source-off controls, multiple initial conditions, grid resolutions and timesteps. A strong physical response alone does not establish useful learning or a prime-number law.
5. Keep the mathematical 2D prime-mask Fourier identity separate from dynamically propagating field modes. Never preload prime masks, prime labels, zeta zeros, or task-specific answers into the Lineum Engine and then call the resulting structure spontaneous.

**Practical test-selection consequence:** A later Lineum-native spectral observer should first pass a transport/memory/causal-control audit under its *own current* equations and source accounting. The existing prerequisite in the operational task—a bounded slow `phi` ablation—remains in force. No unverified cross-project inspiration can bypass it. Only after this prerequisite and an independently preregistered Lineum-native observable are supported would it be meaningful to test external prime-fraction or Riemann-zero distributions against proper nulls.

**Evidence classification:** This is a documented **research design guardrail**, not evidence that Lineum already implements, reproduces, or benefits from a private application's recent mechanisms. No technical material was transferred between repositories. No whitepaper change, Core code modification, new test or private repository mutation occurred. The previous numerical and negative Lineum conclusions remain unchanged.

**Whitepaper handoff:** retain as non-canonical inspiration; no wording eligible for whitepaper promotion until independent Lineum-only evidence is produced. **Next permitted action remains unchanged:** first verify the existing slow-field causal-ablation prerequisite and its retained result; otherwise do not launch the blocked rank/trace or zeta-matching lane.

## Checkpoint 5 — current Core slow-field source audit and prerequisite verification (2026-11-22)

**Report version:** 0.1.6. **Classification:** read-only source and existing-evidence audit, with a bounded current-code observation and an explicitly unresolved upstream evidence gate. **No scientific experiment, test run, or solver change was performed.**

### Why this inspection matters

The next Lineum-native spectral experiment should not start from the appealing prime-grid or another application's wave analogy: its own slow-state causal contrast must first be interpretable. Following the existing preregistration, we inspected the **actual public Core source** and its existing test, rather than assuming similar terminology implied the same physics.

**Pinned public code evidence:** `lineum_core/math.py`, blob `bb877021810691223a0eb960a45493a2e351112a` on `develop`. Existing regression `tests/test_rd0_phi_time_scaling_candidate.py`, blob `b42852dd44c00c90f04f65626d85b57ba9bb4a98`. These are **source reads, not test executions**.

### Three actual implementation constraints (not new physical discoveries)

**1. A disabled slow-memory update is not a disabled slow-memory influence.**

`CoreConfig.use_mu` defaults to `False`, and the **write/update** of `mu` is conditional on `cfg.use_mu` (NumPy implementation approximately lines 426–436; PyTorch implementation approximately 709–719). However, **both** numerical paths first load the supplied `mu` state (defaulting to zero only when it is absent) and always compute `drift_multiplier = 1 + mu` *before* using that multiplier in the `phi`–`psi` interaction and gradient flow (NumPy lines 344–385; PyTorch lines 503–539). Therefore a **nonzero supplied** `mu` may continue to affect future `psi` with `use_mu=False`; this setting is a freeze of the update path, **not** necessarily a causal removal/zeroing of the `mu` field. The previous scope requiring frozen, erased and spatially shuffled controls is substantively justified by this code fact.

**2. The legacy `phi` diffusion rule depends on update count unless the opt-in scaling is selected.**

`CoreConfig.phi_diffusion_scales_with_dt=False` by default (line 218). Both NumPy and PyTorch compute `phi_diffusion_step_scale = cfg.dt if cfg.phi_diffusion_scales_with_dt else 1.0` (NumPy lines 413–423; PyTorch lines 676–686). The existing RD-0-C1 test encodes this flag's default and a timestep-refinement comparison. **Before** interpreting a `phi` spectral property as robust under `dt` refinement, a frozen comparison must distinguish the legacy update-count effect from the opt-in time-scaled path. The present audit does not claim which path should become canonical.

**3. A cross-backend comparison must isolate cap/overflow semantics.**

The inspected NumPy path directly clips `phi` into `[0, phi_cap]` (line 424). The PyTorch path includes an opt-in/default overflow-fold branch selected by `fold_scope/fold_mode` (approximately lines 688–707), so a saturated run can differ in its negative-overflow response. This matters **only where the relevant fold/cap branch activates**; it is not evidence that ordinary unsaturated trajectories disagree. P4 must freeze backend, cap/fold settings, cap-hit telemetry and identical initial fast state to prevent an unnoticed change of numerical regime.

### Status of the upstream causal experiment

**Authoritative programme gate:** the independently versioned public programme continuity ledger `research/foundations/lineum-root-programme-continuity-and-impact-ledger.md`, blob `5304874451caf32313ad0e8e3c59e53958698d79`, labels **P4 slow-medium causal ablations `open_and_conservative_mu_null`** (2026-07-31 record). The current restricted operational task still describes P4 as the prior condition for a future rank/trace diagnostic, rather than providing a verified completed P4 receipt. The parent programme task also remains open; a task's status is not sufficient by itself to establish that every individual substep was or was not run.

**Retrieval limitation:** the programme's 67,002,835-byte root report (blob `3fba3925553cd5596e46c02fa35d1db91523537d`) and a 93,223,385-byte related `phi` report (blob `554fb4a54454852248f53a6d4b43274e6aae0e1e`) exceed the available connector's direct full-content limit; `fetch_file` returned empty textual content for these files and their full blob export was rejected for size. A local Git remote was not reachable from the present compute container. **Therefore an exhaustive historical assertion that P4 never ran is prohibited.** No retained, independently checked P4 output was established in this checkpoint, and the operational *entry gate remains closed*. Older smaller P2-recovery and `mu`/`phi` reports were retrievable only as historical context, not as substitutes for a current source-pinned P4 result.

### Locked next useful action and claim boundary

1. Recover the **exact retained** P2/C0 baseline and current programme state through a byte-faithful local Git checkout capable of reading the large root report; reconcile existing C0/P3/P4 evidence before any new physics run. Do not create approximate replacement input or silently re-run history under changed controls.
2. If P4 already has a bounded, independently checked result, register its code SHA, initial-state fingerprint, random-stream controls, exact `phi` and `mu` interventions, `dt`, cap/overflow behavior, validation checks and conclusion in the active programme report. Only then consider the separate Lineum-native rank/trace **preflight**, not scored zeta fitting.
3. If P4 is genuinely missing, keep the existing causal/particle programme's earlier P2/C0 and P3 gates in their declared order; do not bypass them merely to accelerate the prime-fraction idea. The owner's source-neutral **same future input after different prior histories** constraint is useful here, but any eventual test must use Lineum's own `psi/phi/kappa/mu` dynamics and its physically budgeted inputs, not transplant a private application's engine.
4. Do not modify the canonical equation, defaults, or whitepapers based solely on this source audit. The existing closed-negative Riemann/Zeta comparisons remain closed, the prime-grid relations remain known number theory, and no new RH/Lineum correlation has been tested.

**Verification scope:** Git read-only inspection of source lines and previously written test code, a separate check against the public programme ledger and current operational prerequisite, and connector file-size/availability audit. **No full repository test, local Core execution, independent numerical solver reproduction, ClickUp write, or external file archive** took place. **Claim level:** current-code inspection only, with an unresolved P4 experimental prerequisite. **ClickUp mode:** read-only. **Whitepaper handoff:** no promotion.

## Checkpoint 6 — source-package recovery feasibility before Lineum-native testing (2026-11-22)

**Report version:** 0.1.7. **Status:** read-only provenance inspection plus source-persistence checkpoint; no new physics computation and no completed P2 replay. **This is a technical source-access limitation, not a negative scientific observation.**

### Exact recovered navigational evidence

The public repository already contains the bounded recovery specification `research/foundations/lineum-p2-retained-package-recovery-brief.md` (blob `7d2ecd83812e5c6446c694f7505839c18aa94153`, version 0.1.0 dated 2026-07-31). It describes the **original**, not reconstructed, P2 C0 package and prescribes exact recovery/replay before a longer continuation. The intended retained root report is `research/foundations/lineum-continuous-source-cosmology-validation.md` (blob `3fba3925553cd5596e46c02fa35d1db91523537d`, 67,002,835 bytes); its last published commit path history exposed five root-report revisions on 2026-07-29, not an independently retrieved P2 runner. A bounded `fetch_file(start_line=1,end_line=30)` returned **zero text despite the correct blob identity**. This is a connector access limitation, not a statement that the report is empty.

Current-directory read-only inventories found **no explicitly named P2/C0 replay runner** among the names in `scripts/research/` (2 entries), `tests/research/` (21), `research/runners/` (34), or `research/results/` (32). This filename-level search is **not an exhaustive content or historical Git search** and does not prove absence of embedded/historical executable material. The required authoritative recovery output `research/foundations/lineum-p2-retained-package-recovery.md` is not present at this `develop` checkpoint; its absence is not a numerical failure.

A portable local Git attempt to read `refs/heads/develop` via `git ls-remote https://github.com/TomasTriska88/lineum-core.git` returned exit code 128: DNS resolution for `github.com` failed in this execution container. No authenticated or offline local repository checkout was found under the available working files. We did **not** substitute task prose, source approximations, or a reconstructed P2 dataset for the retained code/observer.

### Current task hierarchy and science status

Targeted read-only ClickUp reads in the authorized Lineum Dynamics workspace `90121717552` confirmed `869dpg9hb` (generic particle/formation programme) is **to do**, `869ek96jb` (future Lineum-native rank/trace) is **to do** with a P4 slow-`phi` ablation entry condition, and `869ebyvpb` (parallel Eq-11.1 provenance lane) is **in progress**. The parent programme description explicitly describes the P2 arithmetic as completed in the **historical original** and specifies source-off late-window measurements; that is not evidence of a new independently executable replay in this runtime. P4's required source-pinned, bounded ablation output was not found in the materials retrieved here. Task statuses alone do not establish that P4 never ran.

### Bounded outcome, no false science

- **Availability class:** `partial_documentary_package_only` in the present GitHub-connector/local-container scope. **No formal A–F recovery verdict** from the recovery brief is assigned; an exhaustive local Git/blob/history search has not occurred.
- **Root programme:** prior P2 C0 source-off population observation remains the strongest *historical* candidate, pending exact package recovery and replay. This standalone prime-fraction report remains an external/reference lane and is **not** silently reassigned as a child of continuous-source cosmology.
- **Zeta/prime and Lina EI inspiration:** only methodological references; no imported mathematics, image, private code, model or external periodic mask was injected into Lineum.
- **No physics execution:** no solver run, P2 baseline replay, P3/P4 intervention, rank/trace scoring, spectral comparison, code change or canonical whitepaper update occurred. Thus there is no new robust/negative empirical result to promote.
- **Next permitted action:** recover the exact retained P2 runner, observer, schedules, seed stream, source/energy accounting, saved output and original hashes through a byte-faithful Git checkout that can read the large immutable root report and relevant history. Apply the existing `lineum-p2-retained-package-recovery-brief.md` classification and verification without replacing inputs. Only after a verified baseline replay may the original C0 continuation and downstream P3/P4 physics be considered; the separate rank/trace task remains gated. Current repository rules, not the brief's historical Codex model label, govern the processing configuration.
- **ClickUp mode:** read-only, no task write or status change in this checkpoint. **Whitepaper handoff:** none.

**Integrity/continuity:** This receipt records a precise blocker and its tests so that the next workspace can resolve the actual source recovery rather than replaying the same unsupported zeta or toy-grid analogy.

## Checkpoint 7 — archived return-point evidence and the comparison boundary (2026-12-19)

- Status: active (observational link untested)
- Version: 0.1.8
- Evidence cutoff: 2026-12-19
- Lineage: same active report, after Checkpoint 6; no change to the inherited P2/P4 gate.
- Scope: whether Lineum's archived spatial measurements can support a finite comparison with already published zeta-zero ordinates. This record neither tests nor interprets a proof of the Riemann hypothesis. Confidence: high in the archive schema finding; insufficient for a Lineum–zeta association.

### Question and evidence

Owner scope: investigate only the relationship between the external zeta research and native Lineum evidence; keep repository and web maintenance out of this lane.

The original draft reported Pearson r = 0.9842 and Euclidean distance 0.7254 for a `spec7_true` comparison against the first 49 known ordinates. The underlying comparison CSV and precise transformation were not recovered in the inspected sources. These two values are historical claims, not independently reproduced results.

Source: [Tříska–Smeták draft, Feb 2026](https://github.com/TomasTriska88/lineum-core/blob/8c4ff12af79b218fce8938497f56f75c4567195e/whitepapers/3-ontology/hypotheses/03-ontology-hyp-zeta-resonance.md).
The [later Lineum audit, May 2026](https://github.com/TomasTriska88/lineum-core/blob/712bef9de273948515e67c63869ff0d068262f55/whitepapers/3-ontology/hypotheses/03-ontology-hyp-zeta-resonance.md) reports negative findings for its tested formulations. Those are not a replay of the missing spatial-return comparison and do not establish or exclude a general link.

The [four-page public note by Levent Alpöge](https://alpo.ge/remark.pdf) is a reference for the separate mathematical claim under discussion. For the Lineum comparison, the useful common object is a fixed list of already known zero ordinates, not the proof method, primality, prediction of new zeros, or a mechanism imported into Core.

### Archived data check

The file below is from a **different run**, `spec6_false_s41`, and is identical at the two checked Core revisions (main `8c4ff12`, develop `712bef9`). The [historical exporter](https://github.com/TomasTriska88/lineum-core/blob/793e0b09a5f500acdaae435546978f955dcfb363/lineum_no_artefacts.py#L1195-L1206) takes absolute field magnitudes from the **last** simulated state, samples coordinates at stride 20, and retains rows with field magnitude above 0.25. It does not record departure, reappearance, or elapsed time. The [archived CSV](https://github.com/TomasTriska88/lineum-core/blob/8c4ff12af79b218fce8938497f56f75c4567195e/output_wp/archive/spec6_false_s41_20260215_023130/spec6_false_s41_phi_grid_dejavu.csv) has 49 distinct points on a 7 by 7 spatial grid, all above the cutoff, and no time column. The matching row count is therefore not evidence of 49 recurrences.

Coordinates are integer lattice positions and `phi` is the exported field magnitude in simulation units. No measured observation of the physical universe is inferred. A stationary structure and a structure that disappears and reappears can have the same final frame. The archive is adequate to check the export format, but cannot distinguish these histories.

### Portable input and check

Run this block with Python 3 (standard library only). It includes all values needed for the archive verdict. Expected output is the JSON shown below.

```python
import csv
import io
import json

raw = """y,x,phi
0,0,4443.679228982491
0,20,4457.578374517192
0,40,4421.5118184629855
0,60,4431.833202131976
0,80,4449.317197206206
0,100,4377.752092588989
0,120,4414.587094679007
20,0,4444.4066312894465
20,20,4414.813008245482
20,40,4411.351102605196
20,60,4461.228232457295
20,80,4466.989872117189
20,100,4421.311131402771
20,120,4419.273664938885
40,0,4447.808028762896
40,20,4456.110883413298
40,40,4417.539896957662
40,60,4427.706663651798
40,80,4464.390384412779
40,100,4437.521637260515
40,120,4451.188257456656
60,0,4430.8637705867395
60,20,4419.82505041658
60,40,4407.44000418612
60,60,4425.53414116175
60,80,4474.344494256571
60,100,4469.400652964025
60,120,4457.275618774757
80,0,4419.723502172169
80,20,4440.127668990423
80,40,4461.399401589771
80,60,4434.290140180611
80,80,4433.3291987349085
80,100,4423.469637609081
80,120,4443.670408962303
100,0,4450.1663872349745
100,20,4458.918767045305
100,40,4443.831656297989
100,60,4446.182656587299
100,80,4451.29527468788
100,100,4440.294616890905
100,120,4458.26204007693
120,0,4475.708316019392
120,20,4450.220997836793
120,40,4446.428218693416
120,60,4419.791163989013
120,80,4443.633974974793
120,100,4400.178929106454
120,120,4439.454748352997"""
parsed = csv.DictReader(io.StringIO(raw))
assert parsed.fieldnames == ["y", "x", "phi"]
rows = [(int(r["y"]), int(r["x"]), float(r["phi"])) for r in parsed]
positions = {(y, x) for y, x, _ in rows}
axis = tuple(range(0, 121, 20))
assert positions == {(y, x) for y in axis for x in axis}
assert len(rows) == len(positions) == 49
assert all(v > 0.25 for _, _, v in rows)
never_left = (True, True, True)
left_and_returned = (True, False, True)
assert never_left[-1] == left_and_returned[-1]
assert never_left != left_and_returned
print(json.dumps({
    "archive_rows": len(rows),
    "grid_shape": [len(axis), len(axis)],
    "above_cutoff": sum(v > 0.25 for _, _, v in rows),
    "has_event_time": False,
    "recurrence_identifiable_from_archive": False
}, sort_keys=True))
```

```json
{"above_cutoff": 49, "archive_rows": 49, "grid_shape": [7, 7], "has_event_time": false, "recurrence_identifiable_from_archive": false}
```

### Next gate, without changing Core

The previously declared upstream P2/P4 entry gate is still in force and was **not reverified in this checkpoint**. The acquisition of a byte-faithful checkout enables read-only recovery of the retained package; it does not establish that the package is complete. Recover and verify the prerequisite evidence before authorizing any new solver run or scored zeta comparison. When the relevant prerequisite permits a new experiment, first demonstrate that a time-resolved observer classifies disappearance followed by reappearance differently from continuous occupancy, a new arrival, and a passing structure. Freeze the observer, the spatial and temporal tolerances, and matching criteria before running a simulation. Log observations and exclusions over time. Only after these controls pass, choose a fixed observable and compare against fixed published reference data and matched controls, with a retained holdout. A failed observer stops the comparison; agreement with a finite reference would be an empirical result, not a proof or a physical interpretation. This checkpoint makes no change to simulation equations, public whitepapers, or releases.

## Checkpoint 8 — retained source package versus missing zeta time series (2026-12-19)

**Version:** 0.1.9. **Scope:** read-only provenance update inside the same Lineum–zeta research lane. No solver run, new zero computation, or claim promotion.

At public Core commit `8e14be5a5c92d0d8b4afce1fb3946a83cbbb1255`, a tracked-tree filename inventory found no file named for `spec7_true`. An exact string search within tracked `output_wp/`, `research/`, `tests/` and `scripts/` found the research report but no time-resolved artifact for that run. The available `spec6_false_s41` snapshot is a separate run and does not measure recurrence. This finding is limited to the inspected tracked tree; it does not prove that the original file never existed or is absent from other branches, old checkouts, or untracked storage.

[Public retained-package recovery report](https://github.com/TomasTriska88/lineum-core/blob/8e14be5a5c92d0d8b4afce1fb3946a83cbbb1255/research/foundations/lineum-p2-retained-package-recovery.md), blob `7bad64812b9933dcc2e2af66ce865a301c3349c1`, §§38–40, supersedes the older availability limitation in Checkpoint 6. The original source and archive provenance were recovered; bookkeeping passed across fourteen schedule/family cells and 168 seed rows, and the original runner passed static checks. Those are archive and syntax receipts, not proof of a replay. The recorded historical dependency/runtime match and random-stream equivalence remain unresolved. The [public programme ledger](https://github.com/TomasTriska88/lineum-core/blob/8e14be5a5c92d0d8b4afce1fb3946a83cbbb1255/research/foundations/lineum-root-programme-continuity-and-impact-ledger.md#L351) still lists P4 as open; no independently verified receipt for that exact intervention was located at this checkpoint.

**Impact and next permitted action:** archive recovery supports repeatable intake, but does not support a recurrence measurement or an association with zeta. The verified source package is not the missing `spec7_true` time series. Check availability of a compatible isolated historical runtime and freeze the original random-stream/baseline verification before initiating a trajectory replay. Preserve the existing P2/P4 gate, do not treat static checks as a trajectory replay, and do not start a scored zeta comparison from the snapshot. No changes to Core equations or whitepapers.

## Checkpoint 9 — isolated compatibility check (2026-12-19)

**Version:** 0.1.10. CPython 3.11.15 and NumPy 1.26.4 were imported together on Windows x86-64 in an isolated workspace. The official PyPI wheel was checked against its published SHA-256 before extraction. A small independent arithmetic smoke test passed; no system package or live service was changed. SciPy and the full historical solver stack were not checked in this step.

This establishes that the minimal pair can run, not that it reproduces the retained run. Before any historical trajectory replay, lock the exact archived runner, configuration and saved reference. Verify the original fixed simulation inputs against the retained baseline with no changes to architecture, parameters or reference selection after inspecting the output. Record an explicit match, mismatch, or unavailable reference. A mismatch or missing reference blocks treating a later trajectory as a replay. Do not start a zero-spacing comparison from the final-frame export or mark P4 as validated on this evidence.

## Checkpoint 10 — archived simulation-input stream reproduced (2026-12-19)

**Version:** 0.1.11. The frozen control in the P2 retained-package recovery report was run in isolation: CPython 3.11.15, NumPy 1.26.4, Windows AMD64, little-endian; the extracted package bytes matched the verified official wheel. Both methods used the same archived simulation seed, step count, shapes and draw order. A streaming digest and a separate freshly initialized buffered replay each processed 9,830,400 bytes and independently returned the archived digest `e86d4ff0c713c8d0508e77307c1d9fbaa38b6a32c7c8c6d4b4df7a8576b17a9a`. Scope is the input stream only.

This closes the exact input-stream control for this build; prior mismatches in other environments remain valid observations and the difference is not isolated to one cause. No P2 field trajectory, P4 intervention, zero-spacing comparison, or live service was run. Next, before replay, materialize the fully pinned original runner in the isolated environment, verify its bytes, add and verify the specified SciPy package locally, and freeze which original output rows and observer invariants will be compared. The original missing RNB time series remains missing.

## Checkpoint 11 — original runner staged, first replay frozen (2026-12-19)

**Version:** 0.1.12. The complete historical report was obtained at immutable Git commit `09f59c9eaf5bb31c32b571b5c1c03f072d6240d1`; its Git blob identity `cefa63c8007667481122a2b6df7dd3fb6f5aaf0d` and both archived section checksums matched. The unchanged 100,626-byte runner was staged and independently read back, statically parsed and compiled without execution. The 1,969,810-byte original output checked against its retained checksum. CPython 3.11.15 / NumPy 1.26.4 / SciPy 1.17.1 were usable in one isolated Windows AMD64 process; SciPy's assignment routine passed a small independent smoke check.

**Frozen first replay:** use the unchanged runner as a module without invoking its standalone main. Run just the original `p2_run_schedule_lane` for `C0_centered_only`, `formation_only_20`, seed `2026245000`. Keep the original numerical update, observer and windows; compare only against the exact row for that seed in the checksum-verified archived JSON. Require exact agreement on row identity, `source_on_steps`, final-frame defect count, late-window v3 transport decision, and overall transport decision. Require absolute difference at most `1e-10` in the archived late-window mean defect count. Missing or nonfinite quantities are a failed comparison, not a pass. Report each field and the result separately from any timeout or environment failure. A pass of this one finite row is not a full P2 replication, a P4 result, or evidence of any relationship to zeta. No thresholds or references may be changed after inspection. No trajectory was run in this checkpoint.

## Checkpoint 12 — first original P2 trajectory reproduced (2026-12-19)

**Version:** 0.1.13. Executed only the frozen first replay in Checkpoint 11, as published at `b4c84957a43b08f9f9a15000bfa53ff7b317eb46`. The unmodified, checksum-verified runner executed in isolation under CPython 3.11.15 / NumPy 1.26.4 / SciPy 1.17.1 and returned normally within the bounded run. **8/8 checks matched the archived row:** seed 2026245000, centered-only C0 family, formation-only 20 schedule, 200 source-on updates, 8 final defects, late-window transport pass, no overall transport pass, and late-window mean defect count 16.29850746268657, exactly equal at the reported precision.

This reproduces the selected outputs for one original finite trajectory, not its full bytewise state or the other 167 rows. It is not evidence for a stable particle and says nothing about a zeta link. No zeta comparison, P4 intervention, solver change, whitepaper or live service operation. Next: if progressing to the complete original C0 formation-only comparison, freeze and check the remaining eleven original seeds against their own archived rows with the same fields and tolerance before moving to any RNB hypothesis test.

## Checkpoint 13 — all twelve original C0 formation-only rows reproduced (2026-12-19)

**Version:** 0.1.14. Replayed the remaining eleven original seeds (2026245001–2026245011) against their own checksum-verified archived rows, using the unchanged runner/runtime and the same eight preregistered checks and tolerance as the first seed in Checkpoint 12. New batch: **11/11 rows and 88/88 checks matched**; exit 0. Maximum absolute late-window mean defect count difference in this batch: **0**. Cumulative including the independent first execution: **12/12 rows and 96/96 checks**. Final counts spanned 8–22; all twelve passed the late-window transport rule and none passed the overall transport rule. These are selected archived outputs, not full bytewise state comparisons.

This is a successful reproduction of the C0 formation-only baseline for this archive and build, not a replay of the other schedule/family cells and not evidence for a stable particle. It is not the missing RNB event time series. Before any zeta comparison, separately define observable return events and controls against the original spatial archive; if that archive does not support a time axis, do not treat its last snapshot as a sequence. No zeta comparison, P4 intervention, solver change, whitepaper or live operation occurred.

## Checkpoint 14 — a different historical run has a verified sampled time axis (2026-12-19)

**Version:** 0.1.15. The retained archive at Git commit `afe590c44fffa52569ed0b1e894070b4b84bbde7`, directory `output_wp/archive/spec6_false_s41_20260215_023130/`, does contain the complete locally readable LFS object `spec6_false_s41_frames_phi.npy`. Its Git LFS pointer blob is `4d2f4f356384862488b3b4438273cbb32cb1241d`; the local object matched the pointer's byte size 26,214,528 and SHA-256 `1e31456039c9d45676d8de4259c34c2f4704d3764c64721faf77f7132ee1a082`. The float32 data have shape (400,128,128) and all values are finite.

**Independent time-axis check:** the companion center CSV contains contiguous steps 0–1999. Every one of the 400 NPY center values matched the logged center at steps 0,5,...,1995 exactly after rounding the CSV reference to float32. The checked current reader/exporter `lineum.py` has the same configurable stride with default 5. The final stored frame is not the final simulation state: the center differs from step 1999 by 7.81787109375, and the 49 positions sampled by the final CSV differ by up to 7.909807432739399. The manifest identifies run 6 / false / seed 41. Its recorded code fingerprint did not match `lineum.py` at either of the two tested revisions (`afe590c` and archive-ingest commit `712bef9`); time-index validation is based on the observed archive and companion log rather than inferred source identity.

**Observer boundary:** a candidate fixed-site re-entry must follow an observed prior above-threshold visit and a later observed departure, and happens on the next observed crossing from at-or-below to above. A first visit, an initially high frame, persistent high occupancy, and an unfinished departure are not extra returns. Invalid values or gaps in the sampling indices disqualify that segment. Nine synthetic checks passed, including repeated excursions, initial occupancy, equality, invalid samples and skipped indices. This validates only the provisional bookkeeping. It cannot resolve excursions between the five-step samples, recover phase from an absolute-value export, identify a tracked object from a fixed pixel, or establish that a historical return score is valid. Before evaluating any site, freeze the field representation, probe set and report thresholds without viewing candidate gap values. The native source known for the older unpinned route modifies phi before its snapshot; historical driven runs cannot substitute for an uninjected test.

**Scope:** recovered usable sampled time data for a distinct run, not the missing `spec7_true` return series, not the P2 replay, and not a test of the zeta hypothesis. No Lineum simulation or zeta comparison was run here.

## Checkpoint 15 — frozen archive sensor feasibility check (2026-12-19)

**Version:** 0.1.16. Use only the checksum-verified run 6 / false / seed 41 archive from Checkpoint 14. Use the fixed 49 sites at coordinates 0,20,40,60,80,100,120 on each axis, with no filter on final amplitude. Treat the observed value as the magnitude of the real phi sample; use threshold 0.25 from the historical final-frame exporter as a measurement convention, not a physical threshold. Use all 400 samples and step indices 0,5,...,1995. At each site, count an entry only after a prior above-threshold visit and an observed departure at-or-below threshold. Do not count the first observed visit, continued occupancy, or an unfinished excursion. Intervals are differences between successive counted re-entries at the same site, measured in model steps; never stitch sites together.

**Frozen diagnostics:** check the state-machine counter against an independent rising-edge implementation for every site. Report native total count, number of sites with events, interval count and its per-site support, and range of observed counts. Repeat descriptively on the even-indexed and odd-indexed frame subsets (stride 10) to bracket sensitivity to the sampling clock without adjusting the threshold. In each view independently, fewer than two sites with at least two intervals means insufficient support for even an exploratory cross-site comparison. This is a feasibility criterion, not a hypothesis test. Subsampling that changes counts or support establishes acquisition sensitivity; it does not identify events between samples. No reference zero data, event matching, inference of an arithmetic law, or simulator run in this checkpoint.

## Checkpoint 16 — no observed re-entries under the frozen archive convention (2026-12-19)

**Version:** 0.1.17. Executed only the feasibility protocol frozen in Checkpoint 16 at `9e6bec961ec85f786d689eb36da6d396ee99a9c0`. The LFS bytes matched the pinned digest, all values were finite, and both counting implementations agreed at all 49 sites in each view (147 exact site/view comparisons). The native 400-frame view and both 200-frame phase-offset views independently returned **0 observed re-entries**, **0 same-site return intervals**, and **0 sites with two or more intervals**. Per-site range was 0–0 in all three views. The frozen sufficiency criterion therefore fails in all three. No threshold, sampling selection or probe set was changed after inspection.

**Decision:** this archive and observer do not supply a series to compare. The result does not mean that no site first crossed the threshold, that unsampled events were absent, or that the Lineum–zeta hypothesis was disproven. This is not a replay of run 7, a substitute for the earlier P2 checks, or an arithmetic computation. Do not rank, fit, or score anything against zeta on this archive. A future alternative observable or higher-rate capture would need its own prespecified physical motivation, controls, and independent validation, not a threshold adjusted to force returns. No live or solver changes.

## Checkpoint 17 — frozen full-rate observer check on a runnable historical P2 lane (2026-12-19)

**Version:** 0.1.18. Neither the shallow isolated checkout nor a read-only scan of 97 Git blobs for historical lineum.py in the full local checkout identified the archived run-6 code fingerprint. Do not label a new simulation as a run-6 reproduction. Use instead the checksum-verified P2 runner and the original already reproduced C0 formation-only-20 row at seed 2026245000. This separate lane is a measurement-resolution control, not a reconstruction of run 6 or 7.

**Frozen observation protocol:** without editing the runner source, wrap its original backbone_step in process. Call the original exactly once with unchanged arguments and return its exact objects. Read only the magnitude of the returned phi at the 49 Cartesian sites 0,5,10,15,20,25,30 on both axes of the 32x32 grid; copy those scalar samples after each of 600 completed updates, with the first update labeled 0. No initial sample, mutations, generated random numbers, or data fed back into the state. Independently validate the original archived eight row fields as in Checkpoint 11 before accepting any observer result. Require 600 finite rows, correct shape and exactly the expected archive identifiers. Apply the unchanged threshold 0.25 and re-entry rule to all 600 rows and separately to rows 0,5,...,595 of the same single run, using scheduled model-step indices. In each view require the independent rising-edge counter to agree at every site and report event and interval counts plus number of sites with at least two intervals. If fewer than two sites meet that support criterion, stop this measurement lane rather than adjust the threshold. This check is not a zeta comparison and may not be used to overturn the archived run-6 result or assert stability. No live Grid, HA, whitepaper or solver source changes.

## Checkpoint 18 — full-rate sampled P2 control found no re-entry intervals (2026-12-19)

**Version:** 0.1.19. Executed the isolated one-run protocol frozen in Checkpoint 18 at `c1e1ae71e536adc47e89a9a06a82868b67d01474`. The unmodified, digest-verified source was called once per update with the observation wrapper returning the original objects. The observed run matched all eight original archive fields. Exactly 600 finite post-update samples covered all 49 fixed sites, with no simulator-state writes from the observer. Both independent counters agreed at all 49 sites in both views (98 site/view checks).

| Observation rate, same trajectory | Frames | Measured re-entries | Same-site intervals | Sites with at least two intervals |
| --- | ---: | ---: | ---: | ---: |
| Every update | 600 | 0 | 0 | 0 |
| Every fifth update | 120 | 0 | 0 | 0 |

**Bounded decision:** faster sampling does not supply missing intervals under this fixed-site threshold observer on the tested P2 trajectory. Stop this measurement lane rather than tune the threshold. This does not resolve a historic run-6 sampling artifact (a different trajectory was used), recover run 7, or disprove a zeta hypothesis. A further mechanism requires a distinct physically motivated observable and independent preregistration. No zeta data were loaded, no spectrum was scored against arithmetic, and no live service, solver source or whitepaper was changed.

## Checkpoint 19 — model identity and run settings separated (2026-12-19)

**Version:** 0.1.20. Documentation only; no new run, arithmetic comparison, or solver change.

- **Current Core**, pinned at `a673e27d755a64c9359082a3923c001e5cadb737`: `lineum.py` calls `step_core` in `lineum_core/math.py` (blob `bb877021810691223a0eb960a45493a2e351112a`). Here `Eq4Config = CoreConfig` and `step_eq4 = step_core` are aliases, not separate equation implementations. The function docstring uses Eq-4′; the alias comment uses Eq-7 / Wave Core. This proves shared entry points at this pin, not equivalence across historical versions. NumPy and PyTorch are backend choices behind that entry point.
- **Historical P2 C0**, `formation_only_20`: the archived runner was independently replayed. C0, the schedule and the seed identify run settings; they do not establish another equation version or equivalence to current Core.
- **Historical Spec6, seed 41**: the sampled data are verified, but their exact writer remains unidentified. Use as an observational archive, not a controlled comparison of equations.

**Before any new physical comparison:** identify the exact source, equation label, backend and precision, discretization, model parameters, initial state and boundaries, and sampling/measurement. Change only the update rule where a controlled comparison is possible; otherwise document the additional differences. This is not an exhaustive inventory of historical equations.

## Checkpoint 20 — isolated verification of baseline and the μ extension (2026-12-19)

**Version:** 0.1.21. This is a local implementation smoke test, not a long-run physics result. The public design distinction is recorded at `bd6875a6b06ce6393fbe6d4ebd95320b8b4784cb`, `whitepapers/1-core/extensions/09-core-ext-identity-layer.md`. At `c51f73d27a48d83021bfcab42ebef336e5434edf`, `lineum_core/math.py` (blob `bb877021810691223a0eb960a45493a2e351112a`) exposes both variants in the same engine. `use_mu` gates updates to μ; an already nonzero μ is still read by both drift and interaction branches. A valid no-μ comparator therefore must start with μ identically zero, not merely disable writes in a reused checkpoint.

**Reproduction:** NumPy 2.3.5 backend, 16×16, float64 scalar fields and complex128 ψ. All `CoreConfig` defaults except `disable_quantum_noise=True`; vary only `use_mu` (`False` versus `True`). For indices `x,y=0…15`, start with `ψ=(0.1+0.9*exp(-((x-6)^2+(y-8)^2)/20))*exp(i*(x-y)/9)`, `φ=0.3+0.2*exp(-((x-4)^2+(y-7)^2)/18)`, `κ=1`, `μ=0`, no external `delta`. Independently copy the four arrays into each `step_core` call; compare all field arrays at each of two steps. Run each arm twice. Controls: two steps with `ψ=φ=μ=0`, `κ=1` in both arms; and one baseline step with the patterned input and constant `μ=0.125`.

**Observed:** all arrays stayed finite. Step one had exactly equal ψ, φ and κ, while enabled μ reached `0.004523425869141546` and the baseline μ stayed zero. At step two maximum absolute differences were `7.646156310943212e-05` for ψ and `1.53477528741508e-07` for φ. Each repeated arm was exactly identical to itself; the zero-field control stayed identical across arms. The nonzero-μ baseline control retained its μ unchanged and produced different ψ from the clean baseline, as expected from the always-read coupling. The source blob was verified before execution; no solver file, production grid, or whitepaper was changed. This establishes that the two update paths are distinguishable on a controlled fixture, not that μ creates memory, stability, a natural rhythm, or a connection to arithmetic.

## Checkpoint 21 — native spatial-rhythm pilot, protocol before model output (2026-12-19)

**Version:** 0.1.22. Ask only whether successive changes in spatial contrast of the simulated φ field repeat with a persistent tempo in this fixture family. This is a local numerical test, not a physical-world claim, a search for primes, or a comparison with ζ. No external sequence enters the simulator or the observer. Pinned parent `c44e6c17547f9b4d27c837fad5fc1f2584f4dc4f`; unchanged solver `lineum_core/math.py` blob `bb877021810691223a0eb960a45493a2e351112a`. Keep the same NumPy 2.3.5 CPU backend, periodic 16×16 grid, complex128/float64, default step/stencil, no external forcing or noise, κ=1, μ=0, and only the `use_mu` toggle between arms. No live Grid, solver, or whitepaper edits.

**Frozen decision.** Three deterministic paired conditions (j=0,1,2) are small translations/profile changes of the previous fixture, not an exhaustive sample. Discard the first 256 updates; measure the mean squared nearest-neighbor φ contrast across the two periodic axes for the next 1024 updates. Each independent 512-update window must have a dominant in-band peak and concentrate at least 55% of its non-DC power in its three neighboring bins after line removal and Hann weighting. Require a residual RMS of at least 1e-10 in each window and no more than a fourfold difference between them. The six peak bins within each arm must all agree within one bin; the six reruns must exactly reproduce their paired series. Preflight synthetic controls must accept the deliberately driven stationary tone and reject constants, decay, changing/fading tones, and 16 deterministic noise controls. Even a pass is a bounded numerical indication, not proof: grid-size and timestep checks would still be needed. A miss does not exclude rhythms that this observable cannot see. No changing cuts, windows, conditions or thresholds after viewing outcomes in this pilot.

**Exact harness** `observer.py`, SHA-256 `fcc1eca5e4392cb9ad0ec9ecf1132728dd835a026fa4f54577981671b836fdc1`. Copy the Python block as UTF-8 with a single trailing newline; save the pinned solver blob beside it as `core_pinned.py`. Run `python observer.py --controls` as a synthetic-only check and `python observer.py` for the six paired-input trajectories and their six reruns. This checkpoint permits just the frozen native test and reporting, not an arithmetic comparison.

```python
import json, os, runpy
from dataclasses import replace
import numpy as np
assert np.__version__ == '2.3.5'
N=512
t=np.arange(N,dtype=float)
A=np.stack([np.ones(N),t-t.mean()],axis=1)
w=np.hanning(N)
def score(v):
    assert v.shape==(2*N,) and np.isfinite(v).all()
    halves=[]
    for a in v.reshape(2,N):
        d=a-A@np.linalg.lstsq(A,a,rcond=None)[0]
        rms=float(np.sqrt(np.mean(d*d)))
        sp=abs(np.fft.rfft(d*w))**2
        k=int(np.argmax(sp[1:])+1)
        total=float(sp[1:].sum())
        share=float(sp[max(1,k-1):k+2].sum()/total) if total else 0.
        halves.append([k,share,rms])
    k,j=halves
    ok=(min(k[2],j[2])>=1e-10 and min(k[2],j[2]) >= .25*max(k[2],j[2])
        and 4<=k[0]<=64 and 4<=j[0]<=64 and abs(k[0]-j[0])<=1
        and min(k[1],j[1])>=.55)
    return dict(pass_=bool(ok), halves=halves)
def controls():
    u=np.arange(2*N,dtype=float)
    rng=np.random.default_rng(20261219)
    arr={'tone':.05*np.cos(2*np.pi*13*u/N+.30)+rng.normal(0,.01,2*N),
         'constant':np.full(2*N,.1),
         'decay':np.exp(-u/250),
         'wrong_period':.05*np.cos(2*np.pi*np.where(u<N,13,21)*u/N+.30),
         'fading_tone':np.where(u<N,1.,.1)*.05*np.cos(2*np.pi*13*u/N+.30)}
    for i in range(16):
        arr['noise_'+str(i)]=rng.normal(0,.05,2*N)
    z={key:score(v) for key,v in arr.items()}
    assert [key for key,v in z.items() if v['pass_']]==['tone']
    assert [v[0] for v in z['tone']['halves']]==[13,13]
    return z
def main():
    ctrl=controls()
    if '--controls' in __import__('sys').argv:
        print(json.dumps(ctrl));return
    os.environ['LINEUM_DEVICE']='numpy'
    api=runpy.run_path('core_pinned.py')
    assert not api['ExecutionPolicy'].uses_pytorch()
    cfg=api['CoreConfig'](disable_quantum_noise=True)
    assert not cfg.use_mu
    step=api['step_core']
    names=('psi','phi','kappa','mu')
    y,x=np.indices((16,16),dtype=float)
    def run(j,on):
        p=.1+(.9-.1*j)*np.exp(-((x-6-j)**2+(y-8)**2)/20)
        f=.3+.2*np.exp(-((x-4)**2+(y-7+j)**2)/18)
        s=dict(psi=(p*np.exp(1j*(x-y)/(9+j))).astype(np.complex128),
               phi=f,kappa=np.ones_like(f),mu=np.zeros_like(f))
        c=replace(cfg,use_mu=on); data=[]
        for i in range(1280):
            s=step({k:s[k].copy() for k in names},c)
            assert all(np.isfinite(s[k]).all() for k in names) and not s['telemetry']['is_nan']
            if i>=256:
                # Nearest-neighbor contrast across both periodic axes.
                q=s['phi']
                data.append(float(sum(np.mean((q-np.roll(q,1,axis=a))**2) for a in (0,1))/2))
        return np.array(data)
    out={}
    for on in (False,True):
        rr=[]
        for j in range(3):
            a=run(j,on); b=run(j,on)
            assert np.array_equal(a,b)
            r=score(a); r.update(min=float(a.min()),max=float(a.max()))
            rr.append(r)
        ks=[q[0] for r in rr for q in r['halves']]
        out[str(on)]=dict(fixtures=rr,stable=all(r['pass_'] for r in rr) and max(ks)-min(ks)<=1)
    print(json.dumps(dict(controls=len(ctrl),results=out,repeated_equal=6)))
if __name__=='__main__':main()
```

## Checkpoint 22 — no persistent tempo in the frozen spatial-contrast pilot (2026-12-19)

**Version:** 0.1.23. Ran the exact preregistered pilot at `f2d6f15b95824b315b975fbef42b0174695a345f` in isolated CPython 3.12.16/NumPy 2.3.5. Both source and observer matched their frozen hashes before execution. The oscillating synthetic control was detected in both windows at bin 13. The other 20 synthetic controls were rejected. All six repeated simulated trajectories gave exactly identical observer samples to their own first run.

**Outcome:** 0/3 fixtures met the criterion without μ; 0/3 met it with μ. In all twelve measured windows the strongest non-DC peak fell in the first bin, below the frozen 4–64 band (one cycle per 512 updates in this window; not evidence of a periodic cycle). This is consistent with slow changes dominating this observable. Spatial contrast became very large in this fixture family, reaching approximately 4.0×10⁹ without μ and 5.7×10⁹ with μ. Finite values and repeatability alone do not establish numerical or physical stability, and the magnitude difference cannot be interpreted as a stronger rhythm.

**Decision:** no interval/spectrum from this pilot qualifies for an arithmetic comparison. Leave the frozen band and window unchanged; the result does not rule out other observables, initial conditions, or time scales. If this native lane is advanced, the next gate is a separately frozen numerical sanity check for the contrast scale, using absolute ranges of the input/output fields and isolating discretization and timestep effects one at a time; it is not permission to search for a frequency that passes retrospectively. No arithmetic data, live system changes, or physical validation were involved.

**Raw observer receipt** `rhythm-results.json`, SHA-256 `98931ea1d0802b1331163e25ad9d9c4ea442c761d21587f9925093397683eda4` (restore the single trailing newline). In each half the three values are [peak bin, three-bin fraction of non-DC power, detrended RMS]. Fixture order j=0,1,2.

```json
{"controls": 21, "results": {"False": {"fixtures": [{"pass_": false, "halves": [[1, 0.9984706126859145, 502812828.6078505], [1, 0.9891960361391066, 421761612.30519444]], "min": 0.0, "max": 3633768621.113218}, {"pass_": false, "halves": [[1, 0.9983067388970035, 506446921.9497827], [1, 0.9572481381103475, 375195061.6046662]], "min": 0.0, "max": 3872768970.182144}, {"pass_": false, "halves": [[1, 0.9976095051821147, 467817809.80364645], [1, 0.8731925946368091, 367799908.6172489]], "min": 0.0, "max": 3973651427.4885993}], "stable": false}, "True": {"fixtures": [{"pass_": false, "halves": [[1, 0.9989614485044838, 382626339.4299754], [1, 0.9919509442071938, 1026564689.2016419]], "min": 2516855.4482611744, "max": 5648960588.80956}, {"pass_": false, "halves": [[1, 0.9994810952128671, 367923677.88450134], [1, 0.981493113328391, 627459489.2491763]], "min": 960587.0944124678, "max": 4401129408.2323065}, {"pass_": false, "halves": [[1, 0.9982893506911528, 470980783.9729552], [1, 0.9898480689213781, 1031941505.5167422]], "min": 190494.7995590701, "max": 5737388101.217994}], "stable": false}}, "repeated_equal": 6}
```

## Checkpoint 23 — numerical magnitude audit, preregistration (2026-12-19)

**Version:** 0.1.24. Investigate the observed contrast scale without searching for rhythms. Inspect the same six isolated periodic 16×16 CPU/NumPy trajectories, all 1280 updates and the initial state, and reconstruct all twelve old extrema exactly. Record maxima and fixed times for |ψ|, |φ|, |μ| and contrast; record first hit and number of steps for the diagnostic contrast mark 10³, any cell exactly at the φ or μ ceiling, and the explicit ψ fail-safe message. Hit counts are update counts, not time durations; exact-ceiling detection is an observable, not direct instrumentation of every internal clamp.

**One-factor numerical check.** The pinned solver's legacy φ diffusion is applied per update rather than per elapsed model unit. Simply changing dt there would also change effective diffusion. First bridge at dt=1: the existing `phi_diffusion_scales_with_dt=True` option must reproduce the historical full measured series, ranges and safety diagnostics exactly. In that bridged configuration, keep all flags and inputs fixed and halve only dt, with 2560 updates to the same elapsed model time 1280. Compare identical-time samples and event timing; mark numerical sensitivity if the shorter step materially changes the size/onset of the same growth or ceiling pattern. This is diagnostic, not a proof of convergence or of the continuum model. Do not vary the spatial stencil or grid here, introduce noise, edit the solver, tune the old spectrum, or use arithmetic input.

Run this exact `ranges.py` (SHA-256 `04f97d102ee924599a60c166b705fdc67a63a37ee5a3dcc345d6205c3480a289`) under CPython 3.12.16/NumPy 2.3.5 beside the same verified `core_pinned.py` and the raw `rhythm-results.json` receipt from Checkpoint 22. Only this bounded audit and result capture are authorized at this gate.

```python
import contextlib, io, json, os, runpy
from dataclasses import replace
import numpy as np
assert np.__version__=='2.3.5'
os.environ['LINEUM_DEVICE']='numpy'
api=runpy.run_path('core_pinned.py')
assert not api['ExecutionPolicy'].uses_pytorch()
step=api['step_core']
names=('psi','phi','kappa','mu')
y,x=np.indices((16,16),dtype=float)
def run(j,on,dt,scale):
    cfg=replace(api['CoreConfig'](disable_quantum_noise=True),use_mu=on,dt=dt,phi_diffusion_scales_with_dt=scale)
    p=.1+(.9-.1*j)*np.exp(-((x-6-j)**2+(y-8)**2)/20)
    f=.3+.2*np.exp(-((x-4)**2+(y-7+j)**2)/18)
    s=dict(psi=(p*np.exp(1j*(x-y)/(9+j))).astype(np.complex128),phi=f,kappa=np.ones_like(f),mu=np.zeros_like(f))
    hit={};counts={}; series=[]; maxima=[0.]*4; stamps={}
    def add(k,b,n):
        if b:
            counts[k]=counts.get(k,0)+1
            if k not in hit: hit[k]=n*dt
    for n in range(round(1280/dt)+1):
        if n:
            out=io.StringIO()
            with contextlib.redirect_stdout(out):
                s=step({k:s[k].copy() for k in names},cfg)
            raw=out.getvalue().strip()
            assert raw in ('','!!! LINEUM FAIL-SAFE (CPU): Numeric divergence detected. Resetting Psi. !!!')
            add('psi_reset',bool(raw),n)
        assert all(np.isfinite(s[k]).all() for k in names)
        if n: assert not s['telemetry']['is_nan']
        q=s['phi']
        add('phi_ceiling',np.any(q==cfg.phi_cap),n)
        add('mu_ceiling',np.any(s['mu']==cfg.mu_cap),n)
        d=float(sum(np.mean((q-np.roll(q,1,axis=a))**2) for a in (0,1))/2)
        add('contrast_1e3',d>=1e3,n)
        vals=[float(np.max(np.abs(s[k]))) for k in ('psi','phi','mu')]+[d]
        maxima=[max(a,b) for a,b in zip(maxima,vals)]
        if n*dt in (0,64,256,512,1024,1280): stamps[str(int(n*dt))]=vals
        if n*dt>=257 and (n*dt).is_integer(): series.append(d)
    return dict(first=hit,counts=counts,maxima=maxima,samples=stamps,obs_min=min(series),obs_max=max(series)),series
def main():
    known=json.load(open('rhythm-results.json'))
    rows=[]
    for on in (False,True):
        for j in range(3):
            r,orig=run(j,on,1.,False)
            a=known['results'][str(on)]['fixtures'][j]
            assert (r['obs_min'],r['obs_max'])==(a['min'],a['max'])
            b,replay=run(j,on,1.,True)
            assert b==r and replay==orig
            h,_=run(j,on,.5,True)
            rows.append(dict(mu=on,fixture=j,legacy=r,half=h))
    print(json.dumps(dict(old_extrema_equal=12,bridge_series_equal=6,rows=rows)))
if __name__=='__main__':main()
```

## Checkpoint 24 — contrast grows before φ reaches the numerical ceiling (2026-12-19)

**Version:** 0.1.25. Ran the frozen audit at `e7d6d53e57b6c310356780b734a7b853e247ed3c`. All 12 published extrema were reproduced exactly. At dt=1 the legacy and step-scaled diffusion paths reproduced the whole measured contrast series in all six fixtures and agreed on the range/safety receipts. No explicit ψ reset or non-finite value occurred.

| μ updates | Fixture | First contrast ≥ 10³, dt 1 → 0.5 | First φ ceiling, dt 1 → 0.5 | Contrast at t=1280, millions, dt 1 → 0.5 |
| --- | ---: | ---: | ---: | ---: |
| off | 0 | 244 → 241.5 | 758 → 754.5 | 0.00 → 0.00 |
| off | 1 | 263 → 260 | 774 → 769.5 | 0.00 → 0.00 |
| off | 2 | 286 → 283.5 | 795 → 791 | 0.00 → 0.00 |
| on | 0 | 174 → 172 | 972 → 973.5 | 146.76 → 61.12 |
| on | 1 | 190 → 188 | 1069 → 1046 | 809.45 → 735.42 |
| on | 2 | 212 → 209.5 | 1014 → 1017.5 | 465.20 → 354.82 |

**What this resolves.** The large early rise is not created by φ clipping: the threshold precedes the first ceiling sample in all twelve cases at both timesteps. Halving the step changes that threshold's timing by only 2–3 model units, so the early growth is not exclusive to the larger step. Every run nonetheless reaches the solver ceiling φ=1,000,000. With μ enabled μ also reaches its own ceiling of 10 early (t=105–145 at dt=1, t=103.5–143 at dt=0.5). At t=1280 the three no-μ φ fields are all flat at the ceiling (contrast zero); with μ they still have contrast, but its final magnitude depends on timestep (especially fixture 0: 146.76 → 61.12 million). This evidence describes a growth regime followed by numerical saturation; it neither isolates a continuous-time growth law nor proves the early growth is independent of every discretization choice. The old rhythm pilot contained saturated windows and is not a clean interpretive test of natural oscillation.

**Decision:** keep the existing rhythm result bounded; do not score this saturated signal against an external sequence. The next eligible native diagnostic would freeze a pre-ceiling comparison and use an explicit spatial scaling convention to check whether growth persists under a finer grid at matched elapsed time, preserving this result as a numerical control. Do not remove solver guards or change production. No arithmetic data, estimates about prime behavior, or live changes.

**Raw audit** `ranges-results.json`, SHA-256 `8930c0e2a690b09e005d58e65a781606dccf3d07afd8f8eb48dae5afcf82a477`, single trailing newline. Maxima/sample arrays have the order [max |ψ|, max |φ|, max |μ|, spatial contrast]. Missing event keys mean no detected hit.

```json
{"old_extrema_equal": 12, "bridge_series_equal": 6, "rows": [{"mu": false, "fixture": 0, "legacy": {"first": {"contrast_1e3": 244.0, "phi_ceiling": 758.0}, "counts": {"contrast_1e3": 880, "phi_ceiling": 523}, "maxima": [2287.7964374897383, 1000000.0, 0.0, 3633768621.113218], "samples": {"0": [0.9999999999999999, 0.5, 0.0, 0.0002905652368131391], "64": [1.3780266415238693, 0.5604973776058304, 0.0, 0.0004425272114803621], "256": [217.2650798585912, 843.6245260259758, 0.0, 4646.018889505438], "512": [1682.8725028366691, 251550.1242495727, 0.0, 206980630.91995317], "1024": [1893.110887486462, 1000000.0, 0.0, 698263525.5362098], "1280": [1674.2234777876577, 1000000.0, 0.0, 0.0]}, "obs_min": 0.0, "obs_max": 3633768621.113218}, "half": {"first": {"contrast_1e3": 241.5, "phi_ceiling": 754.5}, "counts": {"contrast_1e3": 1761, "phi_ceiling": 1052}, "maxima": [2293.181677122758, 1000000.0, 0.0, 3661318038.2739344], "samples": {"0": [0.9999999999999999, 0.5, 0.0, 0.0002905652368131391], "64": [1.3905656185945714, 0.5610413499737382, 0.0, 0.00044397627809733526], "256": [230.16470505739926, 965.5514482463922, 0.0, 6087.3882166782405], "512": [1698.869451912258, 258433.3033925935, 0.0, 222472411.04458603], "1024": [1890.6346698938592, 1000000.0, 0.0, 654418326.7240644], "1280": [1678.0633482707497, 1000000.0, 0.0, 0.0]}, "obs_min": 0.0, "obs_max": 3661110303.8113003}}, {"mu": false, "fixture": 1, "legacy": {"first": {"contrast_1e3": 263.0, "phi_ceiling": 774.0}, "counts": {"contrast_1e3": 876, "phi_ceiling": 507}, "maxima": [2291.288594304929, 1000000.0, 0.0, 3872768970.182144], "samples": {"0": [0.9, 0.5, 0.0, 0.00029431682328479123], "64": [1.1498581585301466, 0.5263840439911681, 0.0, 0.0003514155599217994], "256": [134.6460527814572, 248.2408859588238, 0.0, 414.81092902759275], "512": [1621.2104008230926, 209620.55895694962, 0.0, 139164909.2670086], "1024": [2003.410935449796, 1000000.0, 0.0, 1342751703.5310183], "1280": [1687.8647727859866, 1000000.0, 0.0, 0.0]}, "obs_min": 0.0, "obs_max": 3872768970.182144}, "half": {"first": {"contrast_1e3": 260.0, "phi_ceiling": 769.5}, "counts": {"contrast_1e3": 1755, "phi_ceiling": 1022}, "maxima": [2297.528080682287, 1000000.0, 0.0, 3897864044.8861194], "samples": {"0": [0.9, 0.5, 0.0, 0.00029431682328479123], "64": [1.1588867767152975, 0.5266099116178694, 0.0, 0.0003520615706553605], "256": [145.90967020665775, 295.68995513661787, 0.0, 590.8935336515369], "512": [1638.2741114689675, 216130.2437628026, 0.0, 150760096.54238984], "1024": [1993.6633960164133, 1000000.0, 0.0, 1299367217.381309], "1280": [1690.5356209495703, 1000000.0, 0.0, 0.0]}, "obs_min": 0.0, "obs_max": 3897712279.04269}}, {"mu": false, "fixture": 2, "legacy": {"first": {"contrast_1e3": 286.0, "phi_ceiling": 795.0}, "counts": {"contrast_1e3": 876, "phi_ceiling": 486}, "maxima": [2289.899870620187, 1000000.0, 0.0, 3973651427.4885993], "samples": {"0": [0.7999999999999999, 0.5, 0.0, 0.00030675701844963185], "64": [0.9379213633120964, 0.5075374231639742, 0.0, 0.0002988942607984816], "256": [54.34254149491244, 30.297520584929632, 0.0, 5.707410282878966], "512": [1510.9735011010414, 164533.38388914085, 0.0, 77356032.94680546], "1024": [2019.229166653983, 1000000.0, 0.0, 1696471130.639969], "1280": [1691.3477036491076, 1000000.0, 0.0, 0.0]}, "obs_min": 0.0, "obs_max": 3973651427.4885993}, "half": {"first": {"contrast_1e3": 283.5, "phi_ceiling": 791.0}, "counts": {"contrast_1e3": 1752, "phi_ceiling": 979}, "maxima": [2294.59149220834, 1000000.0, 0.0, 4027569831.5053816], "samples": {"0": [0.7999999999999999, 0.5, 0.0, 0.00030675701844963185], "64": [0.9438329401736621, 0.5075720148768103, 0.0, 0.0002991276760637392], "256": [61.424086282489604, 37.934769481490726, 0.0, 9.102047090157715], "512": [1528.6492803542071, 170197.2267190686, 0.0, 84440611.14981472], "1024": [2017.6697624653946, 1000000.0, 0.0, 1670867886.2387962], "1280": [1693.3294693510077, 1000000.0, 0.0, 0.0]}, "obs_min": 0.0, "obs_max": 4027569831.5053816}}, {"mu": true, "fixture": 0, "legacy": {"first": {"mu_ceiling": 105.0, "contrast_1e3": 174.0, "phi_ceiling": 972.0}, "counts": {"mu_ceiling": 1176, "contrast_1e3": 1107, "phi_ceiling": 309}, "maxima": [1894.6165439859574, 1000000.0, 10.0, 5648960588.80956], "samples": {"0": [0.9999999999999999, 0.5, 0.0, 0.0002905652368131391], "64": [1.6681001682151904, 0.5721417076178106, 0.5483806118555182, 0.00047295490237343936], "256": [732.1881542428508, 15426.154362638154, 10.0, 2378251.767262103], "512": [1662.7292007299454, 383096.14446525683, 10.0, 1153808248.7106566], "1024": [1889.4661754099711, 1000000.0, 10.0, 5479880149.283201], "1280": [1725.4562723442582, 1000000.0, 10.0, 146762985.21139246]}, "obs_min": 2516855.4482611744, "obs_max": 5648960588.80956}, "half": {"first": {"mu_ceiling": 103.5, "contrast_1e3": 172.0, "phi_ceiling": 973.5}, "counts": {"mu_ceiling": 2354, "contrast_1e3": 2217, "phi_ceiling": 614}, "maxima": [1956.9705103285005, 1000000.0, 10.0, 5080551564.698691], "samples": {"0": [0.9999999999999999, 0.5, 0.0, 0.0002905652368131391], "64": [1.6955894744115416, 0.5731095457161803, 0.5568497688341909, 0.0004754593049505507], "256": [750.2046120104882, 16398.294083878005, 10.0, 2719930.290368694], "512": [1658.906678449534, 385968.7519940827, 10.0, 1188429925.1618974], "1024": [1946.006796209006, 1000000.0, 10.0, 4890095602.888847], "1280": [1721.30211342197, 1000000.0, 10.0, 61117759.387235366]}, "obs_min": 2874534.785260936, "obs_max": 5080551564.698691}}, {"mu": true, "fixture": 1, "legacy": {"first": {"mu_ceiling": 122.0, "contrast_1e3": 190.0, "phi_ceiling": 1069.0}, "counts": {"mu_ceiling": 1159, "contrast_1e3": 1091, "phi_ceiling": 212}, "maxima": [1716.4228250314463, 1000000.0, 10.0, 4401129408.2323065], "samples": {"0": [0.9, 0.5, 0.0, 0.00029431682328479123], "64": [1.3007307014530953, 0.5296646056487648, 0.3545867336117236, 0.0003610730196297489], "256": [622.3242409335622, 9739.731493687723, 10.0, 896834.7176443], "512": [1615.703566922754, 353246.17129779595, 10.0, 1050881429.1021954], "1024": [1692.28180804176, 892844.8883482119, 10.0, 4324889678.067956], "1280": [1665.1535091123465, 1000000.0, 10.0, 809452476.6415036]}, "obs_min": 960587.0944124678, "obs_max": 4401129408.2323065}, "half": {"first": {"mu_ceiling": 120.5, "contrast_1e3": 188.0, "phi_ceiling": 1046.0}, "counts": {"mu_ceiling": 2320, "contrast_1e3": 2185, "phi_ceiling": 469}, "maxima": [1814.987698443058, 1000000.0, 10.0, 4763737661.516769], "samples": {"0": [0.9, 0.5, 0.0, 0.00029431682328479123], "64": [1.3161280901423886, 0.5299697808982723, 0.35806358810312156, 0.00036198928719738985], "256": [640.6862038082807, 10463.787817940616, 10.0, 1054650.6517070576], "512": [1613.3501947487223, 357464.2913205011, 10.0, 1082286951.3835282], "1024": [1800.094104760591, 940083.3006152777, 10.0, 4523865924.614119], "1280": [1642.0262427486298, 1000000.0, 10.0, 735417199.5938644]}, "obs_min": 1127691.4894508342, "obs_max": 4763737661.516769}}, {"mu": true, "fixture": 2, "legacy": {"first": {"mu_ceiling": 145.0, "contrast_1e3": 212.0, "phi_ceiling": 1014.0}, "counts": {"mu_ceiling": 1136, "contrast_1e3": 1069, "phi_ceiling": 267}, "maxima": [1902.7244631229448, 1000000.0, 10.0, 5737388101.217994], "samples": {"0": [0.7999999999999999, 0.5, 0.0, 0.00030675701844963185], "64": [1.014255489811504, 0.5078498612832062, 0.23472620514314513, 0.0003010547213712013], "256": [463.8425329317511, 4519.32183010996, 10.0, 174477.08634106186], "512": [1631.9869254048986, 320356.832196241, 10.0, 832500681.966606], "1024": [1893.1788143018348, 1000000.0, 10.0, 5734816226.079487], "1280": [1732.5818329016183, 1000000.0, 10.0, 465201974.711704]}, "obs_min": 190494.7995590701, "obs_max": 5737388101.217994}, "half": {"first": {"mu_ceiling": 143.0, "contrast_1e3": 209.5, "phi_ceiling": 1017.5}, "counts": {"mu_ceiling": 2275, "contrast_1e3": 2142, "phi_ceiling": 526}, "maxima": [1955.3734510373263, 1000000.0, 10.0, 5154374633.99443], "samples": {"0": [0.7999999999999999, 0.5, 0.0, 0.00030675701844963185], "64": [1.0228128272989492, 0.5078867662501493, 0.23633809910181328, 0.0003013377549792906], "256": [485.4529484158563, 4994.548341984382, 10.0, 215033.2495723377], "512": [1631.286770803705, 323973.4867370904, 10.0, 865194517.0140772], "1024": [1947.1206220903723, 1000000.0, 10.0, 5148169076.1034355], "1280": [1733.8411417673558, 1000000.0, 10.0, 354815219.6319813]}, "obs_min": 234292.2300624249, "obs_max": 5154176206.099358}}]}
```

## Checkpoint 25 — fixed-domain pre-ceiling spatial refinement, preregistration (2026-12-19)

**Version:** 0.1.26. Keep the original question: before considering any comparison with Riemann-zero spacings, check whether the numerical field behaviour persists under a finer mesh. This is not a memory/association test or an arithmetic comparison. Use the same three initial profiles and two μ modes on the unchanged exact NumPy solver (`bb877021810691223a0eb960a45493a2e351112a`), at dt=0.5 with time-scaled φ diffusion as in Checkpoint 24. Fix domain length 16 in each direction and compare 16×16 (h=1) and 32×32 (h=0.5). Rescale the existing diffusivities by 1/h² and the existing drift coefficient by 1/h; keep mode coupling, default LAP4 and all other coefficients fixed. This is a declared diagnostic scaling convention, not a proof of continuum equivalence. In particular, keep the same existing finite-edge gradient code and periodic diffusion; their mixed boundary convention remains a limitation. No resizing of live state or source edits.

**Frozen observation:** t=0,16,32,48,64 only, before observed ceilings in the old runs; check safety at every step and refuse the comparison on any ceiling, ψ reset, or non-finite value. Exact equality of initial fields on shared coordinates, six exact coarse final readbacks against the previous dt=0.5 receipt, and uniform-field controls at both sizes are mandatory. Observe φ contrast on the same 16×16 physical sample coordinates (fine grid restricted by stride two) to avoid confusing more pixels with greater variation. Also report full-grid ranges and the normalized L2 difference of shared-site φ. For each fixture ask if both t=64 contrasts rise above the shared t=0 value, then report if the fine/coarse t=64 contrast ratio is within the fixed [0.75, 1.25] pilot band. Neither agreement nor disagreement establishes a convergence order or proves that a stable rhythm exists. No prime/zero data enter the run.

**Reproduction:** exact `mesh.py` SHA-256 `c029dbf57c15567d3cfbcb5a6e45194ce6e59ea6e5e5a0c8524d9d499408c247`, copy the following block with one trailing newline. Run in CPython 3.12.16/NumPy 2.3.5 beside the source-pinned `core_pinned.py` and the previous `ranges-results.json` receipt. Retain the actual output and the narrow decision before advancing any new comparison.

```python
import contextlib, io, json, os, runpy
from dataclasses import replace
import numpy as np
assert np.__version__=='2.3.5'
os.environ['LINEUM_DEVICE']='numpy'
api=runpy.run_path('core_pinned.py')
assert not api['ExecutionPolicy'].uses_pytorch()
step=api['step_core']
names=('psi','phi','kappa','mu')
def initial(n,j):
    y,x=np.indices((n,n),dtype=float)*(16/n)
    p=.1+(.9-.1*j)*np.exp(-((x-6-j)**2+(y-8)**2)/20)
    f=.3+.2*np.exp(-((x-4)**2+(y-7+j)**2)/18)
    return dict(psi=(p*np.exp(1j*(x-y)/(9+j))).astype(np.complex128),
                phi=f,kappa=np.ones_like(f),mu=np.zeros_like(f))
def contrast(q):
    return float(sum(np.mean((q-np.roll(q,1,axis=a))**2) for a in (0,1))/2)
def run(n,j,on,constant=False):
    base=api['CoreConfig'](disable_quantum_noise=True)
    s=initial(n,j)
    if constant: s['psi'].fill(0);s['phi'].fill(.25)
    h=16/n; stride=n//16
    c=replace(base,use_mu=on,dt=.5,phi_diffusion_scales_with_dt=True,
              psi_diffusion=base.psi_diffusion/h**2,phi_diffusion=base.phi_diffusion/h**2,
              drift_strength=base.drift_strength/h)
    assert c.use_mode_coupling and c.stencil_type=='LAP4'
    data={}; out=io.StringIO()
    for i in range(129):
        if i:
            with contextlib.redirect_stdout(out):
                s=step({k:s[k].copy() for k in names},c)
            assert not s['telemetry']['is_nan']
        assert all(np.isfinite(s[k]).all() for k in names)
        assert not out.getvalue() and np.max(s['phi'])<c.phi_cap and np.max(s['mu'])<c.mu_cap
        if i in (0,32,64,96,128):
            q=s['phi'][::stride,::stride].copy()
            data[str(i//2)]=(q,[float(np.max(np.abs(s[k]))) for k in ('psi','phi','mu')]+[contrast(s['phi'])])
    return data
def main():
    old=json.load(open('ranges-results.json'))
    rows=[]
    for n in (16,32):
        a=run(n,0,False,True)
        assert all(np.array_equal(q,np.full((16,16),.25)) and d==[0.,.25,0.,0.] for q,d in a.values())
    for item in old['rows']:
        on=item['mu']; j=item['fixture']
        coarse=run(16,j,on); fine=run(32,j,on)
        assert all(np.array_equal(initial(16,j)[k],initial(32,j)[k][::2,::2]) for k in names)
        assert coarse['64'][1]==item['half']['samples']['64']
        times={}
        for t,(a,ar) in coarse.items():
            b,br=fine[t]
            v,w=contrast(a),contrast(b)
            times[t]=dict(coarse=ar,fine=br,common_contrast=[v,w],
                          common_relative_rms=float(np.linalg.norm(b-a)/np.linalg.norm(a)))
        v,w=times['64']['common_contrast']; start=times['0']['common_contrast'][0]
        rows.append(dict(mu=on,fixture=j,times=times,
          same_growth=(v>start and w>start),close_ratio=(.75<=w/v<=1.25)))
    print(json.dumps(dict(old_readbacks=6,constant_controls=2,rows=rows)))
if __name__=='__main__':main()
```

## Checkpoint 26 — early contrast trend survives a finer grid, not a rhythm claim (2026-12-19)

**Version:** 0.1.27. Ran the preregistered mesh control at `f48e2fd99e31321d719e659f4ac8c4f7800a7204`. Six exact t=64 coarse readbacks passed; the initial fields matched on all shared coordinates. Both constant-field controls passed through t=64. No ψ reset, ceiling or non-finite value occurred in this window. This covered twelve trajectories: two grid sizes for each fixture and arm.

| μ updates | Fixture | Shared initial contrast | t=64, 16×16 | t=64, 32×32 at shared points | Fine relative to coarse |
| --- | ---: | ---: | ---: | ---: | ---: |
| off | 0 | 2.905652e-4 | 4.439763e-4 | 4.433699e-4 | -0.137% |
| off | 1 | 2.943168e-4 | 3.520616e-4 | 3.527821e-4 | 0.205% |
| off | 2 | 3.067570e-4 | 2.991277e-4 | 3.005274e-4 | 0.468% |
| on | 0 | 2.905652e-4 | 4.754593e-4 | 4.740132e-4 | -0.304% |
| on | 1 | 2.943168e-4 | 3.619893e-4 | 3.625103e-4 | 0.144% |
| on | 2 | 3.067570e-4 | 3.013378e-4 | 3.027086e-4 | 0.455% |

**Observed:** both grids agree on the sign of the endpoint change in every pair. In both μ modes the first two fixtures show higher contrast at t=64 and the third one lower. All six final contrast values differ by less than 0.5% between meshes; the shared-point φ relative L2 distance ranges from 0.521% to 0.583%. This supports the *early, modest* contrast trend under this declared spatial scaling. It does not show that the later rapid growth survives mesh refinement, certify a continuum limit, or provide repeated events or validated internal frequencies. Comparing only the endpoint cannot demonstrate periodicity. The earlier saturation finding and negative rhythm pilot still stand.

**Decision:** keep the Riemann-zero comparison gate closed. Further native evidence would need separately frozen and observable repeat intervals that agree across resolutions **before** numerical clipping, with an independent control able to reject a smooth changing signal. No extrapolation from final contrast to event times, no arithmetic input, no private-source transfer, and no changes to the solver, whitepapers or live Grid.

**Raw receipt** `mesh-results.json`, SHA-256 `b301c17ee6bcba7edbd5e2c8a64f4b0d63ea2f804952a75e1fe2c4995cb7b3f6`, single trailing newline. Coarse/fine tuples give [max |ψ|, max |φ|, max |μ|, raw full-grid contrast]; compare only the shared-coordinate contrast across grids.

```json
{"old_readbacks": 6, "constant_controls": 2, "rows": [{"mu": false, "fixture": 0, "times": {"0": {"coarse": [0.9999999999999999, 0.5, 0.0, 0.0002905652368131391], "fine": [0.9999999999999999, 0.5, 0.0, 9.09060549834268e-05], "common_contrast": [0.0002905652368131391, 0.0002905652368131391], "common_relative_rms": 0.0}, "16": {"coarse": [1.0496826116596483, 0.5096884791403119, 0.0, 0.0003090882824553693], "fine": [1.0469473235225093, 0.5096301125588237, 0.0, 8.532491890175717e-05], "common_contrast": [0.0003090882824553693, 0.00030802980300816693], "common_relative_rms": 0.0028681012570761083}, "32": {"coarse": [1.1268159845968189, 0.5220440488215031, 0.0, 0.00033788410353291585], "fine": [1.1275947774317716, 0.5225898862456486, 0.0, 8.876233821916233e-05], "common_contrast": [0.00033788410353291585, 0.00033715205179729216], "common_relative_rms": 0.004298397501203112}, "48": {"coarse": [1.2354124383277116, 0.5379613981996776, 0.0, 0.00038067918931024584], "fine": [1.2394114942729622, 0.540154729291844, 0.0, 9.798764581350383e-05], "common_contrast": [0.00038067918931024584, 0.0003802735522406009], "common_relative_rms": 0.004956414864261706}, "64": {"coarse": [1.3905656185945714, 0.5610413499737382, 0.0, 0.00044397627809733526], "fine": [1.3881286583613843, 0.5635435348213523, 0.0, 0.000113160936156689], "common_contrast": [0.00044397627809733526, 0.0004433699406642495], "common_relative_rms": 0.005208903883950348}}, "same_growth": true, "close_ratio": true}, {"mu": false, "fixture": 1, "times": {"0": {"coarse": [0.9, 0.5, 0.0, 0.00029431682328479123], "fine": [0.9, 0.5, 0.0, 9.324399388751896e-05], "common_contrast": [0.00029431682328479123, 0.00029431682328479123], "common_relative_rms": 0.0}, "16": {"coarse": [0.9214662977939642, 0.503356157965645, 0.0, 0.0002962520416878536], "fine": [0.9193485317016378, 0.5033199341268032, 0.0, 8.268569831377452e-05], "common_contrast": [0.0002962520416878536, 0.00029542829591154313], "common_relative_rms": 0.002929649006993598}, "32": {"coarse": [0.9674340467274998, 0.5085051507568579, 0.0, 0.0003052945982598651], "fine": [0.9717507060370744, 0.5084216375837385, 0.0, 8.085943555235467e-05], "common_contrast": [0.0003052945982598651, 0.00030500148677553525], "common_relative_rms": 0.004387102578531987}, "48": {"coarse": [1.0464353346086877, 0.5159381803181773, 0.0, 0.000322937342374179], "fine": [1.0513126487261188, 0.5172392857579727, 0.0, 8.366327320168452e-05], "common_contrast": [0.000322937342374179, 0.00032328224283207485], "common_relative_rms": 0.005043644025664205}, "64": {"coarse": [1.1588867767152975, 0.5266099116178694, 0.0, 0.0003520615706553605], "fine": [1.1607745693055957, 0.5304496738789677, 0.0, 9.026798397619105e-05], "common_contrast": [0.0003520615706553605, 0.00035278208740139043], "common_relative_rms": 0.005267266944263526}}, "same_growth": true, "close_ratio": true}, {"mu": false, "fixture": 2, "times": {"0": {"coarse": [0.7999999999999999, 0.5, 0.0, 0.00030675701844963185], "fine": [0.7999999999999999, 0.5, 0.0, 0.00010065109624149011], "common_contrast": [0.00030675701844963185, 0.00030675701844963185], "common_relative_rms": 0.0}, "16": {"coarse": [0.8003247123845406, 0.5001290694091368, 0.0, 0.0002970164174352836], "fine": [0.7986330271749849, 0.500096522425771, 0.0, 8.463688922743681e-05], "common_contrast": [0.0002970164174352836, 0.0002960808836277631], "common_relative_rms": 0.0032439110415753624}, "32": {"coarse": [0.8220696900682084, 0.5012200133339737, 0.0, 0.00029221631935693704], "fine": [0.8238711990489166, 0.5011581461462041, 0.0, 7.840039660737922e-05], "common_contrast": [0.00029221631935693704, 0.0002919842924190868], "common_relative_rms": 0.004858473361606974}, "48": {"coarse": [0.8663387280649366, 0.5035657354338983, 0.0, 0.0002926015771442845], "fine": [0.8723146408352042, 0.503467689453019, 0.0, 7.650427207039928e-05], "common_contrast": [0.0002926015771442845, 0.0002932712793494266], "common_relative_rms": 0.00558474441725578}, "64": {"coarse": [0.9438329401736621, 0.5075720148768103, 0.0, 0.0002991276760637392], "fine": [0.9423738165932977, 0.5076028359851932, 0.0, 7.729784844016329e-05], "common_contrast": [0.0002991276760637392, 0.0003005273815922425], "common_relative_rms": 0.00582777369289525}}, "same_growth": false, "close_ratio": true}, {"mu": true, "fixture": 0, "times": {"0": {"coarse": [0.9999999999999999, 0.5, 0.0, 0.0002905652368131391], "fine": [0.9999999999999999, 0.5, 0.0, 9.09060549834268e-05], "common_contrast": [0.0002905652368131391, 0.0002905652368131391], "common_relative_rms": 0.0}, "16": {"coarse": [1.0596581769845703, 0.5097442190027924, 0.07875890120470681, 0.0003092421345349257], "fine": [1.0568184231960565, 0.5096856076824194, 0.07851386191597122, 8.536368837278929e-05], "common_contrast": [0.0003092421345349257, 0.0003081827464555183], "common_relative_rms": 0.0028680360967964975}, "32": {"coarse": [1.1724402868376869, 0.5226107177691542, 0.17914641264964065, 0.00033957280918296896], "fine": [1.1732854560753139, 0.5233056048081242, 0.17803211341826547, 8.918571019415095e-05], "common_contrast": [0.00033957280918296896, 0.00033882138437704425], "common_relative_rms": 0.004297567226964993}, "48": {"coarse": [1.3602726334261488, 0.5405034125860021, 0.32190512142857874, 0.0003889822694379443], "fine": [1.3659030801420666, 0.5434220632309629, 0.32080017178678, 0.0001000566751821385], "common_contrast": [0.0003889822694379443, 0.00038842767313529794], "common_relative_rms": 0.004953669002673951}, "64": {"coarse": [1.6955894744115416, 0.5731095457161803, 0.5568497688341909, 0.0004754593049505507], "fine": [1.6917501851804602, 0.5748270994868361, 0.5589547099157794, 0.00012094223986580527], "common_contrast": [0.0004754593049505507, 0.00047401316486942146], "common_relative_rms": 0.005211105143347018}}, "same_growth": true, "close_ratio": true}, {"mu": true, "fixture": 1, "times": {"0": {"coarse": [0.9, 0.5, 0.0, 0.00029431682328479123], "fine": [0.9, 0.5, 0.0, 9.324399388751896e-05], "common_contrast": [0.00029431682328479123, 0.00029431682328479123], "common_relative_rms": 0.0}, "16": {"coarse": [0.9276693892511796, 0.5033662020865174, 0.061505167581027774, 0.00029629965208864705], "fine": [0.9254966722512319, 0.503330033907875, 0.061336645348099315, 8.269764294575229e-05], "common_contrast": [0.00029629965208864705, 0.0002954756919127281], "common_relative_rms": 0.0029296072069559965}, "32": {"coarse": [0.9944077999934261, 0.5086220789355118, 0.133960034011634, 0.0003058451003718308], "fine": [0.9992539398073028, 0.5085389944241959, 0.13324411648335796, 8.099719111794398e-05], "common_contrast": [0.0003058451003718308, 0.00030554693562262806], "common_relative_rms": 0.004386544069878899}, "48": {"coarse": [1.1174511514240126, 0.5165066062581364, 0.22690507608807883, 0.00032566368036354655], "fine": [1.1233367629489954, 0.5182186177346113, 0.2270769020026799, 8.434287119146834e-05], "common_contrast": [0.00032566368036354655, 0.00032596978209429315], "common_relative_rms": 0.00504129122134556}, "64": {"coarse": [1.3161280901423886, 0.5299697808982723, 0.35806358810312156, 0.00036198928719738985], "fine": [1.3196013157448747, 0.5336622945924794, 0.3640019478234168, 9.273035822534952e-05], "common_contrast": [0.00036198928719738985, 0.00036251032666962513], "common_relative_rms": 0.005261948352333035}}, "same_growth": true, "close_ratio": true}, {"mu": true, "fixture": 2, "times": {"0": {"coarse": [0.7999999999999999, 0.5, 0.0, 0.00030675701844963185], "fine": [0.7999999999999999, 0.5, 0.0, 0.00010065109624149011], "common_contrast": [0.00030675701844963185, 0.00030675701844963185], "common_relative_rms": 0.0}, "16": {"coarse": [0.8040403331734814, 0.5001299472812151, 0.04704258699537618, 0.0002970226399257762], "fine": [0.8023195080373626, 0.5000974162898649, 0.04692452749577092, 8.463841648147143e-05], "common_contrast": [0.0002970226399257762, 0.0002960871076949232], "common_relative_rms": 0.0032438864638034146}, "32": {"coarse": [0.8374758588791666, 0.5012338040839239, 0.09871727033919504, 0.00029231807051530645], "fine": [0.8395101730193454, 0.5011722080941294, 0.09827749994034422, 7.842567464708945e-05], "common_contrast": [0.00029231807051530645, 0.0002920855715495558], "common_relative_rms": 0.004858142391155655}, "48": {"coarse": [0.9040082644826377, 0.5036465781459196, 0.15961820332655882, 0.00029318069953111964], "fine": [0.9109782969128425, 0.5035497265340206, 0.1588984677803101, 7.66483617345041e-05], "common_contrast": [0.00029318069953111964, 0.00029384527835396443], "common_relative_rms": 0.005583277590216665}, "64": {"coarse": [1.0228128272989492, 0.5078867662501493, 0.23633809910181328, 0.0003013377549792906], "fine": [1.0215487109108918, 0.5082011792059077, 0.23826792727133156, 7.784696147367863e-05], "common_contrast": [0.0003013377549792906, 0.00030270859012822466], "common_relative_rms": 0.005823643600060982}}, "same_growth": false, "close_ratio": true}]}
```

## Checkpoint 28 — pre-cap native return gate (frozen before execution)

Alpöge's [announcement](https://alpo.ge/remark.pdf) and the [formal-verification report](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) concern the critical-line statement, not an empirical correspondence between the temporal returns of this model and heights or gap patterns of known zeros. They neither validate the historical unreproduced spec7 claim nor reopen the negative spectral audits. At the owner's direction, keep the scientific question here on Lineum and its reported connection, not on memory or governance. This checkpoint tests only whether an observable spatial pattern of the native field demonstrably departs and returns before clipping; it neither takes arithmetic inputs nor tests a number-theoretic claim.

Reuse Checkpoint 27's two meshes, shared coordinates, three paired fixtures, native equations, controls on noise/forcing and identical φ reference at t=0. Sample densely every 0.5 units through t=64, rejecting nonfinite/clipped runs, warnings and reset. The observable is the full common-site φ profile minus its spatial mean (not an object-identity tracker). Compare the Euclidean distance to its own initial profile normalized by the initial centered norm, without making later profiles length-normalized. One departure is three consecutive samples at or above 10%; a return after that departure is three consecutive samples at or below 5%. An unchanged initial pattern does not count. Thresholds, separate near/far bands and dwell are fixed engineering definitions, not fitted to real or arithmetic data. For a fixture to pass require at least two returns on both meshes, equal count, with each onset within two samples at matching physical time. A pass would show only reference-profile recurrence for that fixture, not a physical object or a connection to Riemann. A negative is bounded to this observable, reference, windows and fixtures; do not lower thresholds or lengthen this window after seeing results. Control suite: uniform invalid, nonuniform static, mean-only shift, monotonic drift, single excursion, four genuine excursions, and an intentionally inconsistent pair.

Run the following exact code in an isolated directory using CPython 3.12.16 and NumPy 2.3.5. Save `lineum_core/math.py` from parent `88308f13ad8a5c8b899badba77955d9db55975a7` as `core_pinned.py` (Git blob `bb877021810691223a0eb960a45493a2e351112a`); save this block as `rnb.py` with SHA-256 `4932d747bae48cb1a7bdff4fe818d122b25a027f3d09ad4d1ee844dde3a02ff7`. The command is `python -B rnb.py`. No Core, whitepaper or public site changes.

```python
import contextlib, io, json, os, runpy
from dataclasses import replace
import numpy as np
assert np.__version__=='2.3.5'
os.environ['LINEUM_DEVICE']='numpy'
api=runpy.run_path('core_pinned.py')
assert not api['ExecutionPolicy'].uses_pytorch()
step=api['step_core']
names=('psi','phi','kappa','mu')
def initial(n,j):
    y,x=np.indices((n,n),dtype=float)*(16/n)
    p=.1+(.9-.1*j)*np.exp(-((x-6-j)**2+(y-8)**2)/20)
    f=.3+.2*np.exp(-((x-4)**2+(y-7+j)**2)/18)
    return dict(psi=(p*np.exp(1j*(x-y)/(9+j))).astype(np.complex128),
                phi=f,kappa=np.ones_like(f),mu=np.zeros_like(f))
def contrast(q):
    return float(sum(np.mean((q-np.roll(q,1,axis=a))**2) for a in (0,1))/2)
def run(n,j,on,constant=False):
    base=api['CoreConfig'](disable_quantum_noise=True)
    s=initial(n,j)
    if constant: s['psi'].fill(0);s['phi'].fill(.25)
    h=16/n; stride=n//16
    c=replace(base,use_mu=on,dt=.5,phi_diffusion_scales_with_dt=True,
              psi_diffusion=base.psi_diffusion/h**2,phi_diffusion=base.phi_diffusion/h**2,
              drift_strength=base.drift_strength/h)
    assert c.use_mode_coupling and c.stencil_type=='LAP4'
    data={}; out=io.StringIO()
    for i in range(129):
        if i:
            with contextlib.redirect_stdout(out):
                s=step({k:s[k].copy() for k in names},c)
            assert not s['telemetry']['is_nan']
        assert all(np.isfinite(s[k]).all() for k in names)
        assert not out.getvalue() and np.max(s['phi'])<c.phi_cap and np.max(s['mu'])<c.mu_cap
        if True:
            q=s['phi'][::stride,::stride].copy()
            data[i]=(q,[float(np.max(np.abs(s[k]))) for k in ('psi','phi','mu')]+[contrast(s['phi'])])
    return data
def observable(a):
    return (a-a.mean()).ravel()
def classify(seq):
    v=[observable(x) for x in seq]
    denom=np.linalg.norm(v[0])
    if denom<1e-12:return dict(valid=False,departures=[],returns=[])
    d=[float(np.linalg.norm(x-v[0])/denom) for x in v]
    far=near=0; away=False; departures=[]; returns=[]
    for i,x in enumerate(d):
        if not away:
            far=far+1 if x>=.10 else 0
            if far==3:
                departures.append(i-2); away=True; near=0
        else:
            near=near+1 if x<=.05 else 0
            if near==3:
                returns.append(i-2); away=False; far=0
    return dict(valid=True,departures=departures,returns=returns,
                final=round(d[-1],8),maximum=round(max(d),8))
def pair(a,b):
    return (len(a['returns'])>=2 and len(a['returns'])==len(b['returns'])
      and all(abs(x-y)<=2 for x,y in zip(a['returns'],b['returns'])))
def main():
    q=initial(16,0)['phi']; p=np.roll(q-q.mean(),4,axis=0)
    controls={
        'constant':[np.full_like(q,.25) for i in range(129)],
        'static':[q for i in range(129)],
        'offset_only':[q+.005*i for i in range(129)],
        'drift_out':[q+.01*i*p for i in range(129)],
        'one_excursion':[q+.35*np.sin(np.pi*i/128)**2*p for i in range(129)],
        'repeated':[q+.35*np.sin(np.pi*i/32)**2*p for i in range(129)]
    }
    receipt={k:classify(v) for k,v in controls.items()}
    assert not receipt['constant']['valid']
    assert all(receipt[x]['valid'] and not receipt[x]['returns'] for x in ('static','offset_only','drift_out'))
    assert len(receipt['one_excursion']['returns'])==1 and not pair(receipt['one_excursion'],receipt['one_excursion'])
    assert len(receipt['repeated']['returns'])==4 and pair(receipt['repeated'],receipt['repeated'])
    assert not pair({'returns':[5,19]},{'returns':[5,22]})
    rows=[]
    for on in (False,True):
        for j in range(3):
            cm=run(16,j,on); fm=run(32,j,on)
            assert np.array_equal(cm[0][0],fm[0][0])
            c=classify([cm[i][0] for i in range(129)])
            f=classify([fm[i][0] for i in range(129)])
            assert c['valid'] and f['valid']
            rows.append(dict(mu=on,fixture=j,coarse=c,fine=f,matched=pair(c,f)))
    print(json.dumps(dict(controls=receipt,rows=rows),sort_keys=True))
if __name__=='__main__':main()
```

## Checkpoint 29 — spatial profile changed but did not return

Executed frozen Checkpoint 28 from `2fc762416294548c362a82e8f0d4089643be5b3c` in an isolated cloud Python workspace. Exact Core and harness pins matched. Two executions produced byte-identical receipts under `cmp`; this is repeatability in one runtime, not independent reproduction. The synthetic repeated control produced four returns; the one-excursion control exactly one; static shape, offset-only, and monotonic drift produced zero. The uniform control was explicitly invalid and the synthetic mismatched pair was rejected. All six physical pairs were finite and below the configured caps through t=64. All twelve trajectories left their reference profile by the registered rule, but none returned. The maximum measured deviation for each occurred at the endpoint in this window; at that point the tested profiles differed from their references by about 20–40% in the registered centered norm. No convergence or identity of spatial objects is inferred.

**Decision:** zero of six matched pairs; no native return intervals to compare. This closes the registered early-time return test for these fixtures, not the general question of whether other regimes can exhibit recurrence. Do not equate growth with a rhythm or retune thresholds against this result. A further native recurrent-regime proposal requires independently justified field dynamics and its own preregistration, not arithmetic inputs, post hoc selection or another late/clipped run. The critical-line proof does not change this evidence gate. No arithmetic data, full-repository test, whitepaper or public site change.

Exact receipt (single JSON line plus LF), SHA-256 `bb30716b02de3a4a94bae20059cbfdfafa6dedf7feb951f05148b7d4a6991752  receipt.json`:

```json
{"controls": {"constant": {"departures": [], "returns": [], "valid": false}, "drift_out": {"departures": [10], "final": 1.28, "maximum": 1.28, "returns": [], "valid": true}, "offset_only": {"departures": [], "final": 0.0, "maximum": 0.0, "returns": [], "valid": true}, "one_excursion": {"departures": [23], "final": 0.0, "maximum": 0.35, "returns": [113], "valid": true}, "repeated": {"departures": [6, 38, 70, 102], "final": 0.0, "maximum": 0.35, "returns": [29, 61, 93, 125], "valid": true}, "static": {"departures": [], "final": 0.0, "maximum": 0.0, "returns": [], "valid": true}}, "rows": [{"coarse": {"departures": [47], "final": 0.34939165, "maximum": 0.34939165, "returns": [], "valid": true}, "fine": {"departures": [44], "final": 0.35509445, "maximum": 0.35509445, "returns": [], "valid": true}, "fixture": 0, "matched": false, "mu": false}, {"coarse": {"departures": [57], "final": 0.26570141, "maximum": 0.26570141, "returns": [], "valid": true}, "fine": {"departures": [52], "final": 0.27511389, "maximum": 0.27511389, "returns": [], "valid": true}, "fixture": 1, "matched": false, "mu": false}, {"coarse": {"departures": [70], "final": 0.19897701, "maximum": 0.19897701, "returns": [], "valid": true}, "fine": {"departures": [62], "final": 0.21236081, "maximum": 0.21236081, "returns": [], "valid": true}, "fixture": 2, "matched": false, "mu": false}, {"coarse": {"departures": [46], "final": 0.39419291, "maximum": 0.39419291, "returns": [], "valid": true}, "fine": {"departures": [44], "final": 0.3985071, "maximum": 0.3985071, "returns": [], "valid": true}, "fixture": 0, "matched": false, "mu": true}, {"coarse": {"departures": [56], "final": 0.28731965, "maximum": 0.28731965, "returns": [], "valid": true}, "fine": {"departures": [52], "final": 0.29600369, "maximum": 0.29600369, "returns": [], "valid": true}, "fixture": 1, "matched": false, "mu": true}, {"coarse": {"departures": [69], "final": 0.2086998, "maximum": 0.2086998, "returns": [], "valid": true}, "fine": {"departures": [61], "final": 0.22166991, "maximum": 0.22166991, "returns": [], "valid": true}, "fixture": 2, "matched": false, "mu": true}]}
```

## Checkpoint 30 — owner correction: audit what the equations leave out (2026-12-19)

**Owner direction, not experimental evidence:** Do not merely rerun the current equations as written. Check what the equations and existing measurements may be omitting. The owner's “music of the universe” is an analogy for a possibly non-acoustic physical pattern (frequency, vibration, light, echoes); it is not an assertion about audible sound, quantum origin, the golden ratio, or an observed relationship. This was an ordinary discussion after the agent suggested a resonance analogy, not an independent blinded intuition result.

**Evidence boundary:** Checkpoint 29 was a negative initial-pattern-return test, not an all-mode spectral measurement and not a verdict on every equation version. The arithmetic comparison gate remains closed. No comparison to zero-gap or prime-fraction data, parameter fitting, Core/whitepaper changes, or new experiment is authorized by this entry.

**Next permitted step:** Static audit of the pinned native update, its linear small-perturbation structure at the homogeneous reference and its dependence on background/field coupling. Separate mathematically supported implementation properties from physical proposals; distinguish path/observer choices from missing dynamics. Retain the finding and limits here before any frozen experiment is considered.

## Checkpoint 31 — source audit: actual wave path omitted by the last harness (2026-12-19)

**Method:** Static source inspection only. Exact Core file `lineum_core/math.py` at commit `791ea3e3c88a85998b66d6673fc5da26b4ce02cd`, blob `bb877021810691223a0eb960a45493a2e351112a`: configuration lines 202–233, NumPy diffusion stencil 243–274 and update 344–438, PyTorch wave dispatch and phase step 556–635, backend dispatch/aliases 762–779. Compare to the exact executable harness embedded in checkpoint 28, specifically the pinned `LINEUM_DEVICE=numpy` and default `physics_mode_psi=diffusion`. No numerical run or environment benchmark was performed.

**Finding:** The NumPy lane in checkpoint 29 updates `psi` with real diffusion/damping plus forcing/coupling; a complex field alone does not supply a rotating free-wave phase step. Near the noise-free empty reference with fixed positive `kappa`, the gradient of `phi` can drive `psi` at first order, but the energy returned to `phi` depends on `abs(psi)^2` and vanishes at first order. This directional linearization is only an unclipped/feasible perturbation observation around that reference, not a proof against nonlinear oscillations or transients around other backgrounds. Recurrence of the whole initial shape is also a different observable from the spectrum of the response.

**An existing genuinely different equation path:** The PyTorch wave branch multiplies Fourier components by a unit-magnitude phase factor in its free substep. Selecting a wave label while on the NumPy backend does not route into that implementation. The full PyTorch update is not unitary: optional filtering, obstacle projection or damping, energy transfer, and boundary absorption can change the response. In particular its absorbing belt is six *cells*, not a fixed physical width under mesh refinement; selecting a finer mesh while keeping this belt unchanged is not the same physical comparison. The free wave substep itself already implies modes of its declared numerical operator. Seeing those in a homogeneous periodic control is a positive control for the measurement, not an emergent result.

**Interpretation:** Preserve the earlier negative under its original configuration. It does not test the actual phase-propagating branch. Neither this source audit, the analytic control, nor generic wave modes prove a physical law, a golden-ratio relationship, a quantum mechanism, or a connection to Riemann zeros. No prime/zero data were used. No Core, whitepaper, portal, or production changes.

**Next gate:** Before any further experiment, freeze one arithmetic-free native spectroscopy protocol: distinguish a matched diffusion null and an analytically predictable free-wave positive control from the existing wave path with independently specified geometry. Require overlap of repeated small-perturbation frequencies (different spatial excitations; amplitudes may differ) and a same-physical-domain refinement check with explicitly comparable boundary handling. Predeclare phase-sensitive observations, physical time/grid scaling, aliases, numerical thresholds, and no-go rules; don't lead with a zero-spacing target. If the geometry or boundary cannot be held comparable without a Core change, stop and document that dependency before proposing a change. The external comparison gate stays closed.

## Checkpoint 32 — historical overlap: spectrum and wave branch were already studied (2026-12-19)

**Correction of scope:** “Omitted” in checkpoint 31 applies to the recent checkpoint 29 harness, not to the full project history. The owner asked explicitly whether the proposed work duplicated older research. This was an archival readback only, with no numerical rerun and no new claim about primes or zeros.

- **Older frequency study:** `whitepapers/2-cosmology/hypotheses/23-cosmo-hyp-spectral-stability.md` (blob `f4ee65232114a621952c4dec1d65c476ff902f26`) documents FFT peaks of central `abs(psi)`, repeated seeds and a reported under-0.5% peak variation. It is labelled Draft. Do not equate its reported repetition with an independently reproduced result or with a phase-resolved modal measurement. The archival `output_wp/archive/spec6_false_s41_20260215_023130/spec6_false_s41_multi_spectrum_summary.csv` (blob `a7896a3919410726840dc1d1bc4ceca5b15078a6`) and locked-run `output_wp/runs/spec6_false_s41_20260311_211511/spec6_false_s41_multi_spectrum_summary.csv` (blob `50eb64b20b1d9d956b16eeef667d6d7f4e0c464b`) were fetched and decoded: they are spatial summaries of dominant peaks, not the underlying phase time series or the cross-seed receipt. They are distinct archived outputs. The historical Core whitepaper explicitly distinguishes its spectral reporting time label in seconds from the dimensionless integration step; the presence of a Hz column is not evidence that the measured frequency is physically calibrated.
- **Older actual wave lane:** `whitepapers/1-core/experiments/validation/hydrogen_wave_core.md` (blob `b7619c3f8db748d6c2761d1e626060999fbd3767`) describes diffusion initialization followed by `wave_baseline` for a 2D bound-state analogue with an imposed potential, not an unconstrained resonance test. Its accompanying `hydrogen_wave_sweep.csv` (blob `253d62e871db5430e248ba8be37bd3f2078a9e42`) contains retained energy/radius/boundary summary rows; it does not contain a phase-frequency response or establish lossless full Core dynamics. `tests/test_wave_core.py` (blob `085e302e7c70c5dadcee45fe479bb70eaa8cd264`) defines reversal, norm, bound-state and projected-wave smoke checks; source presence is not fresh pass evidence. `scripts/validation_core.py` (blob `59818298f675e0a4789f4d4248ecc4c9fa454e48`) also defines a driven-versus-undriven wave comparison whose retained observable in code is total norm, not phase-sensitive modal stability. All source blobs named above were read at `fe969719b875c5b85b30078e5499981515f139ed`.

**No duplicate sweep:** The project already measured dominant amplitude peaks and exercised wave propagation; neither should be represented as a new proposal or blindly repeated. The narrower discriminator not established by the sources inspected is a single controlled comparison of phase-sensitive native mode frequencies across spatial excitations and comparable physical resolutions against a diffusion null and a known free-wave control. No global archival absence is claimed. Before execution, check any candidate archived protocol against that exact differential, reuse its verified results where equivalent, and then freeze only missing controls. The arithmetic comparison gate stays closed.

## Checkpoint 33 — archive discrimination and mesh-scaling guard (2026-12-19)

**Question.** Does an archived measurement already test the same phase-sensitive frequency after changing the position of a small excitation and refining the same physical domain? The owner authorized continuation of this narrow check. This checkpoint is a static archive/source read, not a new experiment.

**Sources inspected at `6deef0d1397094ce0c08259408b47a5a5e89aca9`.**
- `whitepapers/1-core/01-core-lineum.md`, blob `edc63b0d150b3b616ff8a108ea47a4f89b6a6c37`, C1–C3 and Appendix E: the older programme did explicitly propose changing window length, the reporting time label, and grid size. The four named Appendix E runs are marked TBD for regeneration under `875fc4e`; C1–C3 are test expectations, not a completed phase-sensitive comparison. The canonical single-run result in Appendix F is not that comparison.
- `whitepapers/1-core/experiments/03-core-exp-misc.md`, blob `379e767466a831a7c1131346942f1456b163a903`: earlier draft already proposed dispersion, a pulse test, and convergence, but its results checklist is unfilled. Reuse the distinction between those observables; do not cite planned file names as measured data.
- `whitepapers/2-cosmology/hypotheses/08-cosmo-hyp-spectral-mirror.md`, blob `1ef3092da514661c148d1475a14940180a745116`, describes aligning extracted bands and constructing a phase-shifted sum for a different question; it is not raw complex response under two excitations of one unchanged model. The same applies to the intervention and derived spectral comparisons in `22-cosmo-hyp-spectral-balance.md`, blob `147b0b11d70d54fe9cb742a039694420477b4cdb`. Their reported phase-related operations cannot serve as this run's phase-frequency measurement.
- `scripts/validation_core.py`, blob `59818298f675e0a4789f4d4248ecc4c9fa454e48`: the playground supports different initialized orbital shapes, but retains scalar time metrics and a final phase snapshot. A final phase map is not a phase trajectory. Default-branch code search was discovery only; conclusions use sources fetched at the pinned develop commit. No claim is made that an equivalent run cannot exist in uninspected archives.

**Practical guard from `lineum_core/math.py`**, blob `bb877021810691223a0eb960a45493a2e351112a`: the FFT symbol uses unit cell spacing (the isotropic branch explicitly uses `d=1.0`); the coupled `torch.gradient` calls use default spacing rather than a declared physical step, and the absorbing belt is fixed in cells. A larger `N` with identical coefficients does not establish one unchanged physical model. Disabling the absorbing belt isolates a periodic FFT substep for calibration; it does not make the entire step periodic, because the coupled gradient calls are not periodic by default. A homogeneous free-wave calibration can recover frequencies known from its operator and must not be presented as emergent evidence.

**Decision and next gate.** No equivalent verified result was found in the inspected sources. Do not rerun the old amplitude FFT, compare different orbital preparation procedures as if only the impulse position changed, or interpret matching frequencies without checking domain and units. Before a scientific run, document exactly how every active spatial term and boundary is held comparable under refinement. If that cannot be done with existing controls, stop at the dependency rather than editing Core or relabelling a numerical artefact. A future frozen protocol must distinguish the known free-wave calibration and the matched diffusion null from a genuinely coupled comparison. No simulation, Core changes, prime/zero data, or cross-comparison were made in this checkpoint.

## Checkpoint 34 — stock boundary equivalence is blocked; terms that can be held fixed (2026-12-19)

**Scope.** The owner asked to continue after the archive check. This is a static dimensional audit of pinned `lineum_core/math.py` (blob `bb877021810691223a0eb960a45493a2e351112a`) at `ef24205a94fffb1a5f67c642565b8c9d53c680e4`; no simulation or software change. Distinguish representability of the same experiment from any observed frequency.

**Choose the comparison before any fit.** Let the side of the physical comparison square be L at both resolutions, using model length and simulation time units rather than SI. The grid interval is h=L/N. Refining N to 2N halves h. At the same simulation time step, keeping an unchanged second-derivative coefficient in the unit-cell code quarters its long-wavelength physical value; a first-derivative term with unchanged coefficient halves. Reversely, representing fixed physical coefficients requires multiplying cell-space second-derivative coefficients by four and the first-derivative coefficient by two, subject to the selected stencil and explicit stability checks. Neither factor is fitted to any spectrum.

| Active term at the pinned implementation | Necessary handling for a refinement comparison |
|---|---|
| FFT phase propagation, cell-space symbol (lines 469–500, 575–578) | Scale `psi_diffusion` as h⁻² at fixed time units; use same stencil and modes resolved on both grids. Optional low pass is in cycles per cell; leave it off for the first controlled case rather than silently changing its physical cutoff. |
| Coupled drift from the phi gradient (537–539) | Scale `drift_strength` as h⁻¹ before the local limiter; `torch.gradient` is one-sided at the outside and is not made periodic by disabling the mask. |
| Phi diffusion (676–686) | Scale cell-space diffusion as h⁻² using the same stencil and the same kappa field in physical coordinates. Select explicit time-step scaling if changing dt; do not confuse a per-update coefficient with a per-time coefficient. |
| Local source/sink (661–674) | Coupling branch is per-time local. In the alternate reaction branch the implementation also multiplies by (128/N)²: keeping the same effective local rate requires compensating that explicit size factor, or holding use_mode_coupling fixed and using the other branch. Do not mix branches across resolutions. |
| Boundary handling (595–633), including fixed outer wall | Native absorbing mask is on six cells for N>12. At N=32 and 64 its physical widths are 6L/32 and 6L/64, respectively. It is not a tunable width in CoreConfig; disabling it removes, rather than preserves, both the absorbing strip and hard outer zero. Kappa projection is not a replacement: kappa also enters coupling and diffusion. Soft blending and the projected obstacle ring have separate cell-based widths. |

**Result.** With the stock absorbing wall active, no existing configuration knob holds its nonzero physical width fixed at two different resolutions of the same box. Merely switching it off for both runs would test a different boundary and would not establish a periodic *coupled* update. A same-grid two-position observation could be a useful diagnostic, but it does not pass the two-resolution test. Do not freeze or run either one as though it settles the stated hypothesis.

**Next scoped change or fallback.** Keep production Core unchanged in this checkpoint. The smallest next candidate is an isolated research calculation with an absorbing profile specified in model length units and a declared outer boundary (including consistent placement of the hard wall); replicate the stock strip at one reference resolution and use the same physical profile at the second. Before an official test, pin its implementation and controls and verify the actual masks/rates and wall coordinates in model units without looking at any frequency. An entirely periodic control is admissible separately only if all active operators in that control use compatible periodic handling; its predictable modes still only calibrate the measurement. If neither condition can be met without expanding scope, leave the experiment blocked. No frequencies, prime or zero data, coupled resonance result, changes to Core or whitepapers, or claims about a physical law follow from this audit.

## Checkpoint 35 — preregistration: isolated boundary geometry unit check (2026-12-19)

**Question.** Can a standalone reference mask keep the absorbing region and hard wall in the same model coordinates under refinement while reproducing the stock mask at one reference resolution? This gates only the geometry mechanism from checkpoint 34. This is not a wave simulation, a new Core implementation, a frequency selection, or a test of a natural law.

**Freeze before execution.** In a normalized periodic carrier of side 1, use nodal coordinates i/N and physical wall coordinates 0 and 31/32 in both axes; width is 6/32. The wall is at index 31 on 32 nodes and 62 on 64 nodes. The fine grid has one node outside on the high side in each axis, zeroed rather than moving the wall. The closest-wall distance selects bands strictly inside the width; wall and exterior are zero. Inside the strip a single multiplier exp(-20 dt) applies, including corners; dt=1/8 model units. Reproduce geometry and multiplier at N=32 before requiring exact equality at all 1024 shared nodes. The fixed-six-cell fine strip and a moved fine wall must both be caught. Freeze the exact inventory, transition, corner, and wall checks below. Any failure means STOP and record the receipt; no tolerance changes. This test does not verify the FFT seam, convergence of coupled spatial terms, timing behavior of a propagating packet, or the absence of reflections.

**Implementation and execution.** Pure JavaScript, single isolated hosted V8 calculation with no dependencies, network, filesystem, Core/solver call, or data inputs. Evaluate exactly twice and require identical serialized results and all checks true. Record both-run agreement and the exact receipt. The source mapping is the pinned Core mask and hard zero at lines 621–635 (same core blob `bb877021810691223a0eb960a45493a2e351112a`); the stock check independently enumerates the corresponding stock pixel rule.

```javascript
(() => {
  const DT = 1/8, RATE = 20;
  const f = Math.exp(-RATE*DT);
  function stock(i,j) {
    const n=32;
    const d = Math.min(i,j,n-1-i,n-1-j);
    return d===0 ? 0 : d<6 ? f : 1;
  }
  function testMask(n, i, j, width=6*n/32, wall=31*n/32) {
    const d=Math.min(i,j,wall-i,wall-j);
    return d<=0 ? 0 : d<width ? f : 1;
  }
  function tab(n, mult, wall) {
    const counts={zero:0,damped:0,clear:0,outside:0,wall:0};
    for(let i=0;i<n;i++) for(let j=0;j<n;j++) {
      const d=Math.min(i,j,wall-i,wall-j);
      const q=mult(n,i,j);
      if(q===0) counts.zero++; else if(q===f) counts.damped++; else if(q===1) counts.clear++;
      if(d<0) counts.outside++; else if(d===0) counts.wall++;
    }
    return counts;
  }
  let stockMismatch=0, matchedMismatch=0, fixedCellsMismatch=0, movingWallMismatch=0;
  for(let i=0;i<32;i++) for(let j=0;j<32;j++) {
    const q=testMask(32,i,j);
    stockMismatch+=Number(q!==stock(i,j));
    matchedMismatch+=Number(q!==testMask(64,2*i,2*j));
    fixedCellsMismatch+=Number(q!==testMask(64,2*i,2*j,6,62));
    movingWallMismatch+=Number(q!==testMask(64,2*i,2*j,12,63));
  }
  const coarse=tab(32,testMask,31), fine=tab(64,testMask,62);
  const same=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const checks=[
    stockMismatch===0, matchedMismatch===0, fixedCellsMismatch>0, movingWallMismatch>0,
    same(coarse,{zero:124,damped:500,clear:400,outside:0,wall:124}),
    same(fine,{zero:375,damped:2200,clear:1521,outside:127,wall:248}),
    testMask(64,12,32)===1 && testMask(64,11,32)===f && testMask(64,50,32)===1 && testMask(64,51,32)===f,
    testMask(64,2,2)===f && testMask(64,2,32)===f,
    testMask(64,62,32)===0 && testMask(64,63,32)===0
  ];
  return {checks,stockMismatch,matchedMismatch,fixedCellsMismatch,movingWallMismatch,coarse,fine,dt:DT,rate:RATE,factor:f};
})()
```

## Checkpoint 36 — isolated boundary geometry unit check: PASS (2026-12-19)

Exact JS from checkpoint 35 at `2614fa0329543493f6bc60222a7bbaddf8ab7315` ran twice in hosted V8. Both serialized receipts were identical; all nine checks passed. The geometry mask exactly matched the coarse reference and preserved every shared sample (1,024/1,024) across refinement. The two deliberately wrong alternatives were detected: fixed six cells on the fine mesh disagreed at 276 shared samples, and moving the wall to its last sampled node disagreed at 61. Counts distinguish hard wall, exterior, absorbing interior, and unchanged interior. The damping factor itself is analytically prescribed, not fitted.

```json
{
  "checks": [
    true,
    true,
    true,
    true,
    true,
    true,
    true,
    true,
    true
  ],
  "stockMismatch": 0,
  "matchedMismatch": 0,
  "fixedCellsMismatch": 276,
  "movingWallMismatch": 61,
  "coarse": {
    "zero": 124,
    "damped": 500,
    "clear": 400,
    "outside": 0,
    "wall": 124
  },
  "fine": {
    "zero": 375,
    "damped": 2200,
    "clear": 1521,
    "outside": 127,
    "wall": 248
  },
  "dt": 0.125,
  "rate": 20,
  "factor": 0.0820849986238988
}
```

**What this resolves:** the geometry implementation has a viable, independently checkable matched-mask construction without a production Core change. **What it does not resolve:** no wave was propagated and there is no measured frequency, reflection limit, convergence claim, or cross-model inference. This unit check does not exercise injection into the actual solver, the periodic carrier seam, or coupled gradients. Next, in a separate pinned test, verify that an isolated experimental solver copy actually applies this profile at the intended substep and preserves its declared boundary at every time step; validate against the stock 32-grid wave update and analytic free-wave/diffusion controls before any decision-relevant spectroscopy. Do not treat equality of mask samples as equality of the full simulation. No Lineum Core, public whitepapers, or deployments changed.

## Checkpoint 37 — preregistration: integration of the matched wall in an isolated solver copy (2026-12-19)

**Question.** Does the matched boundary from checkpoint 36 actually run at the intended stage of the pinned PyTorch wave solver without changing the 32-node reference update or any disabled/diffusion cases? The scope is implementation validation, not spectroscopy. The live solver, Core source, whitepapers and web remain unchanged. The owner additionally asked for explanatory figures during the research; the three-panel figure communicated this geometric comparison, not a propagated wave or a new numerical claim.

**Freeze.** Original `lineum_core/math.py` Git blob `bb877021810691223a0eb960a45493a2e351112a` at `dadbe797e5dbf40837b60c5ff0ef7ad9e7ad504b`. The isolated harness loads exact stock and a copy replacing only the PML block, with per-step measurements at that stage. Eight updates each; two grids, synthetic nonzero deterministic field, declared wall/band, no quantum noise, no mu update, no LPF. Stock 32 versus trial 32 must match all fields at every step exactly; trial 64 must enforce zero at wall/exterior during the boundary stage and at step end; attenuation must match the declared constant to less than 1e-14 and the interior must remain exact at the boundary stage. Stock 64 must differ detectably at the intended fine wall, and disabling the wall or selecting diffusion must leave exact stock parity. Abort on nonfinite/cap/fold, failed checks or invalid environment. No propagation/convergence interpretation across the two grids at this stage. In particular this protocol does not verify reflection behavior or mode stability.

**Execution.** Run the exact harness below with Python 3.12.16, NumPy 2.3.5 and CPU PyTorch 2.9.1+cpu, single-thread deterministic native backend, with its source pin as the positional argument; store stdout/exit status. Two exact identical JSON receipts and all booleans true are needed for PASS. Unsupported or unavailable native backend = BLOCKED; no NumPy substitution, no fake torch shim. Isolated checkout-independent harness SHA-256 `ad83163d215a0bad7a85959bd86cff4aa1b9603bcd38ae31ddf8eabf1a09f993` including final newline. The exact byte source and compile-only harness syntax were checked locally before registration; the mathematical solver was not executed.

```python
import hashlib, importlib.util, json, os, sys, types
from dataclasses import replace
from pathlib import Path
import numpy as np
import torch

os.environ["LINEUM_DEVICE"] = "torch-cpu"
torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
p = Path(sys.argv[1])
raw = p.read_bytes()
blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
assert blob == "bb877021810691223a0eb960a45493a2e351112a"
src = raw.decode("utf-8")
key = "        # --- HARD PADDING WALL & PML Absorbing Boundary"
stop = "        amp_post = torch.abs(psi)"
start = src.index(key)
end = src.index(stop, start)
assert src.count(key) == 1
assert "pml_depth = 6" in src[start:end] and "psi[-1, :] = 0.0" in src[start:end]
replacement = """        if not cfg.disable_pml:
            assert size in (32, 64)
            ix = torch.arange(size, device=device)
            wall = 31 * size // 32
            width = 6 * size // 32
            near = torch.minimum(ix, wall - ix)
            distance = torch.minimum(near[:, None], near[None, :])
            strip = distance < width
            opaque = distance <= 0
            before_wall = psi.clone()
            psi = psi * torch.exp(-20.0 * strip.to(phi.dtype) * cfg.dt)
            psi[opaque] = 0.0
            wall_records.append((before_wall.numpy().copy(), psi.numpy().copy()))

"""
def module(name, body):
    m = types.ModuleType(name)
    sys.modules[name] = m
    m.wall_records = []
    exec(compile(body, name, "exec"), m.__dict__)
    assert m.ExecutionPolicy.uses_pytorch()
    assert str(m.ExecutionPolicy.get_device()) == "cpu"
    return m

stock = module("stock_core", src)
trial = module("wall_core", src[:start] + replacement + src[end:])
def cfg(m, n, mode="wave_baseline", disabled=False):
    ratio = n / 32
    return m.CoreConfig(dt=0.125, psi_diffusion=0.05*ratio**2,
        phi_diffusion=0.05*ratio**2, drift_strength=-0.004*ratio,
        physics_mode_psi=mode, disable_pml=disabled, disable_quantum_noise=True,
        wave_lpf_enabled=False, phi_diffusion_scales_with_dt=True, use_mu=False)
def initial(n):
    x = np.arange(n)/n
    i,j = np.meshgrid(x,x)
    psi = (0.08 + 0.02*np.cos(2*np.pi*i))*np.exp(1j*(i + 2*j))
    phi = 0.2 + 0.02*np.cos(2*np.pi*j)
    return dict(psi=psi, phi=phi, kappa=np.ones((n,n)), mu=np.zeros((n,n)))
def same(a,b):
    return all(np.array_equal(a[k],b[k]) for k in ("psi","phi","kappa","mu"))
def no_guard(s):
    t = s["telemetry"]
    return not(t["cap_triggers"] or t["fold_triggers"] or t["is_nan"]) and all(np.isfinite(s[k]).all() for k in ("psi","phi","kappa","mu"))
def repeat(m,n,mode="wave_baseline",disabled=False):
    s=initial(n)
    out=[]
    for _ in range(8):
        s=m.step_core(s,cfg(m,n,mode,disabled))
        out.append(s)
    return out

stock32=repeat(stock,32); trial32=repeat(trial,32)
logs32=trial.wall_records[:]; trial.wall_records.clear()
stock64=repeat(stock,64); trial64=repeat(trial,64)
logs64=trial.wall_records[:]; trial.wall_records.clear()
off64stock=repeat(stock,64,disabled=True); off64trial=repeat(trial,64,disabled=True)
diff64stock=repeat(stock,64,"diffusion"); diff64trial=repeat(trial,64,"diffusion")
assert not trial.wall_records
ix=np.arange(64)
near=np.minimum(ix,62-ix)
d=np.minimum(near[:,None],near[None,:])
zero=d<=0
band=(d>0)&(d<12)
inside=d>=12
f=np.exp(-20*.125)
atten=max(float(np.max(np.abs(b[band]-f*a[band]))) for a,b in logs64)
inside_error=max(float(np.max(np.abs(b[inside]-a[inside]))) for a,b in logs64)
wall_after=max(float(np.max(np.abs(b[zero]))) for a,b in logs64)
wall_final=max(float(np.max(np.abs(t["psi"][zero]))) for t in trial64)
stock_at_new_wall=max(float(np.max(np.abs(t["psi"][62,1:62]))) for t in stock64)
band_input=max(float(np.max(np.abs(a[band]))) for a,b in logs64)
checks={
    "matched_stock32_each_step":all(same(a,b) for a,b in zip(stock32,trial32)),
    "recorded_one_wave_boundary_per_step_each_mesh": len(logs32)==len(logs64)==8,
    "fine_wall_exact_at_boundary_and_step_end": wall_after==0 and wall_final==0,
    "fine_strip_matches_declared_factor":atten<1e-14 and band_input>1e-4,
    "fine_interior_unchanged_during_boundary_substep":inside_error==0,
    "stock_fine_wrong_wall_is_detectable":stock_at_new_wall>1e-8,
    "disabled_mask_changes_no_output":all(same(a,b) for a,b in zip(off64stock,off64trial)),
    "diffusion_branch_unchanged":all(same(a,b) for a,b in zip(diff64stock,diff64trial)),
    "no_numeric_guards_or_nonfinite":all(no_guard(t) for runs in (stock32,trial32,stock64,trial64,off64stock,off64trial,diff64stock,diff64trial) for t in runs)
}
print(json.dumps(dict(checks=checks,versions=dict(python=sys.version.split()[0],numpy=np.__version__,torch=torch.__version__),stock_blob=blob,attenuation_error=atten,inside_error=inside_error,wall_after=wall_after,wall_final=wall_final,stock_at_new_wall=stock_at_new_wall,band_input_max=band_input,steps=8,case="boundary integration only"),sort_keys=True,allow_nan=False))
raise SystemExit(0 if all(checks.values()) else 1)
```

## Checkpoint 38 — matched-wall integration with the real CPU wave backend: PASS (2026-12-19)

The exact preregistered executable and source pin from `e9ea085b25e9367ccc7bfff4beaa11a97299108d` ran in two fresh Python processes on the isolated CPU backend; both exited 0, stdout was byte-identical with SHA-256 `6d8da59fc15a28046edc1f70bf6ab28d562e844953805c7df52868cf1b2bd0e2`. Python 3.12.16 / NumPy 2.3.5 / PyTorch 2.9.1+cpu. Runtime installation was restricted to the scratch dependency directory. No repository code, web, deployment, or live environment was changed.

```json
{"attenuation_error": 0.0, "band_input_max": 0.10006711536483272, "case": "boundary integration only", "checks": {"diffusion_branch_unchanged": true, "disabled_mask_changes_no_output": true, "fine_interior_unchanged_during_boundary_substep": true, "fine_strip_matches_declared_factor": true, "fine_wall_exact_at_boundary_and_step_end": true, "matched_stock32_each_step": true, "no_numeric_guards_or_nonfinite": true, "recorded_one_wave_boundary_per_step_each_mesh": true, "stock_fine_wrong_wall_is_detectable": true}, "inside_error": 0.0, "steps": 8, "stock_at_new_wall": 0.008213690576850756, "stock_blob": "bb877021810691223a0eb960a45493a2e351112a", "versions": {"numpy": "2.3.5", "python": "3.12.16", "torch": "2.9.1+cpu"}, "wall_after": 0.0, "wall_final": 0.0}
```

**Interpretation.** The 32-node stock reference was preserved at every checked step, and the 64-node experimental mask really acted at the intended runtime boundary substep: the inside stayed unchanged there, the strip was damped exactly as specified on this fixture, and the declared wall remained zero through each completed update. The original 64-node code did not put the wall at that same position. Disabling the mask and selecting diffusion preserved stock output. This closes the isolated mask integration check, not solver convergence, reflection characterization, or a detection of a rhythm.

**Next gate:** freeze and run a separately scoped physical-control calibration (known free-wave response and a matched nonoscillating diffusion response), with observables in model units and explicit no-go thresholds, before looking at coupled response spectra. Check attenuation/reflection behavior for a propagating packet and comparability under spatial/time refinement; the present eight-step nonzero fixture verifies operation placement, not modal stability. Explanatory visuals should show what is actually measured and distinguish schematic controls from observed response. No arithmetic comparator or zero-spacing run in this checkpoint.

## Checkpoint 39 — preregistration: known phase rotation and nonoscillating diffusion controls (2026-12-19)

**Question.** Does the real native solver and observation distinguish an analytically prescribed phase rotation from decay without phase rotation? Calibrate the readout in a homogeneous periodic control independently of any resonance hypothesis. Here the absorbing wall is deliberately OFF, both fields have no active nonperiodic coupling terms, and this does not repeat the validated wall integration. It does not characterize reflections in the coupled finite box; that remains a separate next gate.

**Frozen design.** CPU PyTorch, exact Core math blob `bb877021810691223a0eb960a45493a2e351112a`, Python 3.12.16 / NumPy 2.3.5 / torch 2.9.1+cpu, deterministic single thread. Unit side carrier, two grid sizes (32, 64), two times per step (1/8, 1/16), two known spatial input modes (one and two cycles along one axis), two backend paths (wave and diffusion), same duration 2 model time units. Fixed coefficient D=.01 in model units with cell-space rescaling. Initial amplitude .1, no noise, no active drift/phi reaction/mu, no filter, no wall. This is a linear calibration control of a known operator, not inference of new frequencies.

**Exact predictions and thresholds.** For mode k at n cells, LAP4 eigenvalue lambda=-4 sin²(pi k/n). The wave multiplier per step is exp(i D n² lambda dt), so signed phase at time t is D n² lambda t and amplitude stays 1 relative to input. The stock diffusion multiplier is 1+dt(D n² lambda-.005), positive in all cases: its phase stays zero and its amplitude rises to the power of the completed step count. Compare the entire complex field and complex modal projection to the discrete predictions; thresholds, continuous-limit consistency, no-alias gates and machine guards are frozen in the exact harness. The expected finer-grid improvement is a discretization check, not a law discovery. Stop if checks fail; do not retune. Run twice, require byte-identical complete JSON, and keep two signed phase/amplitude traces (same settings) for an explanatory figure labeled as calibration. No scientific execution at registration; pinned source and syntax checked.

Harness SHA-256 `637fdb9f78a51afd7772442106a87131123815e538ff603ab4aed091cf42f6f9` including final newline. Its only argument is the exact stock math file. No repo code or production changes.

```python
import hashlib, json, os, sys, types
from pathlib import Path
import numpy as np
import torch

os.environ["LINEUM_DEVICE"] = "torch-cpu"
torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
assert sys.version.split()[0]=="3.12.16" and np.__version__=="2.3.5" and torch.__version__=="2.9.1+cpu"
data=Path(sys.argv[1]).read_bytes()
blob=hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
assert blob=="bb877021810691223a0eb960a45493a2e351112a"
m=types.ModuleType("lineum_calibration_core")
sys.modules[m.__name__]=m
exec(compile(data,m.__name__,"exec"),m.__dict__)
assert m.ExecutionPolicy.uses_pytorch() and str(m.ExecutionPolicy.get_device())=="cpu"
D=.01
T=2
rows=[]
series={}
for n in (32,64):
    x=np.arange(n)/n
    for dt in (1/8,1/16):
        for k in (1,2):
            basis=np.broadcast_to(np.exp(2j*np.pi*k*x)[None,:],(n,n)).copy()
            init=.1*basis
            lam=-4*np.sin(np.pi*k/n)**2
            omega=D*n**2*lam
            for mode in ("wave_baseline","diffusion"):
                cfg=m.CoreConfig(dt=dt,psi_diffusion=D*n**2,drift_strength=0.,reaction_strength=0.,
                    use_mode_coupling=False,use_mu=False,disable_quantum_noise=True,
                    disable_pml=True,wave_lpf_enabled=False,physics_mode_psi=mode,stencil_type="LAP4")
                z=np.zeros((n,n))
                s=dict(psi=init.copy(),phi=z.copy(),kappa=np.ones((n,n)),mu=z.copy())
                phase=0.
                prev=1.+0j
                max_field_error=0.
                max_phase_step=0.
                guards=False
                trace=[[0.,0.,1.]]
                for step in range(1,int(T/dt)+1):
                    s=m.step_core(s,cfg)
                    amp=np.vdot(basis,s["psi"])/(.1*n*n)
                    angle=float(np.angle(amp*np.conj(prev)))
                    phase+=angle
                    prev=amp
                    t=step*dt
                    observed_expected=np.exp(1j*omega*t) if mode=="wave_baseline" else (1+dt*(omega-.005))**step
                    max_field_error=max(max_field_error,float(np.max(np.abs(s["psi"]-init*observed_expected))))
                    max_phase_step=max(max_phase_step,abs(angle))
                    tele=s["telemetry"]
                    guards=bool(guards or tele["is_nan"] or tele["cap_triggers"] or tele["fold_triggers"] or not np.isfinite(s["psi"]).all() or np.any(s["phi"]!=0))
                    trace.append([t,phase,float(abs(amp))])
                expect_phase=omega*T if mode=="wave_baseline" else 0.
                expect_amp=1. if mode=="wave_baseline" else (1+dt*(omega-.005))**int(T/dt)
                passed=bool(not guards and max_field_error<1e-10 and abs(phase-expect_phase)<1e-10 and abs(abs(amp)-expect_amp)<1e-10 and max_phase_step<np.pi/2 and abs(amp)>0.01)
                rows.append(dict(n=n,dt=dt,k=k,mode=mode,measured_phase=phase,expect_phase=float(expect_phase),measured_amp=float(abs(amp)),expect_amp=float(expect_amp),max_field_error=max_field_error,pass_case=passed))
                if n==64 and dt==1/16 and k==2:
                    series[mode]={"points":trace,"omega":float(omega)}
cont=[dict(n=n,k=k,error=float(abs((-4*D*n**2*np.sin(np.pi*k/n)**2)/(-D*(2*np.pi*k)**2)-1))) for n in (32,64) for k in (1,2)]
refine=all(cont[k+2]["error"]<cont[k]["error"]<.02 for k in range(2))
passed=len(rows)==16 and all(r["pass_case"] for r in rows) and refine
print(json.dumps(dict(pass_all=passed,better_with_refinement=bool(refine),continuous_phase_rate_errors=cont,rows=rows,series=series,blob=blob,env=dict(python=sys.version.split()[0],numpy=np.__version__,torch=torch.__version__)),sort_keys=True,allow_nan=False))
raise SystemExit(0 if passed else 1)
```

## Checkpoint 40 — known-signal calibration: wave PASS, diffusion FAIL; full gate closed (2026-12-19)

The frozen checkpoint 39 harness at `4477f0c2ad11a0432c2666cc4b502e2380d3288e` ran in two fresh CPU PyTorch processes with the declared versions. Both exited 1; stdout was byte-identical with hash `2e5f94fea6c0b7e9f8ccd146e1f1672955b06dbbbc9db3502a353f422485cc36`. The output carried two entries of the stock fail-safe reset warning (its log label says GPU even though both runs explicitly verified the CPU backend). All eight wave cases agreed with the analytical discrete wave, worst absolute field error under 3.2e-15, and finer-grid continuous rate error decreased in both modes. All eight diffusion cases failed the frozen full-field check. In the illustrated 64, dt=1/16, k=2 diffusion trace the output magnitude becomes zero starting at t=1.5, where the accumulated phase value is no longer a valid measurement. Do not select only the successful part and call the gate passed.

**Source-level explanation to verify, not a new experiment.** The preregistered diffusion reference added damping and diffusion in a single Euler expression, but the code damps first and evaluates the stencil on the damped field (lines 654–655). In the homogeneous case the correct native reference multiplier is (1-.005 dt)(1+D n² lambda dt), not 1+dt(D n² lambda-.005). This accounts for a systematic reference discrepancy even before unstable short-wavelength contamination. Independently, the configured explicit diffusion parameters violate a full-grid stability gate: for the highest-frequency LAP4 mode lambda=-8, the factor magnitude exceeds 1 even on the coarser tested grid at the smaller dt. This is a plausible cause of the amplified numerical noise and resets, not evidence of oscillation or an intrinsic mechanism. No post-hoc corrections or reruns in this checkpoint.

**Next gate.** First predeclare a new diffusion-only calibration using independently calculated full-grid stability at both resolutions, exact ordered-substep reference, and a high-mode negative control. Keep the failed receipt and do not change the thresholds of the original run. Already-passed wave results are not rerun without need. Only after a stable nonoscillating control passes should we calibrate packet reflection or measure coupled modes. No prime/zero data, core changes, or physical-law claims. The explanatory plot must distinguish expected lines from measured points and omit meaningless phase after zero amplitude.

**Exact JSON receipt** (stdout also contains the two lines `!!! LINEUM FAIL-SAFE (GPU): Numeric divergence detected. Resetting Psi. !!!`):
```json
{"better_with_refinement": true, "blob": "bb877021810691223a0eb960a45493a2e351112a", "continuous_phase_rate_errors": [{"error": 0.003208635955039063, "k": 1, "n": 32}, {"error": 0.012785169233342053, "k": 2, "n": 32}, {"error": 0.0008029324607687904, "k": 1, "n": 64}, {"error": 0.003208635955039063, "k": 2, "n": 64}], "env": {"numpy": "2.3.5", "python": "3.12.16", "torch": "2.9.1+cpu"}, "pass_all": false, "rows": [{"dt": 0.125, "expect_amp": 1.0, "expect_phase": -0.7870349146836809, "k": 1, "max_field_error": 1.962615573354719e-16, "measured_amp": 0.9999999999999999, "measured_phase": -0.7870349146836815, "mode": "wave_baseline", "n": 32, "pass_case": true}, {"dt": 0.125, "expect_amp": 0.44150237827521094, "expect_phase": 0.0, "k": 1, "max_field_error": 2.2896259521961347e-05, "measured_amp": 0.4417309929685076, "measured_phase": -1.2215643780624364e-16, "mode": "diffusion", "n": 32, "pass_case": false}, {"dt": 0.125, "expect_amp": 1.0, "expect_phase": -3.117894348337694, "k": 2, "max_field_error": 2.8609792490763985e-16, "measured_amp": 1.0000000000000002, "measured_phase": -3.117894348337695, "mode": "wave_baseline", "n": 32, "pass_case": true}, {"dt": 0.125, "expect_amp": 0.030794546219890324, "expect_phase": 0.0, "k": 2, "max_field_error": 2.551769136529018e-05, "measured_amp": 0.03086922182991319, "measured_phase": -1.2292851516010946e-16, "mode": "diffusion", "n": 32, "pass_case": false}, {"dt": 0.0625, "expect_amp": 1.0, "expect_phase": -0.7870349146836809, "k": 1, "max_field_error": 2.6083227424051477e-16, "measured_amp": 1.0000000000000007, "measured_phase": -0.7870349146836814, "mode": "wave_baseline", "n": 32, "pass_case": true}, {"dt": 0.0625, "expect_amp": 0.4461371393704455, "expect_phase": 0.0, "k": 1, "max_field_error": 1.1254334773898537e-05, "measured_amp": 0.4462496826516228, "measured_phase": -2.872447576653336e-17, "mode": "diffusion", "n": 32, "pass_case": false}, {"dt": 0.0625, "expect_amp": 1.0, "expect_phase": -3.117894348337694, "k": 2, "max_field_error": 3.536113709135232e-16, "measured_amp": 1.0000000000000022, "measured_phase": -3.1178943483376944, "mode": "wave_baseline", "n": 32, "pass_case": true}, {"dt": 0.0625, "expect_amp": 0.03719729494352281, "expect_phase": 0.0, "k": 2, "max_field_error": 1.2066566506693799e-05, "measured_amp": 0.03723748526508945, "measured_phase": 2.693218949694514e-16, "mode": "diffusion", "n": 32, "pass_case": false}, {"dt": 0.125, "expect_amp": 1.0, "expect_phase": -0.7889343820272622, "k": 1, "max_field_error": 3.043353698243897e-15, "measured_amp": 0.9999999999999996, "measured_phase": -0.7889343820272896, "mode": "wave_baseline", "n": 64, "pass_case": true}, {"dt": 0.125, "expect_amp": 0.4406206197803326, "expect_phase": 0.0, "k": 1, "max_field_error": 4262.970118282026, "measured_amp": 0.4408493572574912, "measured_phase": -8.058792919426743e-13, "mode": "diffusion", "n": 64, "pass_case": false}, {"dt": 0.125, "expect_amp": 1.0, "expect_phase": -3.1481396587347237, "k": 2, "max_field_error": 4.438858753925007e-16, "measured_amp": 0.9999999999999974, "measured_phase": -3.1481396587347255, "mode": "wave_baseline", "n": 64, "pass_case": true}, {"dt": 0.125, "expect_amp": 0.029657009620947635, "expect_phase": 0.0, "k": 2, "max_field_error": 7710.969056509479, "measured_amp": 0.02972979641015172, "measured_phase": 4.732204006363791e-10, "mode": "diffusion", "n": 64, "pass_case": false}, {"dt": 0.0625, "expect_amp": 1.0, "expect_phase": -0.7889343820272622, "k": 1, "max_field_error": 3.1671775324958466e-15, "measured_amp": 0.9999999999999961, "measured_phase": -0.7889343820272913, "mode": "wave_baseline", "n": 64, "pass_case": true}, {"dt": 0.0625, "expect_amp": 0.4452688897586506, "expect_phase": 0.0, "k": 1, "max_field_error": 142045.33771996349, "measured_amp": 0.0, "measured_phase": -1.7079031062690646e-10, "mode": "diffusion", "n": 64, "pass_case": false}, {"dt": 0.0625, "expect_amp": 1.0, "expect_phase": -3.1481396587347237, "k": 2, "max_field_error": 4.926614671774132e-16, "measured_amp": 0.9999999999999972, "measured_phase": -3.1481396587347263, "mode": "wave_baseline", "n": 64, "pass_case": true}, {"dt": 0.0625, "expect_amp": 0.03597040435477406, "expect_phase": 0.0, "k": 2, "max_field_error": 252727.88720990228, "measured_amp": 0.0, "measured_phase": 1.3883590618712638e-09, "mode": "diffusion", "n": 64, "pass_case": false}], "series": {"diffusion": {"omega": -1.5740698293673618, "points": [[0.0, 0.0, 1.0], [0.0625, -3.583893345306172e-17, 0.9013388792158944], [0.125, -4.709025783578697e-17, 0.8124117751861669], [0.1875, -7.641534013349562e-17, 0.732258318908094], [0.25, -1.0366625208413834e-16, 0.660012892461136], [0.3125, -1.018442911972444e-16, 0.5948952807589615], [0.375, -9.47460438150755e-17, 0.5362022456101074], [0.4375, -1.1016845796806389e-16, 0.48329993109126024], [0.5, -1.2938609419098536e-16, 0.4356170182149152], [0.5625, -1.0349813638471807e-16, 0.392638554965202], [0.625, -8.39692038258405e-17, 0.35390039506928345], [0.6875, -1.4794368607260973e-16, 0.3189841854458101], [0.75, -1.506670781221336e-16, 0.2875128481973218], [0.8125, -1.603223069709054e-16, 0.259146508354344], [0.875, -1.2692140804238782e-16, 0.2335788233928166], [0.9375, -2.169344953523562e-16, 0.21053367488544886], [1.0, -6.85617419665342e-17, 0.189762186558454], [1.0625, -4.36114906027452e-15, 0.1710400365501548], [1.125, -1.3502855386520034e-14, 0.1541650348451712], [1.1875, 4.314495292492065e-13, 0.13895493972165163], [1.25, -2.056535069433336e-12, 0.12524548963028792], [1.3125, 6.9236114787339614e-12, 0.11288862925610488], [1.375, -1.1173053592866516e-10, 0.10175091059636543], [1.4375, 1.3883590618712638e-09, 0.09171205183520215], [1.5, 1.3883590618712638e-09, 0.0], [1.5625, 1.3883590618712638e-09, 0.0], [1.625, 1.3883590618712638e-09, 0.0], [1.6875, 1.3883590618712638e-09, 0.0], [1.75, 1.3883590618712638e-09, 0.0], [1.8125, 1.3883590618712638e-09, 0.0], [1.875, 1.3883590618712638e-09, 0.0], [1.9375, 1.3883590618712638e-09, 0.0], [2.0, 1.3883590618712638e-09, 0.0]]}, "wave_baseline": {"omega": -1.5740698293673618, "points": [[0.0, 0.0, 1.0], [0.0625, -0.09837936433546023, 0.999999999999999], [0.125, -0.19675872867092006, 1.0000000000000004], [0.1875, -0.29513809300638066, 1.0000000000000016], [0.25, -0.39351745734184046, 1.0000000000000009], [0.3125, -0.4918968216773021, 0.9999999999999987], [0.375, -0.5902761860127573, 1.0000000000000024], [0.4375, -0.6886555503482221, 0.9999999999999978], [0.5, -0.7870349146836814, 1.0000000000000004], [0.5625, -0.8854142790191422, 1.0], [0.625, -0.9837936433546011, 1.0000000000000007], [0.6875, -1.0821730076900626, 1.0], [0.75, -1.1805523720255218, 0.9999999999999984], [0.8125, -1.278931736360982, 0.9999999999999978], [0.875, -1.3773111006964434, 1.000000000000002], [0.9375, -1.4756904650319032, 1.0000000000000009], [1.0, -1.5740698293673632, 1.0000000000000004], [1.0625, -1.6724491937028236, 0.9999999999999988], [1.125, -1.7708285580382845, 0.9999999999999956], [1.1875, -1.869207922373744, 0.9999999999999991], [1.25, -1.9675872867092035, 0.9999999999999991], [1.3125, -2.0659666510446635, 0.9999999999999989], [1.375, -2.1643460153801244, 0.9999999999999993], [1.4375, -2.2627253797155857, 0.9999999999999981], [1.5, -2.3611047440510453, 0.9999999999999993], [1.5625, -2.4594841083865044, 0.9999999999999981], [1.625, -2.557863472721966, 0.9999999999999989], [1.6875, -2.656242837057425, 0.9999999999999983], [1.75, -2.754622201392885, 0.9999999999999976], [1.8125, -2.8530015657283463, 0.9999999999999991], [1.875, -2.9513809300638068, 1.0000000000000013], [1.9375, -3.0497602943992663, 0.9999999999999977], [2.0, -3.1481396587347263, 0.9999999999999972]]}}}
```

## Checkpoint 41 — preregistration: stable native diffusion control and deliberate old-step counterexample (2026-12-19)

**Question.** Does the ordered stock diffusion update pass a nonoscillating reference once all grid modes are constrained to decay, and does the previous fine-grid time step demonstrably amplify an explicitly supplied high mode? This is a new bounded calibration, not a retroactive PASS for checkpoint 40. Retain the already-passed wave receipt unchanged. No coupling, noise, walls, or prime/zero data enter this control.

**Frozen design.** Same pinned stock source blob `bb877021810691223a0eb960a45493a2e351112a`, CPU PyTorch 2.9.1+cpu, NumPy 2.3.5, Python 3.12.16; deterministic single thread; D=.01, background damping G=.005, unit box and two mesh sizes (32/64). Use dt=1/512 and 1/1024, duration 0.5 model time (256/512 steps), one or two cycles, amplitude .1. In native code the local damping occurs first, so exact signed modal multiplier is F=(1-G dt)(1+D n² lambda dt). For all represented LAP4 modes lambda lies in [-8,0]; require both ends strictly between 0 and 1, all monitored amplitudes positive and decreasing, maximum field discrepancy divided by the input amplitude less than 1e-9, normalized quadrature below 1e-10, finite fields and no cap/fold. Do not compare to a new fitted curve. Include the finest alternating checkerboard on 64, fixed amplitude 1e-8: eight stable steps with dt=1/512 must decay, and three deliberately unstable steps at the exact failed fine dt=1/16 must grow and alternate sign according to the same equation. That counterexample is intentionally short and must not trigger guards. Any failed gate stops the inference; no threshold adjustment. Require two fresh process runs, exact JSON agreement and all gates true before reporting a PASS. This does not test the wave strip or physical Lineum resonances.

Exact harness SHA-256 `d899e18e2ae8c8f56c90aa4597531bf515be1c9115e13699202c71b59caa765b` including final newline. Its only argument is the stock math file. The pinned source and compile-only harness syntax were checked locally at registration, no model execution.

```python
import hashlib, json, os, sys, types
from pathlib import Path
import numpy as np
import torch

os.environ["LINEUM_DEVICE"]="torch-cpu"
torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
assert sys.version.split()[0]=="3.12.16" and np.__version__=="2.3.5" and torch.__version__=="2.9.1+cpu"
data=Path(sys.argv[1]).read_bytes()
blob=hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
assert blob=="bb877021810691223a0eb960a45493a2e351112a"
m=types.ModuleType("lineum_stable_diffusion_core")
sys.modules[m.__name__]=m
exec(compile(data,m.__name__,"exec"),m.__dict__)
assert m.ExecutionPolicy.uses_pytorch() and str(m.ExecutionPolicy.get_device())=="cpu"
D=.01
G=.005
def factor(n,dt,lam):
    return (1-G*dt)*(1+D*n*n*lam*dt)
def run(n,dt,k,steps,amplitude,checker=False):
    a=np.arange(n)
    if checker:
        basis=(1-2*((a[:,None]+a[None,:])%2)).astype(np.complex128)
        lam=-8.
    else:
        basis=np.broadcast_to(np.exp(2j*np.pi*k*a/n)[None,:],(n,n)).copy()
        lam=float(-4*np.sin(np.pi*k/n)**2)
    f=factor(n,dt,lam)
    cfg=m.CoreConfig(dt=dt,psi_diffusion=D*n*n,drift_strength=0.,reaction_strength=0.,
        use_mode_coupling=False,use_mu=False,disable_quantum_noise=True,
        disable_pml=True,wave_lpf_enabled=False,physics_mode_psi="diffusion",stencil_type="LAP4")
    init=amplitude*basis
    z=np.zeros((n,n))
    s=dict(psi=init.copy(),phi=z.copy(),kappa=np.ones((n,n)),mu=z.copy())
    error=0.
    quad=0.
    bad=False
    monotone=True
    last_mag=1.
    signed=[]
    trace=[[0.,1.,1.]]
    for step in range(1,steps+1):
        s=m.step_core(s,cfg)
        psi=s["psi"]
        obs=np.vdot(basis,psi)/(amplitude*n*n)
        expected=f**step
        error=max(error,float(np.max(np.abs(psi-init*expected)))/amplitude)
        quad=max(quad,float(abs(obs.imag)))
        mon=bool(abs(obs)<=last_mag+1e-12 and obs.real>0.)
        monotone=monotone and mon
        last_mag=float(abs(obs))
        t=s["telemetry"]
        bad=bool(bad or t["is_nan"] or t["cap_triggers"] or t["fold_triggers"] or not np.isfinite(psi).all() or np.any(s["phi"]!=0))
        signed.append(float(obs.real))
        if step%(max(1,steps//16))==0:
            trace.append([step*dt,float(obs.real),expected])
    return dict(n=n,dt=dt,k=k,steps=steps,factor=f,observed=signed[-1],expected=f**steps,max_relative_field_error=error,quadrature=quad,no_guard=not bad,monotone=monotone,trace=trace),signed
rows=[]
for n in (32,64):
    for dt in (1/512,1/1024):
        for k in (1,2):
            r,_=run(n,dt,k,int(.5/dt),.1)
            lo,hi=factor(n,dt,-8),factor(n,dt,0)
            r.update(full_grid_multiplier_interval=[lo,hi],passed=bool(0<lo<=hi<1 and r["no_guard"] and r["monotone"] and r["quadrature"]<1e-10 and r["max_relative_field_error"]<1e-9))
            rows.append(r)
mild,sm=run(64,1/512,0,8,1e-8,checker=True)
bad,sb=run(64,1/16,0,3,1e-8,checker=True)
assert len(sb)==3
high_safe=bool(0<mild["factor"]<1 and mild["no_guard"] and mild["monotone"] and mild["max_relative_field_error"]<1e-9)
high_detect=bool(bad["factor"] < -1 and bad["no_guard"] and bad["max_relative_field_error"]<1e-9 and sb[0]<-1 and sb[1]>abs(sb[0]) and sb[2]<-sb[1])
ok=len(rows)==8 and all(r["passed"] for r in rows) and high_safe and high_detect
print(json.dumps(dict(pass_all=ok,rows=rows,high_mode_stable=mild,high_mode_old_step=bad,detect_old_growth=high_detect,high_mode_stable_pass=high_safe,blob=blob,env=dict(python=sys.version.split()[0],numpy=np.__version__,torch=torch.__version__)),sort_keys=True,allow_nan=False))
raise SystemExit(0 if ok else 1)
```

## Checkpoint 42 — stable diffusion and old-step counterexample: PASS (2026-12-19)

The exact checkpoint 41 harness at `6c0bc54d0acdbebb8eda61189db6bcf14ff2602e` ran in two fresh processes. Both exited 0 with byte-identical stdout SHA-256 `ff5deabeb23ea47ca858ffff3f6ca95913c2232ed9d26c4f27bb7c95813dfa17` and the declared stock blob/runtime. Eight stable trajectories matched the ordered-substep diffusion result, stayed positive and decreasing, and triggered no guards. Worst discrepancy normalized by initial amplitude was 2.14e-14. This is a new bounded success; checkpoint 40 remains a failed protocol.

The deliberate shortest representable mode on the fine mesh behaved exactly as predicted: signed per-step multiplier about +0.36 at the stable time step and -19.47 at the old one. The second therefore flipped sign and grew in all three allowed updates. This establishes concrete amplification capacity of the old explicit update, not proof of the exact source of contamination in the unrelated low-mode fixture. No guard was invoked in either short checkerboard test. This is a numerically induced oscillation, not a behavior to promote as a stable physical rhythm.

**Next gate:** wave phase readout and nonoscillating diffusion controls are now verified for the stated homogeneous periodic calibrations. Before a coupled comparison, test a propagating packet and quantify what returns from the fixed absorbing boundary under refinement versus a reflective control; do not measure free-mode beating or incoming tails as reflection without an independent guard. Then freeze only a minimal coupled candidate with independently fixed geometry and excitations. No arithmetic target, physical-law claim, Core changes, or deployment.

**Exact JSON receipt:**
```json
{"blob": "bb877021810691223a0eb960a45493a2e351112a", "detect_old_growth": true, "env": {"numpy": "2.3.5", "python": "3.12.16", "torch": "2.9.1+cpu"}, "high_mode_old_step": {"dt": 0.0625, "expected": -7385.155479243844, "factor": -19.4739125, "k": 0, "max_relative_field_error": 0.0, "monotone": false, "n": 64, "no_guard": true, "observed": -7385.15547924386, "quadrature": 0.0, "steps": 3, "trace": [[0.0, 1.0, 1.0], [0.0625, -19.47391250000022, -19.4739125], [0.125, 379.2332680576534, 379.2332680576563], [0.1875, -7385.15547924386, -7385.155479243844]]}, "high_mode_stable": {"dt": 0.001953125, "expected": 0.0002820889515777508, "factor": 0.359996484375, "k": 0, "max_relative_field_error": 2.5849394142282115e-18, "monotone": true, "n": 64, "no_guard": true, "observed": 0.00028208895157775344, "quadrature": 0.0, "steps": 8, "trace": [[0.0, 1.0, 1.0], [0.001953125, 0.3599964843749988, 0.359996484375], [0.00390625, 0.12959746876235975, 0.1295974687623596], [0.005859375, 0.04665463313834817, 0.04665463313834834], [0.0078125, 0.016795503909610713, 0.016795503909610775], [0.009765625, 0.006046322360766506, 0.006046322360766446], [0.01171875, 0.0021766547932738807, 0.0021766547932738707], [0.013671875, 0.0007835880732765867, 0.0007835880732765859], [0.015625, 0.00028208895157775344, 0.0002820889515777508]]}, "high_mode_stable_pass": true, "pass_all": true, "rows": [{"dt": 0.001953125, "expected": 0.8192758874663305, "factor": 0.999221653096879, "full_grid_multiplier_interval": [0.839991796875, 0.999990234375], "k": 1, "max_relative_field_error": 3.0562657329293366e-15, "monotone": true, "n": 32, "no_guard": true, "observed": 0.819275887466334, "passed": true, "quadrature": 3.1490874333444284e-17, "steps": 256, "trace": [[0.0, 1.0, 1.0], [0.03125, 0.9876188850219427, 0.9876188850219434], [0.0625, 0.9753910620519868, 0.9753910620519866], [0.09375, 0.9633146331641531, 0.9633146331641521], [0.125, 0.951387723930903, 0.9513877239309022], [0.15625, 0.9396084831322027, 0.9396084831322021], [0.1875, 0.9279750824681866, 0.9279750824681849], [0.21875, 0.9164857162753759, 0.9164857162753747], [0.25, 0.9051386012464248, 0.9051386012464226], [0.28125, 0.8939319761533154, 0.8939319761533133], [0.3125, 0.8828641015739993, 0.8828641015739978], [0.34375, 0.8719332596224132, 0.8719332596224114], [0.375, 0.8611377536818365, 0.8611377536818347], [0.40625, 0.8504759081415575, 0.8504759081415544], [0.4375, 0.8399460681367893, 0.8399460681367866], [0.46875, 0.8295465992918211, 0.8295465992918185], [0.5, 0.819275887466334, 0.8192758874663305]]}, {"dt": 0.001953125, "expected": 0.45695850472681343, "factor": 0.9969454454100091, "full_grid_multiplier_interval": [0.839991796875, 0.999990234375], "k": 2, "max_relative_field_error": 1.6262049547602304e-15, "monotone": true, "n": 32, "no_guard": true, "observed": 0.456958504726815, "passed": true, "quadrature": 3.382710778154774e-16, "steps": 256, "trace": [[0.0, 1.0, 1.0], [0.03125, 0.9522309603372242, 0.9522309603372254], [0.0625, 0.9067438018247556, 0.9067438018247547], [0.09375, 0.8634295211914123, 0.8634295211914129], [0.125, 0.8221843221476105, 0.82218432214761], [0.15625, 0.7829093666528306, 0.7829093666528293], [0.1875, 0.7455105380648344, 0.7455105380648326], [0.21875, 0.7098982156029974, 0.7098982156029973], [0.25, 0.6759870595853252, 0.6759870595853248], [0.28125, 0.6436958069244724, 0.643695806924471], [0.3125, 0.6129470763927362, 0.6129470763927343], [0.34375, 0.5836671831893494, 0.5836671831893481], [0.375, 0.5557859623657171, 0.5557859623657162], [0.40625, 0.5292366006854561, 0.529236600685455], [0.4375, 0.5039554765163218, 0.5039554765163196], [0.46875, 0.47988200737034087, 0.479882007370339], [0.5, 0.456958504726815, 0.45695850472681343]]}, {"dt": 0.0009765625, "expected": 0.8193068909426716, "factor": 0.999610824672002, "full_grid_multiplier_interval": [0.9199955078125001, 0.9999951171875], "k": 1, "max_relative_field_error": 2.13636812890683e-14, "monotone": true, "n": 32, "no_guard": true, "observed": 0.8193068909426932, "passed": true, "quadrature": 3.4778592021440085e-17, "steps": 512, "trace": [[0.0, 1.0, 1.0], [0.03125, 0.987621220855643, 0.98762122085564], [0.0625, 0.9753956758843879, 0.9753956758843849], [0.09375, 0.9633214682342532, 0.9633214682342484], [0.125, 0.9513967245339623, 0.9513967245339561], [0.15625, 0.9396195946022903, 0.9396195946022827], [0.1875, 0.9279882511609971, 0.9279882511609879], [0.21875, 0.9165008895513159, 0.9165008895513053], [0.25, 0.9051557274539525, 0.9051557274539402], [0.28125, 0.893951004612549, 0.8939510046125354], [0.3125, 0.8828849825605728, 0.882884982560558], [0.34375, 0.8719559443515845, 0.8719559443515689], [0.375, 0.861162194292846, 0.8611621942928289], [0.40625, 0.8505020576822233, 0.8505020576822055], [0.4375, 0.8399738805483528, 0.8399738805483339], [0.46875, 0.8295760293940155, 0.829576029393995], [0.5, 0.8193068909426932, 0.8193068909426716]]}, {"dt": 0.0009765625, "expected": 0.45723054748674324, "factor": 0.9984727152713652, "full_grid_multiplier_interval": [0.9199955078125001, 0.9999951171875], "k": 2, "max_relative_field_error": 6.319407081106484e-15, "monotone": true, "n": 32, "no_guard": true, "observed": 0.4572305474867381, "passed": true, "quadrature": 2.6020852139652106e-16, "steps": 512, "trace": [[0.0, 1.0, 1.0], [0.03125, 0.952266381397501, 0.9522663813975017], [0.0625, 0.9068112611398904, 0.9068112611398922], [0.09375, 0.8635258782561889, 0.8635258782561902], [0.125, 0.8223066633301196, 0.8223066633301218], [0.15625, 0.7830549906884267, 0.7830549906884289], [0.1875, 0.7456769424181211, 0.7456769424181245], [0.21875, 0.710083083648056, 0.7100830836480607], [0.25, 0.6761882485571135, 0.6761882485571183], [0.28125, 0.6439113365969977, 0.6439113365970015], [0.3125, 0.6131751184420504, 0.6131751184420554], [0.34375, 0.5839060512017967, 0.5839060512018006], [0.375, 0.5560341024540375, 0.556034102454043], [0.40625, 0.5294925826775135, 0.5294925826775193], [0.4375, 0.504217985683133, 0.5042179856831388], [0.46875, 0.48014983666201394, 0.48014983666201994], [0.5, 0.4572305474867381, 0.45723054748674324]]}, {"dt": 0.001953125, "expected": 0.8188866334098354, "factor": 0.999219798166416, "full_grid_multiplier_interval": [0.359996484375, 0.999990234375], "k": 1, "max_relative_field_error": 8.287549495581296e-15, "monotone": true, "n": 64, "no_guard": true, "observed": 0.818886633409843, "passed": true, "quadrature": 1.171304233679537e-16, "steps": 256, "trace": [[0.0, 1.0, 1.0], [0.03125, 0.9875895511684342, 0.9875895511684327], [0.0625, 0.9753331215770691, 0.9753331215770663], [0.09375, 0.9632287997780026, 0.9632287997780014], [0.125, 0.951274698045266, 0.9512746980452644], [0.15625, 0.9394689520804143, 0.939468952080409], [0.1875, 0.9278097207217716, 0.9278097207217689], [0.21875, 0.9162951856573244, 0.9162951856573207], [0.25, 0.9049235511411133, 0.904923551141109], [0.28125, 0.8936930437131976, 0.8936930437131921], [0.3125, 0.8826019119230682, 0.8826019119230619], [0.34375, 0.8716484260565036, 0.8716484260564973], [0.375, 0.8608308778658125, 0.8608308778658069], [0.40625, 0.8501475803034273, 0.8501475803034201], [0.4375, 0.8395968672587915, 0.8395968672587838], [0.46875, 0.8291770932985297, 0.8291770932985244], [0.5, 0.818886633409843, 0.8188866334098354]]}, {"dt": 0.001953125, "expected": 0.45350579794090307, "factor": 0.9969159092625163, "full_grid_multiplier_interval": [0.359996484375, 0.999990234375], "k": 2, "max_relative_field_error": 4.443059883731605e-15, "monotone": true, "n": 64, "no_guard": true, "observed": 0.45350579794089785, "passed": true, "quadrature": 3.811551324569581e-17, "steps": 256, "trace": [[0.0, 1.0, 1.0], [0.03125, 0.9517796781024689, 0.9517796781024679], [0.0625, 0.9058845556488384, 0.9058845556488373], [0.09375, 0.8622025107734459, 0.8622025107734476], [0.125, 0.8206268281630907, 0.8206268281630915], [0.15625, 0.781055938351316, 0.7810559383513164], [0.1875, 0.7433931695840329, 0.7433931695840369], [0.21875, 0.7075465116502667, 0.7075465116502679], [0.25, 0.6734283911010122, 0.673428391101016], [0.28125, 0.6409554573071843, 0.640955457307188], [0.3125, 0.6100483788338489, 0.6100483788338553], [0.34375, 0.5806316496334156, 0.5806316496334193], [0.375, 0.5526334045841998, 0.5526334045842006], [0.40625, 0.5259852439238182, 0.5259852439238214], [0.4375, 0.5006220661484594, 0.5006220661484627], [0.46875, 0.47648190896977194, 0.47648190896977627], [0.5, 0.45350579794089785, 0.45350579794090307]]}, {"dt": 0.0009765625, "expected": 0.8189177719522445, "factor": 0.9996098972022419, "full_grid_multiplier_interval": [0.6799966796875, 0.9999951171875], "k": 1, "max_relative_field_error": 9.232640973122428e-15, "monotone": true, "n": 64, "no_guard": true, "observed": 0.8189177719522376, "passed": true, "quadrature": 6.397199886024537e-17, "steps": 512, "trace": [[0.0, 1.0, 1.0], [0.03125, 0.9875918982233942, 0.9875918982233959], [0.0625, 0.9753377574364874, 0.9753377574364904], [0.09375, 0.9632356672756542, 0.9632356672756537], [0.125, 0.9512837410812394, 0.9512837410812423], [0.15625, 0.9394801156034751, 0.9394801156034776], [0.1875, 0.927822950711972, 0.9278229507119738], [0.21875, 0.9163104291088658, 0.9163104291088706], [0.25, 0.9049407560455186, 0.9049407560455239], [0.28125, 0.8937121590427095, 0.8937121590427141], [0.3125, 0.8826228876143155, 0.8826228876143235], [0.34375, 0.8716712129944377, 0.8716712129944448], [0.375, 0.8608554278678671, 0.8608554278678738], [0.40625, 0.8501738461039408, 0.8501738461039472], [0.4375, 0.8396248024936727, 0.8396248024936825], [0.46875, 0.8292066524901714, 0.8292066524901798], [0.5, 0.8189177719522376, 0.8189177719522445]]}, {"dt": 0.0009765625, "expected": 0.45378105834171095, "factor": 0.9984579471255083, "full_grid_multiplier_interval": [0.6799966796875, 0.9999951171875], "k": 2, "max_relative_field_error": 1.812433243293523e-15, "monotone": true, "n": 64, "no_guard": true, "observed": 0.45378105834171, "passed": true, "quadrature": 2.731243718937595e-17, "steps": 512, "trace": [[0.0, 1.0, 1.0], [0.03125, 0.9518157736644326, 0.951815773664432], [0.0625, 0.9059532669964201, 0.9059532669964213], [0.09375, 0.862300609730017, 0.8623006097300184], [0.125, 0.8207513219814893, 0.8207513219814889], [0.15625, 0.7812040545179146, 0.7812040545179162], [0.1875, 0.7435623415407611, 0.7435623415407616], [0.21875, 0.7077343653813559, 0.7077343653813566], [0.25, 0.6736327325343607, 0.6736327325343617], [0.28125, 0.6411742604828787, 0.641174260482879], [0.3125, 0.6102797747952303, 0.6102797747952314], [0.34375, 0.5808739159984789, 0.5808739159984786], [0.375, 0.5528849557575793, 0.5528849557575801], [0.40625, 0.5262446219118265, 0.5262446219118264], [0.4375, 0.5008879319417491, 0.5008879319417516], [0.46875, 0.4767530344603147, 0.47675303446031564], [0.5, 0.45378105834171, 0.45378105834171095]]}]}
```

## Checkpoint 43 — preregistration: directional return from a boundary in the isolated native wave solver (2026-12-19)

**Question.** Does a matched absorbing strip suppress the boundary-generated backward component of one known wave packet relative to a hard-zero wall, at two resolutions? This is a linear boundary control, not a discovery of a Lineum mode. Native Core exact blob `bb877021810691223a0eb960a45493a2e351112a` with only its boundary block replaced in a scratch instance. A transverse-uniform sheet stays uniform; the experimental walls act along x only and y stays periodic. Neither a full two-dimensional cavity nor absorption for coupled/nonlinear states is claimed.

**Freeze.** Unit periodic carrier, n=32 or 64, DT=1/64 model time units, horizon 3, D=.01 with n² scaling and ISOTROPIC symbol; no drift or reaction, noise, filtering, mu, or active field coupling. Initial sheet uses modes +1 through +9, Gaussian weights about +5 with spread two and spatial center .47; mean energy .05². The same initial state is used for three boundary modes: free periodic, hard-zero only, and identical hard zeros plus a 20 per-time absorption strip as in checkpoint 35. Fixed x wall at 0 and 31/32, width 6/32. The wall-only implementation is a numerical comparator, not an asserted perfect lossless mirror. The independent left-going input with reversed spatial mode sign is a detector control, not one more solver trajectory.

**Readout and no-go.** Project onto backward modes −9 through −1 and count energy inside x=.3125… .6875 relative to initial whole-domain energy. This avoids counting wrapped forward energy as a return. Record the maximum of this local index during a fixed late window 1.5…3, and guard against incoming tails or geometry contamination with a fixed early window 0… .375, free and mirrored-input controls, and no transverse variation or guards. Do not equate this local band-limited peak to the total reflected energy or identify a unique bounce at one wall. At each n: the free index stays under 1e-12, injected backward control exceeds .8, hard-wall and absorption early index each below .005, hard-wall late index above .02, absorber late index less than half of hard wall. Ratio difference across resolutions ≤ .20. Any failed gate remains recorded; no post-hoc window selection or threshold changes. Two fresh, byte-identical JSON receipts, all checks required. No coupled measurements yet.

**Runtime.** Python 3.12.16 / NumPy 2.3.5 / torch 2.9.1+cpu, deterministic single thread; exact harness SHA-256 `103608f26b4b7d8c977620c019fdb5c53df281930273a6371b4470faf0c7beca` including final newline. Its only argument is the stock math file. Source file and syntax checked before registration, no model execution. Retain all six trace series and plot the actual return index separately for coarse and fine at matching scales.
```python
import hashlib, json, os, sys, types
from pathlib import Path
import numpy as np
import torch

os.environ["LINEUM_DEVICE"]="torch-cpu"
torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
assert sys.version.split()[0]=="3.12.16" and np.__version__=="2.3.5" and torch.__version__=="2.9.1+cpu"
data=Path(sys.argv[1]).read_bytes()
blob=hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
assert blob=="bb877021810691223a0eb960a45493a2e351112a"
src=data.decode()
key="        # --- HARD PADDING WALL & PML Absorbing Boundary"
stop="        amp_post = torch.abs(psi)"
start=src.index(key); end=src.index(stop,start)
assert src.count(key)==1 and "pml_depth = 6" in src[start:end]
replacement="""        if wall_mode != "free":
            ix = torch.arange(size, device=device)
            wall = 31 * size // 32
            width = 6 * size // 32
            d = torch.minimum(ix, wall-ix)
            if wall_mode == "sponge":
                psi = psi * torch.exp(-20.0 * (d < width).to(phi.dtype)[None, :] * cfg.dt)
            psi[:, d <= 0] = 0.0

"""
m=types.ModuleType("lineum_echo_wall_core")
sys.modules[m.__name__]=m
exec(compile(src[:start]+replacement+src[end:],m.__name__,"exec"),m.__dict__)
assert m.ExecutionPolicy.uses_pytorch() and str(m.ExecutionPolicy.get_device())=="cpu"
DT=1/64
D=.01
T=3
def packet(n,sign):
    x=np.arange(n)/n
    k=np.arange(1,10)
    amps=np.exp(-.5*((k-5)/2.)**2)
    a=np.sum(amps[:,None]*np.exp(2j*np.pi*sign*k[:,None]*(x[None,:]-.47)),axis=0)
    a*=.05/np.sqrt(np.mean(np.abs(a)**2))
    return np.broadcast_to(a[None,:],(n,n)).copy()
def energy(psi):
    return float(np.mean(np.abs(psi)**2))
def probes(psi,slab,mask,e):
    f=np.fft.fft(psi,axis=1)
    backward=np.fft.ifft(f*mask[None,:],axis=1)
    return float(np.sum(np.abs(backward[:,slab])**2)/(psi.size*e)), energy(backward)/e
def geometry(n):
    x=np.arange(n)/n
    slab=(x>=.3125)&(x<=.6875)
    freq=np.rint(n*np.fft.fftfreq(n)).astype(int)
    return slab,(freq>=-9)&(freq<=-1)
def run(n,mode):
    m.wall_mode=mode
    a=packet(n,1)
    z=np.zeros((n,n))
    cfg=m.CoreConfig(dt=DT,psi_diffusion=D*n*n,drift_strength=0.,reaction_strength=0.,
        use_mode_coupling=False,use_mu=False,disable_quantum_noise=True,
        disable_pml=True,wave_lpf_enabled=False,physics_mode_psi="wave_baseline",stencil_type="ISOTROPIC")
    s=dict(psi=a.copy(),phi=z.copy(),kappa=np.ones((n,n)),mu=z.copy())
    norm=energy(a)
    slab,mask=geometry(n)
    trace=[]
    guard=False
    trans_error=0.
    for j in range(int(T/DT)+1):
        if j:
            s=m.step_core(s,cfg)
            q=s["telemetry"]
            guard=bool(guard or q["cap_triggers"] or q["fold_triggers"] or q["is_nan"] or not np.isfinite(s["psi"]).all() or np.any(s["phi"]!=0))
        psi=s["psi"]
        trans_error=max(trans_error,float(np.max(np.abs(psi-psi[:1,:]))))
        if j%4==0:
            ret,back=probes(psi,slab,mask,norm)
            trace.append([j*DT,ret,back,energy(psi)/norm])
    early=max(q[1] for q in trace if q[0]<=.375)
    late=max(q[1] for q in trace if 1.5<=q[0]<=3.0)
    return dict(n=n,mode=mode,early=early,late=late,phase_detector_mirror=probes(packet(n,-1),slab,mask,norm)[0],transverse_max_error=trans_error,no_guard=not guard,trace=trace)
rows=[run(n,mode) for n in (32,64) for mode in ("free","wall","sponge")]
def row(n,mode):
    return next(r for r in rows if r["n"]==n and r["mode"]==mode)
checks={}
for n in (32,64):
    free,wall,sponge=(row(n,x) for x in ("free","wall","sponge"))
    checks[str(n)]=dict(
        expected_no_return_free=max(v[1] for v in free["trace"]) < 1e-12,
        analytic_mirror_is_detected=free["phase_detector_mirror"] > .8,
        no_large_early_signal=max(wall["early"],sponge["early"]) < .005,
        reflecting_control_has_measurable_return=wall["late"] > .02,
        absorption_cuts_return_by_half=sponge["late"] < .5*wall["late"],
        no_guards_or_transverse_structure=all(q["no_guard"] and q["transverse_max_error"]<1e-10 for q in (free,wall,sponge))
    )
reflection=[row(n,"sponge")["late"] / row(n,"wall")["late"] if row(n,"wall")["late"]>0 else None for n in (32,64)]
across=bool(None not in reflection and abs(reflection[0]-reflection[1])<=.20)
ok=across and all(all(x.values()) for x in checks.values())
print(json.dumps(dict(pass_all=ok,checks=checks,across=across,ratios=reflection,rows=rows,blob=blob,env=dict(python=sys.version.split()[0],numpy=np.__version__,torch=torch.__version__)),sort_keys=True,allow_nan=False))
raise SystemExit(0 if ok else 1)
```

## Checkpoint 44 — directional packet return calibration: PASS within the declared scope (2026-12-19)

The exact checkpoint 43 harness at `cca648a73ebe6a5c803134795d4f8605b6cd8b22` ran in two fresh CPU PyTorch processes with the declared runtime, both exit 0. Byte-identical stdout SHA-256 `f2f2de443cc15b4d8b8b5e1c24b485154055cc783abe291453760dde1a0238ce`. All preregistered checks passed. The pinned dependency installation initially had a transient network timeout and succeeded once retried with the previously verified dependency versions; the scientific harness and environment checks were unchanged.

| Mesh | Peak local backward index, bare wall (% of input energy) | Same wall + absorbing strip (%) | Fraction of bare-wall index remaining |
| --- | ---: | ---: | ---: |
| 32 × 32 | 36.41 | 9.22 | 0.2534 |
| 64 × 64 | 23.34 | 7.13 | 0.3056 |

The free periodic comparator had no detected return over the defined floor. The independent left-going input was detected, and early signals stayed below the predeclared cutoff. Thus, for this direction, input, and measurement window, the absorber reduced the peak backward signal by about 75% and 69% on the coarse and fine meshes, respectively. It did **not** abolish the echo. The fractions satisfy the predeclared coarse/fine agreement criterion (difference 0.0523), but the absolute peaks vary materially; do not claim a converged reflection coefficient, total reflected energy, or absence of boundary interference. The index is measured at an interior spatial probe with a restricted set of modes.

**Next gate.** There is now a repeatable reference shape and magnitude for an edge-only signal, with a nonzero residual. Before claiming a distinct coupled rhythm, freeze a minimal comparison of two spatial excitations under the same geometry, including a same-excitation control without coupling and a way to reject or classify signals compatible with the boundary. Do not treat linear wave behavior, a peak near the known echo, or a coarse/fine boundary-only amplitude difference as evidence of a universal mode. No source changes, deployment, prime/zero comparator, or physical-law claim.

**Exact JSON receipt:**
```json
{"across": true, "blob": "bb877021810691223a0eb960a45493a2e351112a", "checks": {"32": {"absorption_cuts_return_by_half": true, "analytic_mirror_is_detected": true, "expected_no_return_free": true, "no_guards_or_transverse_structure": true, "no_large_early_signal": true, "reflecting_control_has_measurable_return": true}, "64": {"absorption_cuts_return_by_half": true, "analytic_mirror_is_detected": true, "expected_no_return_free": true, "no_guards_or_transverse_structure": true, "no_large_early_signal": true, "reflecting_control_has_measurable_return": true}}, "env": {"numpy": "2.3.5", "python": "3.12.16", "torch": "2.9.1+cpu"}, "pass_all": true, "ratios": [0.2533690385884739, 0.30558389088318144], "rows": [{"early": 1.443726291525553e-31, "late": 1.8285300554266033e-30, "mode": "free", "n": 32, "no_guard": true, "phase_detector_mirror": 0.9991051855107376, "trace": [[0.0, 1.0837637010035947e-32, 4.482894643654645e-32, 1.0], [0.0625, 3.860795193147644e-32, 8.061305159069082e-32, 1.0000000110680587], [0.125, 5.193696330782802e-32, 1.077751995551414e-31, 1.0000000221361325], [0.1875, 9.454867187517846e-32, 2.161075834325726e-31, 1.0000000332042214], [0.25, 9.37741891431872e-32, 3.3709482521217804e-31, 1.0000000442723243], [0.3125, 1.0177066580209764e-31, 3.3520867105788675e-31, 1.000000055340442], [0.375, 1.443726291525553e-31, 5.135922897838705e-31, 1.0000000664085744], [0.4375, 2.2482218578275335e-31, 6.063399695580998e-31, 1.000000077476722], [0.5, 2.3496469677112734e-31, 5.599032407232161e-31, 1.0000000885448836], [0.5625, 2.0933476917844264e-31, 5.225495567371364e-31, 1.0000000996130605], [0.625, 2.751650100001801e-31, 6.6997653173421514e-31, 1.000000110681252], [0.6875, 3.0806569191666434e-31, 6.669014385124641e-31, 1.0000001217494585], [0.75, 3.866052346455264e-31, 8.97663910016738e-31, 1.0000001328176795], [0.8125, 4.409578327184529e-31, 1.0858182377867567e-30, 1.000000143885915], [0.875, 4.413749390808774e-31, 1.3512883554934096e-30, 1.000000154954165], [0.9375, 4.41139896952216e-31, 1.4409821009442024e-30, 1.0000001660224298], [1.0, 6.474543238703469e-31, 1.8506889019798025e-30, 1.0000001770907094], [1.0625, 6.443037829112795e-31, 1.8128238779511153e-30, 1.0000001881590042], [1.125, 5.750808847161991e-31, 1.6402483768125445e-30, 1.000000199227313], [1.1875, 4.911258323699824e-31, 1.7069729626482697e-30, 1.0000002102956371], [1.25, 3.9225785952396346e-31, 1.6621113962434882e-30, 1.000000221363976], [1.3125, 3.1815991853316498e-31, 1.7107157366612878e-30, 1.0000002324323294], [1.375, 3.115995855994512e-31, 1.9006109715648743e-30, 1.0000002435006972], [1.4375, 3.3453028981491723e-31, 1.9714968074025107e-30, 1.00000025456908], [1.5, 4.672653844731087e-31, 2.058892461397446e-30, 1.0000002656374773], [1.5625, 3.404643488542266e-31, 1.850190492375054e-30, 1.0000002767058895], [1.625, 3.2189265154243394e-31, 1.8075811731464476e-30, 1.0000002877743162], [1.6875, 2.8995050932696333e-31, 1.5322709922290613e-30, 1.000000298842758], [1.75, 3.4009891362021375e-31, 1.4676376108434486e-30, 1.0000003099112147], [1.8125, 3.5175708029545673e-31, 1.4904516052042076e-30, 1.0000003209796855], [1.875, 3.394252167528533e-31, 1.6154536744706496e-30, 1.0000003320481714], [1.9375, 4.156547279618057e-31, 1.556547301562243e-30, 1.000000343116672], [2.0, 6.432458923627162e-31, 1.8298403341736184e-30, 1.0000003541851874], [2.0625, 8.979901898459831e-31, 1.96877906446341e-30, 1.0000003652537175], [2.125, 1.1137995794506558e-30, 2.087340600181696e-30, 1.0000003763222622], [2.1875, 1.256007862729192e-30, 2.290173325910433e-30, 1.0000003873908219], [2.25, 1.4279100171419558e-30, 2.8886739236428985e-30, 1.0000003984593964], [2.3125, 1.4852173065843027e-30, 2.9839971115397794e-30, 1.0000004095279853], [2.375, 1.5884762205351295e-30, 3.131827281099191e-30, 1.0000004205965891], [2.4375, 1.5937824877398656e-30, 3.226887158261487e-30, 1.0000004316652078], [2.5, 1.5253040680718941e-30, 3.0034785794159572e-30, 1.000000442733841], [2.5625, 1.5237043569436074e-30, 3.1021201878652095e-30, 1.0000004538024887], [2.625, 1.4665195655088854e-30, 3.165808471792761e-30, 1.0000004648711511], [2.6875, 1.4087083729026993e-30, 3.2316126455517926e-30, 1.0000004759398284], [2.75, 1.4398337840217729e-30, 3.2664260862457455e-30, 1.0000004870085208], [2.8125, 1.8285300554266033e-30, 3.625210472003724e-30, 1.0000004980772275], [2.875, 1.7904799413796898e-30, 3.582855059554897e-30, 1.000000509145949], [2.9375, 1.5847418039555466e-30, 3.56647807225924e-30, 1.000000520214685], [3.0, 1.4628779445799847e-30, 3.449666847629327e-30, 1.0000005312834355]], "transverse_max_error": 0.0}, {"early": 5.419775340313252e-05, "late": 0.36407098559199497, "mode": "wall", "n": 32, "no_guard": true, "phase_detector_mirror": 0.9991051855107376, "trace": [[0.0, 1.0837637010035947e-32, 4.482894643654645e-32, 1.0], [0.0625, 3.9457804637476405e-07, 8.434338176076891e-06, 0.9999285625658606], [0.125, 7.958122690502437e-07, 1.3840106592090348e-05, 0.9999146827859582], [0.1875, 2.6237379675593536e-06, 4.0521459106858474e-05, 0.9998957222847333], [0.25, 3.338050757319438e-06, 2.97289962716741e-05, 0.9998718606573266], [0.3125, 1.1716310838357237e-05, 0.0001379468410285884, 0.9997150617652452], [0.375, 5.419775340313252e-05, 0.0010075224634793995, 0.99868616516747], [0.4375, 0.00023829383494321563, 0.005538738349536649, 0.9941865975487784], [0.5, 0.0007650349367939646, 0.021964985566782374, 0.9811291892617131], [0.5625, 0.0015687158133406629, 0.06091298694213182, 0.9549792837813321], [0.625, 0.00233173933935316, 0.12485252406132735, 0.9167786886853231], [0.6875, 0.004239667233191322, 0.2005821450337906, 0.875403868103501], [0.75, 0.011822531142787359, 0.274739917714371, 0.8373940835393423], [0.8125, 0.031050765576506677, 0.34308935180775646, 0.8042176001817506], [0.875, 0.06395241632351695, 0.40403879363606854, 0.7769286363281036], [0.9375, 0.10646071081248407, 0.45538085774521386, 0.7553367995845248], [1.0, 0.15263727133629792, 0.4963771708656077, 0.7386302030273544], [1.0625, 0.19937466576293808, 0.5294322031184171, 0.7262509946395561], [1.125, 0.24549447864880358, 0.5569412625024888, 0.7171167305165121], [1.1875, 0.28795879377617206, 0.5783245851846848, 0.7097496877949673], [1.25, 0.32181013706239797, 0.5931941010336919, 0.7037729183617359], [1.3125, 0.3440912532631193, 0.6050793661920157, 0.6996006319305395], [1.375, 0.35668667725273895, 0.6166616895460407, 0.6960859740599398], [1.4375, 0.363182599171484, 0.6235756216639903, 0.6914025552773986], [1.5, 0.36407098559199497, 0.6203368806589887, 0.6854046975523137], [1.5625, 0.35639603704550704, 0.6105202702509082, 0.6794864973950543], [1.625, 0.3392365909558858, 0.6020775623193634, 0.6736546163765299], [1.6875, 0.3186069926569482, 0.5956001453465429, 0.667028443602011], [1.75, 0.30209215879959017, 0.5850844638182047, 0.6590712061576415], [1.8125, 0.28956039710693204, 0.5670041906062443, 0.6496889149340374], [1.875, 0.2747451573928749, 0.5416517608135941, 0.6395752839794829], [1.9375, 0.2543590362669815, 0.5115678668041247, 0.6295154675841296], [2.0, 0.23094278609881386, 0.4818257685622663, 0.6193443300678965], [2.0625, 0.21047723593833093, 0.4557714652939869, 0.609344859135953], [2.125, 0.19797801343362037, 0.43326884663521464, 0.6003010030954208], [2.1875, 0.19069661278108965, 0.41412271360297676, 0.5919101533720182], [2.25, 0.1786604226452216, 0.39634318332407914, 0.5832489162099511], [2.3125, 0.15904675080270186, 0.37295275694783625, 0.5742913040480612], [2.375, 0.13980944665361478, 0.3433556910754355, 0.5651257506243529], [2.4375, 0.12444490458751974, 0.31771804112262214, 0.5559097210298785], [2.5, 0.11061704195873201, 0.3010867252569797, 0.5472469670223812], [2.5625, 0.10189968194651114, 0.28657473582890236, 0.539792077053781], [2.625, 0.10104458562881956, 0.2677230120028298, 0.5333555952656721], [2.6875, 0.09963026917486721, 0.24726900448941314, 0.5272468128025493], [2.75, 0.09136583719375306, 0.22901182605363055, 0.5202746246795242], [2.8125, 0.08275469447779536, 0.21372883958343486, 0.5121382332085727], [2.875, 0.07923126208514043, 0.20226010831205024, 0.5038525231938038], [2.9375, 0.07641592496108092, 0.19619317032706016, 0.49700958594211103], [3.0, 0.07160284239769198, 0.19327796296456326, 0.4914099304241824]], "transverse_max_error": 0.0}, {"early": 0.001259580497578734, "late": 0.09224431559740191, "mode": "sponge", "n": 32, "no_guard": true, "phase_detector_mirror": 0.9991051855107376, "trace": [[0.0, 1.0837637010035947e-32, 4.482894643654645e-32, 1.0], [0.0625, 3.698951716085307e-06, 2.5299630307661343e-05, 0.9997417590288323], [0.125, 5.865828644256497e-06, 3.426241261438984e-05, 0.9996919037206398], [0.1875, 1.4047510882375525e-05, 8.547193780000346e-05, 0.9992265031496772], [0.25, 5.5662317506559696e-05, 0.0007291652391174085, 0.9940026941697137], [0.3125, 0.0002672768105456044, 0.003766165083809482, 0.9703537845928781], [0.375, 0.001259580497578734, 0.012415418228444166, 0.9081223598200997], [0.4375, 0.004532184843431818, 0.028940218145841093, 0.800311840261323], [0.5, 0.012156725258860034, 0.05130528638426922, 0.6691941471466966], [0.5625, 0.025200915382830695, 0.0748672133556162, 0.5487239579562821], [0.625, 0.04244223310597522, 0.09678513134900545, 0.4519948401734884], [0.6875, 0.06145788386372217, 0.1158995418196399, 0.3788070122834406], [0.75, 0.08035419257541897, 0.1316649673532914, 0.32570955899022264], [0.8125, 0.09764601769490115, 0.14403789145284643, 0.28822643700047285], [0.875, 0.11169182958249539, 0.15346208577600712, 0.262013812721298], [0.9375, 0.12165867051090065, 0.1604471577132252, 0.2434398646792092], [1.0, 0.12799265713353453, 0.1652965833123748, 0.2297804492496881], [1.0625, 0.13111139680522815, 0.16806606323616008, 0.21895385148881785], [1.125, 0.13095872531975322, 0.16851121326903956, 0.20953035939320447], [1.1875, 0.12778113474643163, 0.16654286660164688, 0.20072612439799026], [1.25, 0.12229516552953727, 0.16254302955898026, 0.19201207297003162], [1.3125, 0.11536834578496208, 0.15704896077933836, 0.1832478583653802], [1.375, 0.10777139885263073, 0.15054776190738817, 0.1745607863488977], [1.4375, 0.09998677724172282, 0.14347100288233752, 0.16578342571014526], [1.5, 0.09224431559740191, 0.13601183819426935, 0.1568026985736655], [1.5625, 0.08477628473862116, 0.12810426172544379, 0.14809550846574834], [1.625, 0.07777729105843405, 0.11989240290309769, 0.13997942541481329], [1.6875, 0.07118858991200988, 0.11179349086250347, 0.13209074577886112], [1.75, 0.06496570080632755, 0.10397566577387703, 0.12424034628229783], [1.8125, 0.05931653364684797, 0.09624017575548342, 0.11685324201932787], [1.875, 0.05436230221781003, 0.088523488444055, 0.11039078147136042], [1.9375, 0.04994861715920665, 0.0811676447403133, 0.10480687802072641], [2.0, 0.04595050334890631, 0.07457778368385046, 0.09964816763364966], [2.0625, 0.042367426616349756, 0.06878902668822266, 0.09445808444854223], [2.125, 0.03909226269877188, 0.0635800118941967, 0.08917630103714519], [2.1875, 0.03597123388666726, 0.05882786025259774, 0.0842128636754554], [2.25, 0.03309180289384034, 0.05448272658640552, 0.08000305036111868], [2.3125, 0.030741753278165623, 0.0503814621519268, 0.07654868258919964], [2.375, 0.02903495659515253, 0.04636802004608172, 0.07347918449313845], [2.4375, 0.027691169666203552, 0.042541261395498166, 0.07045859423865937], [2.5, 0.026234655414981073, 0.039227650997515566, 0.06742719168495631], [2.5625, 0.024389316548645686, 0.0366868218344278, 0.06449538814744975], [2.625, 0.022283680798303354, 0.03486208203248784, 0.061725631526440825], [2.6875, 0.020322932066156395, 0.03339305105557876, 0.05906070575180119], [2.75, 0.01888817249319653, 0.03185942990390114, 0.056401862721952946], [2.8125, 0.01809477085614845, 0.030039728492029773, 0.053717841510147926], [2.875, 0.017742836003192836, 0.027992385495956205, 0.051101928316646006], [2.9375, 0.017462407094162937, 0.02595988088333415, 0.04874001009840677], [3.0, 0.016929080300926113, 0.024206152715435893, 0.04680310827807585]], "transverse_max_error": 0.0}, {"early": 1.0595134030463051e-31, "late": 9.81067468384319e-31, "mode": "free", "n": 64, "no_guard": true, "phase_detector_mirror": 0.9985824922608059, "trace": [[0.0, 2.294703824485816e-33, 1.539490131470022e-32, 1.0], [0.0625, 1.6277287239327003e-32, 4.3978439018354615e-32, 1.0000000110680576], [0.125, 3.246777345241738e-32, 9.764760886254243e-32, 1.0000000221361303], [0.1875, 6.463947881015682e-32, 2.576353598214769e-31, 1.0000000332042176], [0.25, 8.260395655983547e-32, 3.6852964015444677e-31, 1.0000000442723196], [0.3125, 8.648899131757745e-32, 4.381601089069821e-31, 1.0000000553404362], [0.375, 1.0595134030463051e-31, 4.45883328802386e-31, 1.0000000664085675], [0.4375, 1.8441679226000363e-31, 6.2685769768311245e-31, 1.0000000774767135], [0.5, 2.768000541697468e-31, 8.25806692086539e-31, 1.000000088544874], [0.5625, 4.361595359536974e-31, 1.0191725882167526e-30, 1.0000000996130498], [0.625, 6.4974792326939074e-31, 1.1806030653462278e-30, 1.0000001106812402], [0.6875, 7.397503809026162e-31, 1.2856399308005523e-30, 1.000000121749445], [0.75, 6.404767157352332e-31, 1.2402805579349679e-30, 1.0000001328176644], [0.8125, 5.760623031235955e-31, 1.2094340443117382e-30, 1.0000001438858992], [0.875, 5.05648839575435e-31, 1.0180897316117844e-30, 1.0000001549541484], [0.9375, 4.631086890738718e-31, 9.40516874306951e-31, 1.0000001660224123], [1.0, 4.2528283233683765e-31, 9.040309710082067e-31, 1.0000001770906912], [1.0625, 4.356326425883205e-31, 1.0524269161658713e-30, 1.0000001881589848], [1.125, 4.37629014516234e-31, 1.244073454009807e-30, 1.0000001992272924], [1.1875, 4.660197293682664e-31, 1.2915124931982735e-30, 1.0000002102956154], [1.25, 6.012866647688414e-31, 1.4567287571498605e-30, 1.000000221363953], [1.3125, 7.699247130020259e-31, 1.70478613338764e-30, 1.000000232432305], [1.375, 7.701309013120024e-31, 1.6704963709230462e-30, 1.000000243500672], [1.4375, 8.96695420462347e-31, 1.8403836953374397e-30, 1.0000002545690536], [1.5, 9.81067468384319e-31, 1.827568590692985e-30, 1.0000002656374498], [1.5625, 8.783141493489539e-31, 1.6115321360609406e-30, 1.000000276705861], [1.625, 7.761310791672154e-31, 1.4478888801705512e-30, 1.0000002877742866], [1.6875, 6.5926930420434904e-31, 1.238394743664718e-30, 1.0000002988427272], [1.75, 6.90713278371207e-31, 1.1595706291365468e-30, 1.0000003099111827], [1.8125, 5.530137713799552e-31, 9.197430658438283e-31, 1.0000003209796529], [1.875, 5.105995197968592e-31, 8.035976439261356e-31, 1.0000003320481372], [1.9375, 4.125950038428253e-31, 7.328979555490784e-31, 1.0000003431166364], [2.0, 2.9953794990279977e-31, 7.956329390299911e-31, 1.000000354185151], [2.0625, 2.7227971481246014e-31, 9.168623020446033e-31, 1.0000003652536802], [2.125, 2.6758410529828627e-31, 1.0407482752146943e-30, 1.000000376322224], [2.1875, 2.607744865394487e-31, 1.2600483263593522e-30, 1.0000003873907828], [2.25, 3.087657468105999e-31, 1.30914899595317e-30, 1.000000398459356], [2.3125, 3.9316418231320416e-31, 1.3479840580669465e-30, 1.0000004095279436], [2.375, 4.4869094287449175e-31, 1.4631753378771335e-30, 1.0000004205965465], [2.4375, 4.385141895255484e-31, 1.6394293718000405e-30, 1.0000004316651636], [2.5, 5.512805529787418e-31, 1.7846781655374128e-30, 1.000000442733796], [2.5625, 6.419272403002369e-31, 1.7779846423916888e-30, 1.0000004538024427], [2.625, 6.133562870281088e-31, 1.776439651219137e-30, 1.0000004648711045], [2.6875, 5.30711895058124e-31, 1.6361394450018198e-30, 1.0000004759397807], [2.75, 3.8007276359271654e-31, 1.4068236416314306e-30, 1.0000004870084718], [2.8125, 3.3757107243809244e-31, 1.2033513238458148e-30, 1.000000498077177], [2.875, 4.039991389032247e-31, 1.2958641481078502e-30, 1.0000005091458977], [2.9375, 4.456019747192794e-31, 1.2878009904142164e-30, 1.0000005202146331], [3.0, 4.201302339816369e-31, 1.4756673396220292e-30, 1.0000005312833828]], "transverse_max_error": 0.0}, {"early": 2.1251117580512513e-05, "late": 0.23343086669593444, "mode": "wall", "n": 64, "no_guard": true, "phase_detector_mirror": 0.9985824922608059, "trace": [[0.0, 2.294703824485816e-33, 1.539490131470022e-32, 1.0], [0.0625, 3.243528240590739e-07, 9.155051874471232e-06, 0.999931763412183], [0.125, 3.789315673553685e-07, 8.384921076539423e-06, 0.9999103460196558], [0.1875, 1.3684702976139602e-06, 2.7710278791559873e-05, 0.9998755180140638], [0.25, 1.3639955855882074e-06, 1.8214267218826912e-05, 0.9998350224701019], [0.3125, 4.419770615193198e-06, 7.434742841634543e-05, 0.9996103254411032], [0.375, 2.1251117580512513e-05, 0.0005223163847526644, 0.9981387390336559], [0.4375, 9.307253809611036e-05, 0.002723290949931318, 0.9915321726052791], [0.5, 0.0003246674984747448, 0.011069363436169053, 0.9718791644679715], [0.5625, 0.0007160785639578994, 0.032102423219888605, 0.9312089678414721], [0.625, 0.0010359812791843135, 0.06856828554452167, 0.870087745033591], [0.6875, 0.0016007110405725294, 0.11419139251148344, 0.8018829747421056], [0.75, 0.004427169930446482, 0.1614525425013526, 0.738589107446416], [0.8125, 0.012730045906974954, 0.2070763062598163, 0.6828498518103807], [0.875, 0.02839858506658083, 0.2489502381287466, 0.6365075346530752], [0.9375, 0.05046467790038755, 0.28537425228753, 0.5996928382398441], [1.0, 0.07644569672675935, 0.3158893309491472, 0.5710577664855814], [1.0625, 0.10443547255076194, 0.34119548121050286, 0.5496798846335536], [1.125, 0.13327866449347578, 0.36221513339909683, 0.5340060132422465], [1.1875, 0.16135658312256648, 0.3794514603987981, 0.5215405384625752], [1.25, 0.18627456992219313, 0.39295344697097945, 0.5114198387937794], [1.3125, 0.2059397034075558, 0.4033468358157337, 0.5045962748132231], [1.375, 0.21971264994513043, 0.4122627186206102, 0.4998140283264062], [1.4375, 0.22828320544856506, 0.41983760702615963, 0.49380013026995356], [1.5, 0.23272998251401578, 0.42306823386024067, 0.48601589483556795], [1.5625, 0.23343086669593444, 0.42072758519283987, 0.47922850019793917], [1.625, 0.22923988263839806, 0.41635818719575146, 0.4742800623918794], [1.6875, 0.219849880775386, 0.4131958375308889, 0.46895562392721873], [1.75, 0.20867888650100017, 0.41005660436403707, 0.4612238439680024], [1.8125, 0.20012901339338807, 0.4037565188429934, 0.4508831321537861], [1.875, 0.19418874336438105, 0.3925118573104858, 0.4391988069155773], [1.9375, 0.18669452805625977, 0.3766590243830795, 0.42780214948304446], [2.0, 0.1746326598090981, 0.3584479065169954, 0.41724398646154703], [2.0625, 0.15948977007592066, 0.3407178853850701, 0.40723618654219723], [2.125, 0.14592593526465455, 0.3251494830172989, 0.3977376835548943], [2.1875, 0.13739620379854134, 0.31226325650237324, 0.3887704970707978], [2.25, 0.13234086341223542, 0.30153809368799983, 0.3797449641710202], [2.3125, 0.1260351759081534, 0.28992405411399963, 0.3700230603528355], [2.375, 0.11637752397079414, 0.2743018353939075, 0.359562349154986], [2.4375, 0.10492822337716697, 0.2562300263704816, 0.34874693002883245], [2.5, 0.0935687435092781, 0.24015783720381878, 0.33849401780131105], [2.5625, 0.08393095972288407, 0.2275378960138573, 0.32981954809359293], [2.625, 0.077808618391001, 0.21591553122437254, 0.3228777954627266], [2.6875, 0.07483580204018409, 0.20303187492293429, 0.3168011471609624], [2.75, 0.07226803826069296, 0.18883039002343863, 0.31030429372708823], [2.8125, 0.0684922087510837, 0.17420804730563152, 0.3026236050691353], [2.875, 0.06412047181870874, 0.16029078724455925, 0.2941824288989758], [2.9375, 0.059793854547564196, 0.14858924443656582, 0.2862941024410662], [3.0, 0.05566127501208153, 0.14002901636317258, 0.28003090299655403]], "transverse_max_error": 0.0}, {"early": 0.001035415388145499, "late": 0.0713327124971769, "mode": "sponge", "n": 64, "no_guard": true, "phase_detector_mirror": 0.9985824922608059, "trace": [[0.0, 2.294703824485816e-33, 1.539490131470022e-32, 1.0], [0.0625, 3.999245469465941e-06, 2.562094827551589e-05, 0.9997130259964447], [0.125, 6.4892264449869495e-06, 3.4035529884197916e-05, 0.9996631405673658], [0.1875, 1.570975597970249e-05, 0.00010600889680952953, 0.9988263340955974], [0.25, 5.632607708629349e-05, 0.0006965491008457314, 0.9911416102484206], [0.3125, 0.00024098473767358134, 0.003207708504644157, 0.9598119982284085], [0.375, 0.001035415388145499, 0.01006070053845849, 0.8837404845707947], [0.4375, 0.0035449028706750593, 0.022759682250786853, 0.760653185647997], [0.5, 0.009254009062115787, 0.0396042851560284, 0.6204466929032375], [0.5625, 0.018929249641672176, 0.05740021579374272, 0.49680889979694015], [0.625, 0.031776933435380954, 0.07407544707145737, 0.39958528652099795], [0.6875, 0.046085938435896937, 0.08861426044564318, 0.3272980548743773], [0.75, 0.06030773827973111, 0.10057593205172008, 0.27566449508789065], [0.8125, 0.07323115704538931, 0.1099682165197074, 0.23961840424826797], [0.875, 0.0838986417967656, 0.11719956151333562, 0.21458502310989874], [0.9375, 0.09186930676865633, 0.12269964221202546, 0.19699279149620474], [1.0, 0.09712197605690263, 0.12656632863338554, 0.18412321017332958], [1.0625, 0.09964065353322135, 0.12862611844114852, 0.17405255711463918], [1.125, 0.099515064877653, 0.12880458842522213, 0.16554371846751678], [1.1875, 0.0971618816380826, 0.12731216687890415, 0.1578330597524692], [1.25, 0.09320744074596898, 0.12451819462114416, 0.15053724352949258], [1.3125, 0.08825669260013108, 0.12077931094820182, 0.14340759320096225], [1.375, 0.08276188448037058, 0.11633357267592546, 0.1361974069046589], [1.4375, 0.07703874618217846, 0.11126729694532975, 0.12891657419948765], [1.5, 0.0713327124971769, 0.10564834007005307, 0.12180710867591424], [1.5625, 0.06580509793733781, 0.09967428364948235, 0.11488916756505026], [1.625, 0.06052624565321837, 0.0935508259704898, 0.10802446997276688], [1.6875, 0.055568003619472485, 0.08733706694683308, 0.10138715070342993], [1.75, 0.05102536519399876, 0.08106656082023096, 0.0953557247058532], [1.8125, 0.046927537601399665, 0.07492056824373411, 0.09002673900522737], [1.875, 0.04322552232009193, 0.0691547862056294, 0.08511915391032686], [1.9375, 0.03985699445551464, 0.0638982192365417, 0.08031388747938054], [2.0, 0.03676447576708794, 0.05910470751603213, 0.07556993199168342], [2.0625, 0.03391408240465349, 0.05467087076412713, 0.07112977983832869], [2.125, 0.031348623870292455, 0.05051776681642461, 0.0672545677619772], [2.1875, 0.029151879172100666, 0.04659259366769276, 0.06397133945890866], [2.25, 0.027310983553804246, 0.04289787671244205, 0.06107724419287298], [2.3125, 0.02565553261629575, 0.03953284051937378, 0.05834023785321096], [2.375, 0.023974988502568868, 0.0366401754630478, 0.05565017465097228], [2.4375, 0.0221949548249346, 0.03427288683254916, 0.05300465294666091], [2.5, 0.020433624281668606, 0.0323151446536046, 0.05042194670320882], [2.5625, 0.018896962081305924, 0.030539250270537215, 0.04790334138639207], [2.625, 0.017716678023141905, 0.02874599949386512, 0.045460857200582926], [2.6875, 0.01685786135887225, 0.02687113035313193, 0.04315316097730514], [2.75, 0.016147339407018218, 0.024990430958452128, 0.0410804508135524], [2.8125, 0.015382153472151354, 0.02324351171605043, 0.03933341531363028], [2.875, 0.014435181129049231, 0.02173906115755186, 0.03793317102285061], [2.9375, 0.013301086843552523, 0.02049668851397566, 0.0368074152063253], [3.0, 0.012078932562744645, 0.01944900457360319, 0.035816829496174915]], "transverse_max_error": 0.0}]}
```

## Checkpoint 45 — preregistration: distinguish wall response, direct transfer loss, and feedback (2026-12-19)

**Question.** Does a detectable difference remain beyond the wall-only response and direct transfer loss when the field can feed back into the wave? This is an attribution screen, not spectral identification, a frequency estimator, or a universality test. The scope is a deliberately simplified stripe geometry; no changes to the stock solver or any deployed configuration.

**Matched arms.** Same pinned stock Core math blob `bb877021810691223a0eb960a45493a2e351112a` with the isolated absorbing x wall from checkpoint 43. Use the same packet as the echo control shifted to one of two independently declared starting positions .47 and .40, with n=32 or 64, DT=1/64, horizon 3, same independently fixed boundaries, ISOTROPIC free wave and no noise/μ. Compare (1) wall only, no transfer and no generated phi; (2) transfer-loss only, exact native wave-energy loss kept, reset phi at each step's input so it cannot feed back; (3) full native transfer and retained phi, including the native local interaction and drift (cell-space drift scaled n/32). Arms 2 and 3 use the same coefficient for direct transfer. This is a scratch intervention defining a control, not a physical solution or software patch. With zero initial phi, loss and full must match exactly in psi and phi after their first step; full phi must then be positive somewhere. Phase effects of individual feedback terms are not separated by this contrast. Phi diffusion is explicitly time-scaled with matching long-wave cell coefficients; its gradients at the outer seam still use existing default handling.

**Readouts.** Record normalized whole-field complex RMS deltas of loss minus wall and full minus loss, and the same backward-local index as checkpoint 43 in each arm. The wall-only .47 anchor must match both checkpoint 44 absorbing rows to 1e-12, and wall-only phi must stay zero. Record all guards. A bounded feedback detection requires the valid run, max full-minus-loss greater than 1e-8 for all four pairs, and fine/coarse max ratios in [0.5,2] at each starting point. This broad screen is not continuum convergence or a resonance test. Its failure is retained, not repaired after looking. Full and loss may differ in amplitude and phase; no spectral label follows from any RMS difference. Report backward-index changes as local energy, not total reflection; only an independently frozen spectral test can later distinguish a repeatable rhythm from a transient. No target from primes or zeros.

**Runtime** Python 3.12.16 / NumPy 2.3.5 / torch 2.9.1+cpu, deterministic single thread; exact harness SHA-256 `1e31c71cbcc0929430048e2d22a62ac8fa7b031656dde456292e1b013a0c0183` including final newline. Its only argument is the stock math file. Pinned source and syntax checked before registration, no model execution. Two fresh byte-identical JSON receipts, validity distinct from the scientific detection flag. Retain all traces and show the actual measured contrasts with units and an honest scale.
```python
import hashlib, json, os, sys, types
from pathlib import Path
import numpy as np
import torch

os.environ["LINEUM_DEVICE"]="torch-cpu"
torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
assert sys.version.split()[0]=="3.12.16" and np.__version__=="2.3.5" and torch.__version__=="2.9.1+cpu"
data=Path(sys.argv[1]).read_bytes()
blob=hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
assert blob=="bb877021810691223a0eb960a45493a2e351112a"
src=data.decode()
key="        # --- HARD PADDING WALL & PML Absorbing Boundary"
stop="        amp_post = torch.abs(psi)"
start=src.index(key); end=src.index(stop,start)
assert src.count(key)==1 and "pml_depth = 6" in src[start:end]
replacement="""        ix = torch.arange(size, device=device)
        wall = 31 * size // 32
        width = 6 * size // 32
        d = torch.minimum(ix, wall-ix)
        psi = psi * torch.exp(-20.0 * (d < width).to(phi.dtype)[None, :] * cfg.dt)
        psi[:, d <= 0] = 0.0

"""
m=types.ModuleType("lineum_coupling_screen")
sys.modules[m.__name__]=m
exec(compile(src[:start]+replacement+src[end:],m.__name__,"exec"),m.__dict__)
assert m.ExecutionPolicy.uses_pytorch() and str(m.ExecutionPolicy.get_device())=="cpu"
DT=1/64
D=.01
T=3
def packet(n,center):
    x=np.arange(n)/n
    k=np.arange(1,10)
    amps=np.exp(-.5*((k-5)/2.)**2)
    a=np.sum(amps[:,None]*np.exp(2j*np.pi*k[:,None]*(x[None,:]-center)),axis=0)
    a*=.05/np.sqrt(np.mean(np.abs(a)**2))
    return np.broadcast_to(a[None,:],(n,n)).copy()
def rms(z):
    return float(np.sqrt(np.mean(np.abs(z)**2)))
def run(n,center):
    x=np.arange(n)/n
    slab=(x>=.3125)&(x<=.6875)
    freq=np.rint(n*np.fft.fftfreq(n)).astype(int)
    band=(freq>=-9)&(freq<=-1)
    def back(psi):
        f=np.fft.fft(psi,axis=1)
        return float(np.sum(np.abs(np.fft.ifft(f*band[None,:],axis=1)[:,slab])**2)/(psi.size*.05**2))
    a=packet(n,center); z=np.zeros((n,n))
    cfg={name:m.CoreConfig(dt=DT,psi_diffusion=D*n*n,phi_diffusion=.05*(n/32)**2,
        drift_strength=(-.004 if name!="boundary" else 0.)*(n/32),reaction_strength=0.,
        phi_diffusion_scales_with_dt=True,mode_coupling_strength=.001,use_mode_coupling=(name!="boundary"),
        use_mu=False,disable_quantum_noise=True,disable_pml=True,wave_lpf_enabled=False,
        physics_mode_psi="wave_baseline",stencil_type="ISOTROPIC") for name in ("boundary","loss","full")}
    states={name:dict(psi=a.copy(),phi=z.copy(),kappa=np.ones((n,n)),mu=z.copy()) for name in cfg}
    guard=False; first=None; trace=[]
    for j in range(int(T/DT)+1):
        if j:
            for name in cfg:
                s=states[name]
                if name=="loss": s=dict(s,phi=z.copy())
                res=m.step_core(s,cfg[name])
                t=res["telemetry"]
                guard=bool(guard or t["cap_triggers"] or t["fold_triggers"] or t["is_nan"] or not np.isfinite(res["psi"]).all() or not np.isfinite(res["phi"]).all())
                states[name]=res
            if j==1:
                first=bool(np.array_equal(states["loss"]["psi"],states["full"]["psi"]) and np.array_equal(states["loss"]["phi"],states["full"]["phi"]) and np.max(states["full"]["phi"])>0)
        if j%4==0:
            b,l,c=(states[name]["psi"] for name in ("boundary","loss","full"))
            trace.append([j*DT,rms(l-b)/.05,rms(c-l)/.05,back(b),back(l),back(c),float(np.max(states["full"]["phi"]))])
    max_loss=max(r[1] for r in trace)
    max_feedback=max(r[2] for r in trace)
    max_echo_delta=max(abs(r[5]-r[4]) for r in trace)
    return dict(n=n,center=center,first_step_gate=first,no_guard=not guard,boundary_phi_zero=bool(np.all(states["boundary"]["phi"]==0)),
        max_loss=max_loss,max_feedback=max_feedback,max_echo_delta=max_echo_delta,trace=trace)
rows=[run(n,x) for n in (32,64) for x in (.47,.40)]
ratios=[rows[i+2]["max_feedback"]/rows[i]["max_feedback"] if rows[i]["max_feedback"]>0 else None for i in range(2)]
r0=next(r for r in rows if r["n"]==32 and r["center"]==.47)
r1=next(r for r in rows if r["n"]==64 and r["center"]==.47)
baseline_match=abs(max(p[3] for p in r0["trace"] if 1.5<=p[0]<=3.)-.09224431559740191)<1e-12 and abs(max(p[3] for p in r1["trace"] if 1.5<=p[0]<=3.)-.0713327124971769)<1e-12
go=bool(baseline_match and all(r["first_step_gate"] and r["no_guard"] and r["boundary_phi_zero"] for r in rows))
detected=bool(go and all(r["max_feedback"]>1e-8 for r in rows) and all(f is not None and .5<=f<=2 for f in ratios))
print(json.dumps(dict(valid=go,registered_feedback_gate=detected,baseline_match=baseline_match,rows=rows,ratios=ratios,blob=blob,env=dict(python=sys.version.split()[0],numpy=np.__version__,torch=torch.__version__)),sort_keys=True,allow_nan=False))
raise SystemExit(0 if go else 1)
```

## Checkpoint 46 — matched-wall field feedback screen: detected, approximately one part in ten million (2026-12-19)

Exact checkpoint 45 harness at `c38013f1a4765756840b65f01740df998b774900` ran in two fresh verified CPU PyTorch processes, both exit 0. Full stdout was byte-identical with SHA-256 `578c0af5d76f215c21ce19ac38879402ce3c973448d9f92512d893e0440bcc94`. All validity tests and the bounded feedback gate passed. In both reference-position runs, wall-only matched the retained absorbing echo anchor; in all four cases, the first step had equal loss/full fields, no numerical guards fired, and boundary-only phi stayed zero. This supplies a causal contrast between retained phi and the reset-phi loss-only scratch control under these exact conditions, not between abstract mechanisms more generally.

| Mesh | Packet start | Peak RMS change from direct loss, relative to input | Additional peak RMS difference with retained phi, relative to input | Max change to local backward energy index, full vs loss |
| --- | ---: | ---: | ---: | ---: |
| 32 × 32 | .47 | 3.2635e-4 | 1.0236e-7 | 4.1941e-8 |
| 32 × 32 | .40 | 3.4762e-4 | 1.2324e-7 | 4.2322e-8 |
| 64 × 64 | .47 | 2.8367e-4 | 9.2231e-8 | 3.2978e-8 |
| 64 × 64 | .40 | 3.0056e-4 | 1.0873e-7 | 3.2363e-8 |

Fine/coarse feedback peak ratios were 0.901 and 0.882 for the two starting points. At this amplitude and horizon the feedback contribution is around one ten-millionth of the initial wave RMS; direct transfer loss was roughly three thousand times larger. The additional backward-index signal is also tiny. A numerically reproducible difference can result from simple transient distortion and is not evidence that the field has a new tone. This is a fixed time-step two-grid screen, not proof of continuum convergence, universality, or behavior at other amplitudes. Reproduction used the scratch experimental wall; stock Core, whitepapers, public website and production services were not changed.

**Next gate:** a spectral follow-up is warranted only if the expected tiny signal can be resolved outside numerical, boundary and amplitude-control variation. State a detection floor before any spectrum; first demonstrate sensitivity and null behavior with synthetic injected tones and retained wall-only and loss-only controls. Compare at least a timestep refinement and a genuinely held-out excitation before treating any shared peak as a candidate. If the resolution/baseline is too large, record the measurement limitation rather than increasing amplitude to manufacture a tone. No prime/zero comparator opened.

**Exact JSON receipt:**
```json
{"baseline_match": true, "blob": "bb877021810691223a0eb960a45493a2e351112a", "env": {"numpy": "2.3.5", "python": "3.12.16", "torch": "2.9.1+cpu"}, "ratios": [0.9010538652168109, 0.8822441882024742], "registered_feedback_gate": true, "rows": [{"boundary_phi_zero": true, "center": 0.47, "first_step_gate": true, "max_echo_delta": 4.194135404256283e-08, "max_feedback": 1.0235849293338709e-07, "max_loss": 0.00032634829499057316, "n": 32, "no_guard": true, "trace": [[0.0, 0.0, 0.0, 1.0837637010035947e-32, 1.0837637010035947e-32, 1.0837637010035947e-32, 0.0], [0.0625, 3.124576362130671e-05, 8.811828342899425e-10, 3.698951716085307e-06, 3.6987205531885514e-06, 3.6987205612531195e-06, 1.032290877478095e-06], [0.125, 6.248899343786451e-05, 3.899924211750916e-09, 5.865828644256497e-06, 5.865095489335906e-06, 5.8650956745772624e-06, 1.9083088700510682e-06], [0.1875, 9.371020664961216e-05, 8.470875396326456e-09, 1.4047510882375525e-05, 1.4044877255637387e-05, 1.4044877468855446e-05, 2.6650041896954722e-06], [0.25, 0.00012461796569326701, 1.3936456557129368e-08, 5.5662317506559696e-05, 5.564840362458925e-05, 5.564840804312763e-05, 3.1157849967933506e-06], [0.3125, 0.0001539058584708037, 1.9797169365164112e-08, 0.0002672768105456044, 0.000267193298657445, 0.0002671933115636889, 3.5150895245664073e-06], [0.375, 0.00017866387194713143, 2.571854881202367e-08, 0.001259580497578734, 0.0012591082380004684, 0.0012591082384878207, 3.738765908243275e-06], [0.4375, 0.00019567448291499685, 3.1392002253561405e-08, 0.004532184843431818, 0.0045302024254622085, 0.004530202500386755, 3.90609469560015e-06], [0.5, 0.00020448705718116442, 3.6602439421954045e-08, 0.012156725258860034, 0.012150648356563537, 0.012150648858072127, 4.056484251022074e-06], [0.5625, 0.00020831114345773428, 4.14212327413891e-08, 0.025200915382830695, 0.02518674372236978, 0.025186745244179434, 4.118641081459488e-06], [0.625, 0.00021006468207694916, 4.59713806982604e-08, 0.04244223310597522, 0.042415714757191365, 0.04241571814208456, 4.37290575852953e-06], [0.6875, 0.00021153452060684955, 5.0299838119573896e-08, 0.06145788386372217, 0.061415645705047074, 0.06141565202188876, 4.913228333405399e-06], [0.75, 0.00021397808963494322, 5.440973008501571e-08, 0.08035419257541897, 0.08029394896889115, 0.08029395923942637, 5.464649247850324e-06], [0.8125, 0.00021806015362367144, 5.828913807142871e-08, 0.09764601769490115, 0.09756671178282396, 0.09756672669171321, 5.906000302335875e-06], [0.875, 0.00022389759787613256, 6.194302281241802e-08, 0.11169182958249539, 0.11159414104600339, 0.11159416090518709, 6.252227459030939e-06], [0.9375, 0.00023122759560402655, 6.539602737263657e-08, 0.12165867051090065, 0.12154466785687112, 0.12154469270781257, 6.520594878358465e-06], [1.0, 0.00023961959129669636, 6.868141390138073e-08, 0.12799265713353453, 0.12786472720951372, 0.12786475679700296, 6.72802272809304e-06], [1.0625, 0.0002485216725838105, 7.183075724643997e-08, 0.13111139680522815, 0.13097216356191657, 0.13097219719627373, 6.887993047218403e-06], [1.125, 0.0002574117018224447, 7.489280472392838e-08, 0.13095872531975322, 0.13081147813762536, 0.13081151480390274, 7.011873081284191e-06], [1.1875, 0.00026593842913264464, 7.792152302522176e-08, 0.12778113474643163, 0.1276294831926992, 0.1276295219160466, 7.1090538178709726e-06], [1.25, 0.00027378714608677077, 8.088148936605737e-08, 0.12229516552953727, 0.1221423905337626, 0.1221424306162446, 7.1848266289906066e-06], [1.3125, 0.00028083470864164183, 8.369483302614173e-08, 0.11536834578496208, 0.11521702261658275, 0.11521706362247555, 7.244032965460466e-06], [1.375, 0.0002871450321448396, 8.631273035178686e-08, 0.10777139885263073, 0.10762331348907496, 0.10762335511704223, 7.292583968642324e-06], [1.4375, 0.00029254785817212455, 8.866288325586274e-08, 0.09998677724172282, 0.09984314801831042, 0.09984318995966446, 7.332496379788302e-06], [1.5, 0.0002968792145531989, 9.065647543392944e-08, 0.09224431559740191, 0.09210605140112815, 0.09210609326395783, 7.362367081381016e-06], [1.5625, 0.0003005356462731205, 9.237921597913594e-08, 0.08477628473862116, 0.08464392382879421, 0.0846439651959055, 7.385488469004455e-06], [1.625, 0.00030386714433477464, 9.398571559800778e-08, 0.07777729105843405, 0.0776510042479098, 0.07765104474738166, 7.4076327490989005e-06], [1.6875, 0.00030652895625132403, 9.537792695732903e-08, 0.07118858991200988, 0.07106855917590335, 0.07106859843327662, 7.428925755355264e-06], [1.75, 0.0003082862498553336, 9.640111071550007e-08, 0.06496570080632755, 0.06485210901247782, 0.06485214666704868, 7.445067806814207e-06], [1.8125, 0.0003096538094256953, 9.718431546337617e-08, 0.05931653364684797, 0.05920911861788479, 0.05920915446691943, 7.454231805828116e-06], [1.875, 0.0003113428911902519, 9.799923201931862e-08, 0.05436230221781003, 0.05426046726314421, 0.05426050126817359, 7.4597826703293435e-06], [1.9375, 0.00031347371628711186, 9.889330854824483e-08, 0.04994861715920665, 0.049851934311714856, 0.049851966457369966, 7.467025884104748e-06], [2.0, 0.0003155167618350381, 9.96290888374014e-08, 0.04595050334890631, 0.045858693131732346, 0.045858723401436194, 7.478613315606618e-06], [2.0625, 0.00031678496213904137, 9.994430884370733e-08, 0.042367426616349756, 0.04228013283945326, 0.04228016126877918, 7.492888510574723e-06], [2.125, 0.0003171231482677218, 9.982552304768518e-08, 0.03909226269877188, 0.039009278868435256, 0.0390093054949855, 7.505780509683996e-06], [2.1875, 0.0003172304100616923, 9.955647084533868e-08, 0.03597123388666726, 0.035892631881711226, 0.0358926567178592, 7.513962343372323e-06], [2.25, 0.0003180288912560838, 9.950078150686413e-08, 0.03309180289384034, 0.033017429145550704, 0.033017452303501296, 7.516847628882718e-06], [2.3125, 0.0003197235580243788, 9.981752785285834e-08, 0.030741753278165623, 0.030670744246443133, 0.030670766036550445, 7.516621800419317e-06], [2.375, 0.00032170889304338195, 1.0037031081248878e-07, 0.02903495659515253, 0.028966079550747578, 0.02896610036167411, 7.51676539086091e-06], [2.4375, 0.0003233122472451096, 1.0088679824326882e-07, 0.027691169666203552, 0.027623753799949843, 0.02762377385200466, 7.5202878254460704e-06], [2.5, 0.00032438543541397935, 1.0117354956636839e-07, 0.026234655414981073, 0.026169149871805544, 0.02616916909192002, 7.528637947371046e-06], [2.5625, 0.0003251810744489998, 1.0119515446653822e-07, 0.024389316548645686, 0.02432689814338263, 0.02432691628325154, 7.541439449017258e-06], [2.625, 0.0003258760086038661, 1.0102685548990666e-07, 0.022283680798303354, 0.022225262098499905, 0.0222252789884726, 7.556903574025862e-06], [2.6875, 0.00032634829499057316, 1.0079123472112294e-07, 0.020322932066156395, 0.020268386812210284, 0.0202684025487056, 7.5727768076019744e-06], [2.75, 0.0003263294169036965, 1.0060888399762534e-07, 0.01888817249319653, 0.01883630070209779, 0.018836315652140716, 7.587203015219559e-06], [2.8125, 0.0003257030789742931, 1.0057810083507329e-07, 0.01809477085614845, 0.01804395014838124, 0.018043964789699492, 7.599045031636658e-06], [2.875, 0.00032472804316279076, 1.007990217864697e-07, 0.017742836003192836, 0.017691897936700146, 0.017691912640027514, 7.607911610608485e-06], [2.9375, 0.00032402403937496185, 1.0137646099699879e-07, 0.017462407094162937, 0.017411185861468174, 0.017411200745284433, 7.6141340859519985e-06], [3.0, 0.0003242712167058363, 1.0235849293338709e-07, 0.016929080300926113, 0.016878368488535047, 0.016878383413587248, 7.618603303934627e-06]]}, {"boundary_phi_zero": true, "center": 0.4, "first_step_gate": true, "max_echo_delta": 4.2322371732184116e-08, "max_feedback": 1.2324218712761266e-07, "max_loss": 0.00034762159408062914, "n": 32, "no_guard": true, "trace": [[0.0, 0.0, 0.0, 6.28851099009509e-33, 6.28851099009509e-33, 6.28851099009509e-33, 0.0], [0.0625, 3.124488162176237e-05, 8.81188984666669e-10, 3.4520943190522837e-06, 3.4518785755235594e-06, 3.451878612512154e-06, 1.0137733171892422e-06], [0.125, 6.248768270582856e-05, 3.899939448199589e-09, 5.995143240068311e-06, 5.994393904907683e-06, 5.994394125935099e-06, 1.941732270555038e-06], [0.1875, 9.372761212644885e-05, 8.470854614805077e-09, 8.585445094473085e-06, 8.58383548818219e-06, 8.583836054427782e-06, 2.6510293391041625e-06], [0.25, 0.0001249463429053073, 1.3936655191586574e-08, 6.6475107112778555e-06, 6.645849046922027e-06, 6.645850601287803e-06, 3.1524317119006256e-06], [0.3125, 0.00015592290991058139, 1.980413397327046e-08, 2.908582660011597e-05, 2.9076738612196237e-05, 2.907673686732457e-05, 3.4956792757422555e-06], [0.375, 0.00018563159088863876, 2.5788562791159e-08, 0.00018941841577851633, 0.0001893473965605088, 0.00018934740013861698, 3.750907154165754e-06], [0.4375, 0.00021165984135909844, 3.172942256486163e-08, 0.0008560487792750787, 0.000855674336277292, 0.0008556743837578872, 3.894883190811977e-06], [0.5, 0.00023092604811607702, 3.745765549086578e-08, 0.003061121620236299, 0.003059591426811451, 0.0030595915339057603, 4.016898520996119e-06], [0.5625, 0.00024243213047130276, 4.274926182507727e-08, 0.008472220553709019, 0.00846745622242857, 0.008467456523443483, 4.10467479809121e-06], [0.625, 0.00024800121100900045, 4.748897175109139e-08, 0.018243928632900013, 0.01823252963007402, 0.01823253062278824, 4.149718688801039e-06], [0.6875, 0.0002500998021302753, 5.1764857926273334e-08, 0.03192849599471852, 0.03190655249189459, 0.031906554918502805, 4.22971570534984e-06], [0.75, 0.00025083302205351787, 5.5772518754716604e-08, 0.047916211767363465, 0.0478802877500745, 0.047880292357435524, 4.297416326060194e-06], [0.8125, 0.0002517250704269897, 5.967993454084234e-08, 0.06470111570029871, 0.0646485669094846, 0.0646485745186617, 4.694097620432008e-06], [0.875, 0.0002536827271887157, 6.35611720245276e-08, 0.08104335308223967, 0.08097247050488603, 0.08097248200747643, 5.211343614976923e-06], [0.9375, 0.000257125676847002, 6.742691049246353e-08, 0.09536116194574326, 0.09527180191228515, 0.09527181783429764, 5.642175959044842e-06], [1.0, 0.00026201061259441386, 7.126052080200691e-08, 0.10636233761003526, 0.10625602742960952, 0.10625604776589291, 5.994297365022729e-06], [1.0625, 0.00026809090381833936, 7.505712218015024e-08, 0.11408067101386489, 0.11395952351395075, 0.113959548243027, 6.279650466923311e-06], [1.125, 0.00027500946353702836, 7.878772854018691e-08, 0.11908846558847144, 0.11895456510648642, 0.11895459442726128, 6.509389895172602e-06], [1.1875, 0.0002823205797556761, 8.234190249304058e-08, 0.12149671600521637, 0.1213525228842511, 0.121352556747805, 6.693287321783868e-06], [1.25, 0.00028968694134935387, 8.563545489352756e-08, 0.12123496534785734, 0.12108351483129326, 0.12108355255149614, 6.841628255638912e-06], [1.3125, 0.0002967259041765725, 8.865703703924597e-08, 0.11852566514345073, 0.1183702007135689, 0.11837024111456447, 6.9614501121896545e-06], [1.375, 0.0003031132920009011, 9.143524784706067e-08, 0.11390214344648195, 0.1137456340584729, 0.11374567589808608, 7.0568811477675275e-06], [1.4375, 0.0003089176614600466, 9.404317009506705e-08, 0.10805743541555349, 0.107902212877385, 0.10790225519975673, 7.134192909290255e-06], [1.5, 0.00031420354891799053, 9.654717107343161e-08, 0.10161635520953059, 0.10146404338618517, 0.10146408563850857, 7.19972717084488e-06], [1.5625, 0.0003185974777353883, 9.886572695889445e-08, 0.0949294573242147, 0.09478124434306676, 0.09478128626558417, 7.252905159269723e-06], [1.625, 0.00032206715753122883, 1.0088540046065646e-07, 0.08821278761774341, 0.08806955675541707, 0.08806959824152778, 7.2927778255250344e-06], [1.6875, 0.0003252545495638183, 1.0274753816633302e-07, 0.08173760423561875, 0.08159978689693775, 0.08159982795340613, 7.32539540397586e-06], [1.75, 0.0003282861375237463, 1.0461809197473218e-07, 0.07561506750848447, 0.0754828554563587, 0.07548289611713319, 7.3571026160129575e-06], [1.8125, 0.0003305075299252499, 1.0636653728925647e-07, 0.06974485706694374, 0.06961855765213121, 0.069618597845622, 7.387080528647675e-06], [1.875, 0.0003316520599341983, 1.0781099843532503e-07, 0.06415660018923847, 0.0640364179661377, 0.06403645754720262, 7.410123343203838e-06], [1.9375, 0.0003324253961129478, 1.0908808724198322e-07, 0.059043398568647786, 0.05892911148081848, 0.05892915036417122, 7.424018530118005e-06], [2.0, 0.00033375743983225163, 1.1054228893823853e-07, 0.05447438088486948, 0.05436553979167356, 0.05436557794703539, 7.432446473792887e-06], [2.0625, 0.0003358449066149845, 1.1232293831430929e-07, 0.05039644167091341, 0.05029260496142939, 0.05029264232978063, 7.441742635024769e-06], [2.125, 0.0003379207842163978, 1.1419569074660238e-07, 0.04676616258874466, 0.04666688887958575, 0.046666925367573955, 7.455828031713636e-06], [2.1875, 0.0003390175514401032, 1.1576695753427523e-07, 0.04345105767288972, 0.04335611127649464, 0.043356146748162516, 7.473847781237258e-06], [2.25, 0.00033901129444768223, 1.1685552732421055e-07, 0.04022852872409676, 0.040138115234854346, 0.04013814946669077, 7.49160032689451e-06], [2.3125, 0.00033873299561894445, 1.1762039636304214e-07, 0.03705662439362273, 0.036971028949566644, 0.036971061704270294, 7.5047270106490736e-06], [2.375, 0.0003390808762821704, 1.1838148075545046e-07, 0.034208507397812574, 0.034127357629535386, 0.03412738886070518, 7.511329043168467e-06], [2.4375, 0.0003402423840142981, 1.1935022586031672e-07, 0.032019021655965485, 0.03194106939477512, 0.03194109934416394, 7.512687766633982e-06], [2.5, 0.00034179477079347183, 1.2050106610886168e-07, 0.030513249019276177, 0.030437060245665244, 0.030437089263107026, 7.512189466114315e-06], [2.5625, 0.0003433126529909424, 1.2164229926918252e-07, 0.029315379665092407, 0.02924035425103345, 0.02924038247662469, 7.5135546696084375e-06], [2.625, 0.0003447000649849708, 1.2256487375717723e-07, 0.027922886703228605, 0.027849684339044903, 0.027849711548668, 7.5194067790954815e-06], [2.6875, 0.0003460004611592177, 1.231218889713393e-07, 0.02607843956242019, 0.02600844697615956, 0.0260084727328925, 7.5304901603351905e-06], [2.75, 0.0003470870038836572, 1.2324218712761266e-07, 0.023924049191155396, 0.023858347608090382, 0.023858371582480435, 7.54576452669199e-06], [2.8125, 0.00034762159408062914, 1.2293181383735773e-07, 0.021867440069237142, 0.02180602352012026, 0.021806045732289035, 7.563228876847514e-06], [2.875, 0.0003472623414500169, 1.2225726470709343e-07, 0.020308249790737753, 0.020249946676850494, 0.02024996751234799, 7.5807314462589245e-06], [2.9375, 0.00034593849957473803, 1.2133681065821103e-07, 0.019404034644434544, 0.01934711819628241, 0.01934713820746196, 7.596416091666352e-06], [3.0, 0.00034404394073942634, 1.2036641409218593e-07, 0.019004678079170948, 0.018947748744013376, 0.018947768376525093, 7.609038296052335e-06]]}, {"boundary_phi_zero": true, "center": 0.47, "first_step_gate": true, "max_echo_delta": 3.297846019878481e-08, "max_feedback": 9.223051569539605e-08, "max_loss": 0.00028367096433945733, "n": 64, "no_guard": true, "trace": [[0.0, 0.0, 0.0, 2.294703824485816e-33, 2.294703824485816e-33, 2.294703824485816e-33, 0.0], [0.0625, 3.1245314570659875e-05, 8.914451751368223e-10, 3.999245469465941e-06, 3.998995539220418e-06, 3.998995557823796e-06, 1.0323534580147233e-06], [0.125, 6.248809439343948e-05, 3.943262438871823e-09, 6.4892264449869495e-06, 6.488415374969363e-06, 6.488415584290058e-06, 1.9494762121390835e-06], [0.1875, 9.369143990751385e-05, 8.558026958479135e-09, 1.570975597970249e-05, 1.5706810709496133e-05, 1.5706811378782062e-05, 2.6643997662149393e-06], [0.25, 0.0001244384884705042, 1.4065550557805696e-08, 5.632607708629349e-05, 5.631199723277135e-05, 5.631200287146157e-05, 3.1713410177615072e-06], [0.3125, 0.00015306756800614562, 1.995514508440114e-08, 0.00024098473767358134, 0.00024090944064266052, 0.00024090944946008155, 3.5133095016308015e-06], [0.375, 0.000176249109144862, 2.5870591403083097e-08, 0.001035415388145499, 0.0010350271752665805, 0.0010350271763572146, 3.7403831298189495e-06], [0.4375, 0.0001907646590461347, 3.145575245242655e-08, 0.0035449028706750593, 0.0035433522985221003, 0.0035433523791164622, 3.918332051787598e-06], [0.5, 0.00019689831753302774, 3.647054757959702e-08, 0.009254009062115787, 0.00924938316991637, 0.00924938358586181, 4.037961034893768e-06], [0.5625, 0.00019821213892405097, 4.096768508482267e-08, 0.018929249641672176, 0.018918604835466073, 0.018918606021813993, 4.158260010306209e-06], [0.625, 0.0001975109041410779, 4.5043405459294466e-08, 0.031776933435380954, 0.03175707887844492, 0.031757081520571905, 4.577839252699979e-06], [0.6875, 0.0001966273800885468, 4.874907718359397e-08, 0.046085938435896937, 0.04605426495482671, 0.04605426989969493, 5.1781066241314865e-06], [0.75, 0.00019685412179653214, 5.212128713174384e-08, 0.06030773827973111, 0.06026252401463355, 0.06026253200704595, 5.649016259767999e-06], [0.8125, 0.0001988243361874214, 5.520339241164867e-08, 0.07323115704538931, 0.0731716803338295, 0.07317169190242807, 6.009969084749978e-06], [0.875, 0.0002026222323617834, 5.8055234954232075e-08, 0.0838986417967656, 0.08382526188930763, 0.08382527735434239, 6.283160824920957e-06], [0.9375, 0.00020800273174702646, 6.074636772246106e-08, 0.09186930676865633, 0.09178321881716228, 0.09178323818999225, 6.4892581286824566e-06], [1.0, 0.0002144964562633001, 6.333831710937361e-08, 0.09712197605690263, 0.09702490167160148, 0.09702492456026313, 6.644879410028597e-06], [1.0625, 0.00022157882284875097, 6.589574626614105e-08, 0.09964065353322135, 0.0995348405088898, 0.09953486624440305, 6.762813530114021e-06], [1.125, 0.00022880274680523057, 6.846965865216396e-08, 0.099515064877653, 0.09940317225471476, 0.09940320016456777, 6.852804492741229e-06], [1.1875, 0.00023581868422602298, 7.10428506606406e-08, 0.0971618816380826, 0.09704656921107002, 0.09704659879556914, 6.921686386582954e-06], [1.25, 0.00024242133911065575, 7.35455653543072e-08, 0.09320744074596898, 0.09309100303828105, 0.0930910339579444, 6.974950110410385e-06], [1.3125, 0.00024843769492063396, 7.589038982588126e-08, 0.08825669260013108, 0.08814093047742201, 0.08814096244250198, 7.017334862604227e-06], [1.375, 0.0002536369245972474, 7.798773679170585e-08, 0.08276188448037058, 0.08264816390143671, 0.08264819657581375, 7.0511659662739905e-06], [1.4375, 0.0002579769181368181, 7.980480250770959e-08, 0.07703874618217846, 0.07692808137639506, 0.07692811435485526, 7.077310331422794e-06], [1.5, 0.0002616612755877968, 8.141029437790897e-08, 0.0713327124971769, 0.07122579249902243, 0.07122582534931728, 7.098392783891847e-06], [1.5625, 0.0002647065593009401, 8.283794574921395e-08, 0.06580509793733781, 0.06570235665250693, 0.06570238895877809, 7.117302065786415e-06], [1.625, 0.0002669394907089011, 8.401054600660208e-08, 0.06052624565321837, 0.060427969304359126, 0.060428000688888435, 7.133568617634111e-06], [1.6875, 0.0002685510680945761, 8.493027803011134e-08, 0.055568003619472485, 0.055474310655923564, 0.05547434081788692, 7.1450339961505265e-06], [1.75, 0.00027008242938643764, 8.574941787371315e-08, 0.05102536519399876, 0.05093614789675893, 0.050936176647456304, 7.1520483464702135e-06], [1.8125, 0.00027179529065179486, 8.655701056883175e-08, 0.046927537601399665, 0.046842557515075434, 0.04684258475843728, 7.15787892437546e-06], [1.875, 0.0002733923328569872, 8.723409099047863e-08, 0.04322552232009193, 0.043144549474084234, 0.04314457516538774, 7.165473503234536e-06], [1.9375, 0.0002744111173198632, 8.759037714961792e-08, 0.03985699445551464, 0.03977984539577932, 0.03977986952487067, 7.1748871865393665e-06], [2.0, 0.0002747656481672471, 8.759009037932064e-08, 0.03676447576708794, 0.03669101943272832, 0.036691042018058735, 7.183724322775857e-06], [2.0625, 0.0002748975510980547, 8.741610032350417e-08, 0.03391408240465349, 0.03384420586245793, 0.033844226956850305, 7.189479091603222e-06], [2.125, 0.0002754002102273462, 8.732885122061352e-08, 0.031348623870292455, 0.03128207797192982, 0.03128209769385593, 7.1914755704188e-06], [2.1875, 0.0002764893982991805, 8.746559312654863e-08, 0.029151879172100666, 0.02908817835628904, 0.029088196897744462, 7.191173770158196e-06], [2.25, 0.0002778773803120611, 8.776002449983387e-08, 0.027310983553804246, 0.027249602161410286, 0.027249619720634326, 7.191105353878482e-06], [2.3125, 0.0002791194268334087, 8.802987962230781e-08, 0.02565553261629575, 0.025596272001486255, 0.025596288686557334, 7.193450080790774e-06], [2.375, 0.0002799718520500095, 8.812266673874395e-08, 0.023974988502568868, 0.023918114748404124, 0.02391813055079362, 7.199115340561084e-06], [2.4375, 0.0002804221889716983, 8.799768957492291e-08, 0.0221949548249346, 0.02214091981150713, 0.02214093468193011, 7.207598111716049e-06], [2.5, 0.00028051353769395596, 8.772227359297254e-08, 0.020433624281668606, 0.02038260336136377, 0.02038261732192265, 7.217452606914855e-06], [2.5625, 0.00028024898370574905, 8.742610995406904e-08, 0.018896962081305924, 0.01884859997120688, 0.018848613172265487, 7.227008850052012e-06], [2.625, 0.0002796653372982466, 8.725325247778222e-08, 0.017716678023141905, 0.01767023211359933, 0.01767024479705738, 7.234969977670609e-06], [2.6875, 0.0002789578314459083, 8.733091533842299e-08, 0.01685786135887225, 0.016812616074996282, 0.016812628475495524, 7.240695277059825e-06], [2.75, 0.00027850136478527627, 8.774923786937531e-08, 0.016147339407018218, 0.01610299462433201, 0.016103006874665694, 7.244219573794423e-06], [2.8125, 0.00027870428611201804, 8.853500845444696e-08, 0.015382153472151354, 0.015338951355039654, 0.015338963448401462, 7.246111709247761e-06], [2.875, 0.00027977632834148163, 8.963164625625571e-08, 0.014435181129049231, 0.014393739011523665, 0.014393750830464604, 7.247229882582076e-06], [2.9375, 0.0002815803443405887, 9.091369369537934e-08, 0.013301086843552523, 0.013262071686994593, 0.013262083073028322, 7.2484595783013775e-06], [3.0, 0.00028367096433945733, 9.223051569539605e-08, 0.012078932562744645, 0.012042749555008626, 0.01204276038341932, 7.250531297144646e-06]]}, {"boundary_phi_zero": true, "center": 0.4, "first_step_gate": true, "max_echo_delta": 3.2363155613723826e-08, "max_feedback": 1.0872970333469804e-07, "max_loss": 0.00030056015758772456, "n": 64, "no_guard": true, "trace": [[0.0, 0.0, 0.0, 6.61527574944718e-33, 6.61527574944718e-33, 6.61527574944718e-33, 0.0], [0.0625, 3.124474295698434e-05, 8.914446896529458e-10, 2.946140293335625e-06, 2.9459561718954525e-06, 2.9459562121568928e-06, 1.035617310091076e-06], [0.125, 6.24872280800283e-05, 3.943261282927989e-09, 5.448418419661857e-06, 5.447737427176865e-06, 5.447737654710515e-06, 1.941760149815748e-06], [0.1875, 9.372646169060978e-05, 8.55799607463091e-09, 7.197920846155337e-06, 7.196571386499544e-06, 7.196572142091833e-06, 2.6508104797035092e-06], [0.25, 0.00012493248322639216, 1.4066109372388184e-08, 6.376660308612845e-06, 6.375066352783627e-06, 6.3750675211484065e-06, 3.1593616994671245e-06], [0.3125, 0.0001557862473350814, 1.9966932226530042e-08, 2.7289823232162302e-05, 2.728129642076092e-05, 2.7281295191013284e-05, 3.5071591645742944e-06], [0.375, 0.000184979786195496, 2.5972156002266918e-08, 0.00015588360454777626, 0.00015582515866718928, 0.0001558251712223595, 3.7492352017942634e-06], [0.4375, 0.00020970870625297442, 3.190738488423368e-08, 0.0006706178779646462, 0.0006703245439057715, 0.000670324596193827, 3.91470617482881e-06], [0.5, 0.0002268372142825615, 3.756778782688035e-08, 0.0023180035627642565, 0.002316844838607164, 0.0023168449322257556, 4.032691131084332e-06], [0.5625, 0.00023582981918520029, 4.269927684533117e-08, 0.006269579902985501, 0.0062660542202926765, 0.006266054479407359, 4.0996543038641e-06], [0.625, 0.00023882371709271156, 4.718699374220339e-08, 0.013359311394936397, 0.013350964353277315, 0.013350965147892215, 4.153457776488942e-06], [0.6875, 0.00023839447481265491, 5.113014984648063e-08, 0.023352161415339006, 0.023336112171841485, 0.023336114001357725, 4.235153549230183e-06], [0.75, 0.00023668861802982568, 5.472345234081693e-08, 0.03519680768102162, 0.035170419729669604, 0.035170423175723296, 4.434147733973286e-06], [0.8125, 0.00023523219163502492, 5.812374037120921e-08, 0.04774501170042915, 0.04770623427809956, 0.047706240035149054, 4.981304803063927e-06], [0.875, 0.000234923461548908, 6.141128882077697e-08, 0.05991240180492925, 0.05986000089571002, 0.05986000957000883, 5.428226607412344e-06], [0.9375, 0.00023612663284147394, 6.461874880207378e-08, 0.07061611864548936, 0.0705499464356435, 0.07054995834869822, 5.786484793808199e-06], [1.0, 0.00023885409113206998, 6.776849962864018e-08, 0.07920512827764778, 0.0791259619868933, 0.07912597735858631, 6.070822700634385e-06], [1.0625, 0.00024288144885268472, 7.085805143328954e-08, 0.0856293079687186, 0.08553837427268901, 0.08553839339977816, 6.29550074959515e-06], [1.125, 0.00024784441751341365, 7.382017360941948e-08, 0.08993030248684766, 0.0898291868029818, 0.0898292097974793, 6.47259134084027e-06], [1.1875, 0.0002533469884857103, 7.65798381784973e-08, 0.09202794498610245, 0.09191872559114224, 0.0919187520531853, 6.612421244071853e-06], [1.25, 0.0002589812447818502, 7.912325557863741e-08, 0.09196501364118252, 0.09185012805230652, 0.09185015712692816, 6.722912784293445e-06], [1.3125, 0.00026447014690336864, 8.15006302433676e-08, 0.09005535978786737, 0.08993723847696555, 0.08993726919631945, 6.810048966656673e-06], [1.375, 0.0002697034829283863, 8.3777392831679e-08, 0.08678886167409645, 0.08666960778569774, 0.08666963937675415, 6.879729945733666e-06], [1.4375, 0.0002744834685325945, 8.595828207100223e-08, 0.08264752058873143, 0.08252879891296759, 0.08252883090519972, 6.93662509887006e-06], [1.5, 0.0002785606631598073, 8.796840064324077e-08, 0.07799952221565994, 0.07788260942852908, 0.07788264159597555, 6.982156839022033e-06], [1.5625, 0.0002820304066561596, 8.978280888559796e-08, 0.07312658121699744, 0.07301240895990095, 0.0730124412193744, 7.017757770307693e-06], [1.625, 0.0002851040557168859, 9.148830107303224e-08, 0.06824853377791491, 0.06813771880039389, 0.06813775113006744, 7.047638063673386e-06], [1.6875, 0.00028756444984137544, 9.310623857610495e-08, 0.0634796630183139, 0.06337263027673302, 0.06337266263988864, 7.0748864955347425e-06], [1.75, 0.00028912619039552363, 9.455318853570973e-08, 0.05886626318586501, 0.05876333619913035, 0.05876336849988677, 7.098182949402834e-06], [1.8125, 0.00029010554797425633, 9.585931078806254e-08, 0.05448655391749887, 0.05438788540343217, 0.05438791751445375, 7.114878736839286e-06], [1.875, 0.00029120168007455667, 9.723124822137204e-08, 0.05043986714411442, 0.05034537995507791, 0.050345411760146175, 7.125557344650077e-06], [1.9375, 0.00029270343651255755, 9.881567634165564e-08, 0.04676559600785234, 0.046675074370429025, 0.04667510575684207, 7.134178427339334e-06], [2.0, 0.0002941933667695405, 1.005018638826287e-07, 0.04342600143764922, 0.043339235243337576, 0.04333926607465896, 7.144507080318825e-06], [2.0625, 0.0002950465301239379, 1.0202077390696954e-07, 0.04033724191940431, 0.04025413113830526, 0.04025416124684572, 7.1571589078164525e-06], [2.125, 0.0002951136181139036, 1.0320252550878642e-07, 0.0374223795631805, 0.03734294051404604, 0.03734296971451858, 7.169728788093296e-06], [2.1875, 0.00029487351518751073, 1.041089222711861e-07, 0.03469152583251962, 0.03461572016732897, 0.03461574830571751, 7.179119915259623e-06], [2.25, 0.00029497583552027737, 1.0494479147725246e-07, 0.03225932640300531, 0.03218682364815698, 0.032186850673028414, 7.183835789478911e-06], [2.3125, 0.00029571531110872916, 1.058679138649266e-07, 0.030228615388000875, 0.030158791635034578, 0.030158817610985326, 7.184770948343971e-06], [2.375, 0.0002969330906487733, 1.0686997889513954e-07, 0.028546879239085676, 0.028479160020442318, 0.028479185034780884, 7.184457651068281e-06], [2.4375, 0.0002982835585337658, 1.0779955610048985e-07, 0.02700272573106756, 0.026936985926439082, 0.026937009963926326, 7.1856370145172975e-06], [2.5, 0.00029947503566053204, 1.0846599050884177e-07, 0.02537871706428992, 0.025315348722148544, 0.025315371634039383, 7.190067698760726e-06], [2.5625, 0.00030029605878265173, 1.0872970333469804e-07, 0.023615141528560722, 0.02355470443191578, 0.02355472603609218, 7.198023851573242e-06], [2.625, 0.00030056015758772456, 1.0854335337285728e-07, 0.02184355101160512, 0.021786286150849515, 0.021786306377132754, 7.20850134678303e-06], [2.6875, 0.00030013394225515894, 1.0795444698269301e-07, 0.020278935406948646, 0.02022450823392549, 0.020224527197210636, 7.219847890233395e-06], [2.75, 0.0002990503818818194, 1.0708876401942612e-07, 0.019067044437443354, 0.019014681414263237, 0.019014699366073338, 7.230410904185032e-06], [2.8125, 0.0002976044301420938, 1.0613089216159731e-07, 0.018194731776204565, 0.01814363031581604, 0.018143647516863946, 7.238976389673903e-06], [2.875, 0.0002963220793135752, 1.0529447390732124e-07, 0.017508865931477414, 0.017458599567420196, 0.01745861616925516, 7.244991605714562e-06], [2.9375, 0.000295763578207142, 1.0476354903796341e-07, 0.01681019551643016, 0.016760887363723737, 0.016760903364632495, 7.248586721536957e-06], [3.0, 0.0002962550704378474, 1.0462429237892085e-07, 0.015951343571317417, 0.01590356060525944, 0.015903575887105517, 7.250403853192854e-06]]}], "valid": true}
```

## Checkpoint 47 — preregistration: synthetic repeatable-tone detector, not applied to Lineum (2026-12-19)

**Question.** Can a simple phase-sensitive readout distinguish a stable imposed signal at a scale near the last RMS contrast from transients and noise? This is a scalar synthetic unit/calibration test, not a sensor noise estimate, a native residual analysis, or evidence of any Lineum frequency. The previous RMS observable is not a signed time series; its order of magnitude is only motivation for a synthetic amplitude. Production Core, arithmetic/zero data and existing results are untouched.

**Frozen design.** Two adjacent rectangular windows of 128 samples at 1/32 model time spacing (4 units each), linear detrend independently per window. Search only bins 3–12 fixed before any data. Require the exact same dominant bin in both windows, minimum amplitude 4e-8, at least 3× the next candidate in both, amplitude ratio in [0.5,2], wrapped phase offset ≤.45 rad. This is intentionally a grid-aligned detector; demonstrate an off-bin miss, do not claim broad sensitivity. Synthetic linear trend and bounded uniform perturbation are fixtures, not a model of simulation noise. Twenty-four deterministic seed cases each for two positives and eight negative/limitation families: all positives must identify the implanted bin, and all other fixtures must be rejected. Freeze all decisions and amplitudes in the executable below. No retuning or applying it to archived magnitude differences. Run it twice in pure hosted V8 after verified registration; require byte-identical JSON and all assertions in the returned result. Preserve fixture outcomes and easy-to-read examples, explicitly labeled synthetic.

**No-go until native test is separately scoped.** The current native run only lasts 3 units, less than one of these windows, and its archived differences are unsigned. A real application requires signed or complex probes with independent endpoint/phase handling, longer matched wall-only and loss-only trajectories, empirically verified numerical and boundary floors under step refinement, and a genuinely held-out excitation. A synthetic pass does not open the arithmetic comparison or establish an intrinsic rhythm.

```javascript
(() => {
  const N=128, dt=1/32, bins=Array.from({length:10},(_,i)=>i+3);
  const amplitudeFloor=4e-8, dominanceFloor=3, phaseTolerance=.45;
  function fit(y, start) {
    const n=N, mid=(n-1)/2;
    let mean=0, xy=0, xx=0;
    for(let i=0;i<n;i++){const u=i-mid;mean+=y[start+i]/n;xy+=u*y[start+i];xx+=u*u;}
    const slope=xy/xx;
    return bins.map(k=>{
      let re=0,im=0;
      for(let i=0;i<n;i++){const q=y[start+i]-mean-slope*(i-mid), a=2*Math.PI*k*i/n;re+=q*Math.cos(a);im-=q*Math.sin(a);}
      re*=2/n; im*=2/n;
      return {k,amp:Math.hypot(re,im),phase:Math.atan2(im,re)};
    }).sort((a,b)=>b.amp-a.amp);
  }
  function detect(y) {
    const a=fit(y,0),b=fit(y,N),q=a[0],r=b[0];
    const def=q.phase-r.phase, phase=Math.abs(Math.atan2(Math.sin(def),Math.cos(def)));
    const stable=q.k===r.k&&Math.min(q.amp,r.amp)>=amplitudeFloor&&
      q.amp>=dominanceFloor*a[1].amp&&r.amp>=dominanceFloor*b[1].amp&&
      phase<=phaseTolerance&&r.amp/q.amp>=.5&&r.amp/q.amp<=2;
    return {stable,bins:[q.k,r.k],peak:[q.amp,r.amp],phase};
  }
  const fixtures=[
    ["weak_tone",true],["tone_with_fading_transient",true],["noise_only",false],
    ["monotone_relaxation",false],["single_window_tone",false],["phase_flip",false],
    ["frequency_jump",false],["brief_packet",false],["below_floor",false],["off_bin_diagnostic",false]
  ];
  const out=[],examples={};
  for(let seed=1;seed<=24;seed++){
    let state=(1664525*seed+1013904223)>>>0;
    const random=()=>{state=(1664525*state+1013904223)>>>0;return state/4294967296;};
    const k=4+(seed%7),p=2*Math.PI*random();
    const noise=Array.from({length:2*N},()=>1.4e-8*(2*random()-1));
    for(const [name,want] of fixtures){
      const y=noise.map((noise,i)=>{
        const t=i/N, a=2*Math.PI*k*t+p, u=6e-8*Math.cos(a);
        const base=noise+4e-8*(t-1)+2e-8;
        if(name==="weak_tone")return base+u;
        if(name==="tone_with_fading_transient")return base+u+6e-8*Math.exp(-4*t);
        if(name==="noise_only")return base;
        if(name==="monotone_relaxation")return base+2e-7*Math.exp(-2*t);
        if(name==="single_window_tone")return base+(i<N?u:0);
        if(name==="phase_flip")return base+(i<N?u:-u);
        if(name==="frequency_jump")return base+(i<N?u:6e-8*Math.cos(a+4*Math.PI*(t-1)));
        if(name==="brief_packet")return base+1e-7*Math.cos(a)*Math.exp(-((t-.58)**2)/.0225);
        if(name==="below_floor")return base+u/3;
        return base+6e-8*Math.cos(a+2*Math.PI*.25*t);
      });
      const d=detect(y), pass=d.stable===want&&(!want||d.bins.every(x=>x===k));
      out.push({seed,name,want,pass,...d});
      if(seed===1&&["weak_tone","phase_flip","brief_packet"].includes(name))examples[name]={y,d,want};
    }
  }
  const summary=Object.fromEntries(fixtures.map(([name,want])=>{
    const f=out.filter(r=>r.name===name);return [name,{want,passed:f.filter(r=>r.pass).length,accepted:f.filter(r=>r.stable).length}];
  }));
  return {pass_all:out.every(r=>r.pass),tests:out.length,summary,failed:out.filter(r=>!r.pass),examples,N,dt,bins,amplitudeFloor,dominanceFloor,phaseTolerance};
})()
```

## Checkpoint 48 — synthetic weak-tone calibration: 240/240 expected classifications (2026-12-19)

The exact checkpoint 47 JavaScript at `4a276818bf626dfb26865263520090ee8888ed15` ran twice in hosted V8. Serialized outputs were identical. Forty-eight implanted grid-aligned tones, including the decaying-transient positives, were accepted and the intended bin was recovered in every case. The other 192 fixtures were rejected, including same-frequency phase inversions, a one-window tone, brief packets, pure drift/noise, and deliberately off-bin real tones. Rejection of the latter is a known narrowness, not a virtue for detecting unknown real frequencies. Synthetic results do not set a simulation measurement floor or false-positive rate for physical Lineum.

**Interpretation and next gate:** This readout can tell a weak continuous synthetic tone from the tested lookalikes. It has not been applied to the three-unit Lineum trace (shorter than one window, unsigned). Use the same signed/complex observation in matched longer boundary/loss/full arms under independent step refinement and a held-out excitation. A side channel of wall-only repeats or colored residuals can contain their own reproducible frequencies; a candidate must beat measured numerical and boundary floors and known carrier artifacts. Predeclare how to handle off-bin tones before inspecting a native spectrum. Nothing about Riemann zeros, prime structure, or a new native frequency is established. No Core changes.

**Exact synthetic receipt** (the example arrays are fixture inputs, not Lineum outputs):
```json
{"pass_all":true,"tests":240,"summary":{"weak_tone":{"want":true,"passed":24,"accepted":24},"tone_with_fading_transient":{"want":true,"passed":24,"accepted":24},"noise_only":{"want":false,"passed":24,"accepted":0},"monotone_relaxation":{"want":false,"passed":24,"accepted":0},"single_window_tone":{"want":false,"passed":24,"accepted":0},"phase_flip":{"want":false,"passed":24,"accepted":0},"frequency_jump":{"want":false,"passed":24,"accepted":0},"brief_packet":{"want":false,"passed":24,"accepted":0},"below_floor":{"want":false,"passed":24,"accepted":0},"off_bin_diagnostic":{"want":false,"passed":24,"accepted":0}},"failed":[],"examples":{"weak_tone":{"y":[-6.075318932313183e-8,-6.42709699212554e-8,-8.871214803509694e-8,-8.249892925639482e-8,-7.028691399277481e-8,-7.19917163858147e-8,-7.938370122028625e-8,-5.13668902923819e-8,-4.942855933555037e-8,-3.029511318491817e-8,-1.0607496578967768e-8,1.103873129877923e-8,7.84923576402455e-9,4.0504261552161545e-8,4.634287978523291e-8,3.747948105181849e-8,5.007400382214976e-8,4.488222371538162e-8,3.157032199518693e-8,2.074291370899358e-8,9.333388064651397e-9,3.7246616820643933e-9,-1.5463918711013848e-8,-1.3671658959843838e-8,-3.113023026550367e-8,-4.9551076512627155e-8,-6.349310114304692e-8,-5.781810594897346e-8,-5.757808014630742e-8,-7.996868687371646e-8,-7.327484463549458e-8,-4.932228438643518e-8,-5.704549593222843e-8,-4.102057156358033e-8,-2.9795800274963144e-8,-3.199899342152464e-10,1.1331203822938414e-8,2.1166505487544804e-8,4.106111156008288e-8,5.236213524849041e-8,3.740929562254995e-8,4.8231490313086804e-8,5.8221665776231434e-8,4.1200288659442384e-8,4.458718769354729e-8,2.67990101896732e-8,2.712414492720612e-8,2.17628666394296e-8,-7.582671000678108e-9,-3.0624848155916904e-8,-1.8106179361741035e-8,-5.026627874198374e-8,-4.312320626055647e-8,-7.244083488938899e-8,-6.583766910772021e-8,-7.513258581826184e-8,-6.30485753633701e-8,-6.196318935147244e-8,-3.2913434179453106e-8,-3.173074822980293e-8,-2.4941047558729302e-8,2.955273628227658e-9,2.295412846566041e-8,4.079481991504479e-8,2.7184457929466747e-8,3.749273604107816e-8,7.130755266003587e-8,6.92270622661415e-8,5.9229769049150083e-8,5.364923590328109e-8,5.440331850214046e-8,5.266777505516081e-8,3.398313032709627e-8,1.3419622629378376e-8,-2.964656706177898e-9,-2.464088206495816e-8,-1.6508503327397467e-8,-3.200037826671363e-8,-4.3672363048427457e-8,-5.076334349918459e-8,-5.386939943114115e-8,-6.591347362038674e-8,-5.0473644125628616e-8,-3.8167280643218566e-8,-1.6359772392212004e-8,-2.02526881157261e-8,6.609234648711704e-9,7.527662015192791e-9,3.9960741526281445e-8,5.4152229012764804e-8,5.1203199305340335e-8,5.980650390673061e-8,6.303352228804895e-8,5.564447564694021e-8,7.192740139014327e-8,6.919912246888279e-8,5.2299488582886425e-8,4.2982214370929925e-8,3.963451028501491e-8,9.944277764880883e-9,-1.22850585067249e-8,-1.6289228949604863e-8,-1.998699065855783e-8,-4.642371783428717e-8,-4.7818112418346047e-8,-5.416370643024533e-8,-5.3909272602656045e-8,-3.6108236585293107e-8,-3.726365793226278e-8,-2.4578301478600423e-8,-1.361203999126207e-8,1.1550442160209813e-8,1.2257197159398328e-8,2.2123998467491208e-8,5.562335911909774e-8,6.074669928858982e-8,6.847835239669132e-8,7.090789125134736e-8,7.917336436699328e-8,6.612883377479111e-8,8.602322370863192e-8,7.63448927487317e-8,4.4105563389090614e-8,3.744822680498791e-8,3.4311213752423424e-8,4.77309115045497e-9,5.773914650968754e-9,-9.98130634364811e-9,-2.2162222740833516e-8,-3.1620569878721403e-8,-4.958134933762521e-8,-3.379702031035753e-8,-2.5298511268508802e-8,-2.6947107435199745e-8,-2.5670178905260998e-8,-6.635472755646256e-9,-6.6532246197071866e-9,1.5722775718699507e-8,3.991979793759573e-8,3.594391401800981e-8,6.311496316480412e-8,6.940604442245422e-8,7.847505368106875e-8,7.223344726409116e-8,7.168348694497539e-8,8.5777245034771e-8,8.893197854177958e-8,6.010613094360514e-8,4.850082979038244e-8,6.166318390172225e-8,2.7233757351570146e-8,1.5576413545153703e-8,7.56150287741842e-10,-7.960685472778768e-9,-9.847497605487511e-9,-2.9589749706793605e-8,-3.690406569718781e-8,-4.206776612500582e-8,-2.3165597070225137e-8,-1.80187042215259e-8,-1.3271500175125439e-8,-2.732979748585582e-9,7.970053964500394e-9,1.2207953557720518e-8,4.647211814388398e-8,4.35765776949958e-8,7.850221871397534e-8,8.324746819049928e-8,9.022459310694784e-8,9.12767077079156e-8,9.870579317853706e-8,8.336461139332147e-8,8.98857977847568e-8,7.17610805355517e-8,6.126661850565925e-8,5.459604122572585e-8,4.434558348445206e-8,3.1172013373433444e-8,2.2830962414344022e-8,5.6485589760261766e-9,-1.7870635750645847e-8,-9.512825975395041e-9,-3.380010351876911e-8,-1.827063697049117e-8,-3.164273985406981e-8,-2.361207138291322e-8,-1.027681806865146e-8,1.77010839645255e-8,1.9542216768319883e-8,4.450925529002394e-8,6.427973040104721e-8,6.635631939147754e-8,9.01004672363742e-8,8.788431650353398e-8,1.0077682181649184e-7,8.846971217897568e-8,1.0307592934177551e-7,9.1610318242568e-8,8.898411986990008e-8,6.906444527744327e-8,5.348487495504911e-8,4.2896465390418187e-8,5.073216295686997e-8,2.2108752558569236e-8,1.5063223829241697e-8,1.1450264297511023e-9,-1.291998041235727e-8,-1.305603866386505e-8,-2.288389208706154e-9,-2.48729750060755e-8,-1.4517657745051555e-8,8.062849433189635e-9,1.0905661276878202e-8,2.3725354367603606e-8,4.5773799139030144e-8,6.423590908073685e-8,6.69075163666361e-8,8.654337078503514e-8,8.446168736438417e-8,1.0464298392820722e-7,9.694127086802787e-8,1.2284956509682272e-7,1.034439670706471e-7,9.668846313183906e-8,8.706649581459881e-8,7.16945803558465e-8,6.262555373346315e-8,5.2540305973613776e-8,5.3569082132580086e-8,3.515841039651794e-8,5.895614298069291e-9,1.2591711543268723e-8,1.7665637281612515e-9,-5.100941427994682e-9,-1.0993901303866066e-8,4.302881802882772e-9,-4.2857933519392445e-10,1.262348444345e-8,1.7099861077425124e-8,3.46767991195527e-8,5.5574947494137944e-8,7.249993104176307e-8,7.879154947916695e-8,1.0080579359839658e-7,1.0843438359996134e-7,1.1574651417901305e-7,1.2400203713367872e-7,1.2466580093310868e-7,1.2728242225504155e-7,1.1580535519971289e-7,1.1036678277137675e-7,8.164052652861316e-8,7.400868096033212e-8,5.137733526342392e-8,3.520605345159027e-8,2.8855797380831266e-8],"d":{"stable":true,"bins":[5,5],"peak":[6.022768921463452e-8,5.92174644136484e-8],"phase":0.022440123006943757},"want":true},"phase_flip":{"y":[-6.075318932313183e-8,-6.42709699212554e-8,-8.871214803509694e-8,-8.249892925639482e-8,-7.028691399277481e-8,-7.19917163858147e-8,-7.938370122028625e-8,-5.13668902923819e-8,-4.942855933555037e-8,-3.029511318491817e-8,-1.0607496578967768e-8,1.103873129877923e-8,7.84923576402455e-9,4.0504261552161545e-8,4.634287978523291e-8,3.747948105181849e-8,5.007400382214976e-8,4.488222371538162e-8,3.157032199518693e-8,2.074291370899358e-8,9.333388064651397e-9,3.7246616820643933e-9,-1.5463918711013848e-8,-1.3671658959843838e-8,-3.113023026550367e-8,-4.9551076512627155e-8,-6.349310114304692e-8,-5.781810594897346e-8,-5.757808014630742e-8,-7.996868687371646e-8,-7.327484463549458e-8,-4.932228438643518e-8,-5.704549593222843e-8,-4.102057156358033e-8,-2.9795800274963144e-8,-3.199899342152464e-10,1.1331203822938414e-8,2.1166505487544804e-8,4.106111156008288e-8,5.236213524849041e-8,3.740929562254995e-8,4.8231490313086804e-8,5.8221665776231434e-8,4.1200288659442384e-8,4.458718769354729e-8,2.67990101896732e-8,2.712414492720612e-8,2.17628666394296e-8,-7.582671000678108e-9,-3.0624848155916904e-8,-1.8106179361741035e-8,-5.026627874198374e-8,-4.312320626055647e-8,-7.244083488938899e-8,-6.583766910772021e-8,-7.513258581826184e-8,-6.30485753633701e-8,-6.196318935147244e-8,-3.2913434179453106e-8,-3.173074822980293e-8,-2.4941047558729302e-8,2.955273628227658e-9,2.295412846566041e-8,4.079481991504479e-8,2.7184457929466747e-8,3.749273604107816e-8,7.130755266003587e-8,6.92270622661415e-8,5.9229769049150083e-8,5.364923590328109e-8,5.440331850214046e-8,5.266777505516081e-8,3.398313032709627e-8,1.3419622629378376e-8,-2.964656706177898e-9,-2.464088206495816e-8,-1.6508503327397467e-8,-3.200037826671363e-8,-4.3672363048427457e-8,-5.076334349918459e-8,-5.386939943114115e-8,-6.591347362038674e-8,-5.0473644125628616e-8,-3.8167280643218566e-8,-1.6359772392212004e-8,-2.02526881157261e-8,6.609234648711704e-9,7.527662015192791e-9,3.9960741526281445e-8,5.4152229012764804e-8,5.1203199305340335e-8,5.980650390673061e-8,6.303352228804895e-8,5.564447564694021e-8,7.192740139014327e-8,6.919912246888279e-8,5.2299488582886425e-8,4.2982214370929925e-8,3.963451028501491e-8,9.944277764880883e-9,-1.22850585067249e-8,-1.6289228949604863e-8,-1.998699065855783e-8,-4.642371783428717e-8,-4.7818112418346047e-8,-5.416370643024533e-8,-5.3909272602656045e-8,-3.6108236585293107e-8,-3.726365793226278e-8,-2.4578301478600423e-8,-1.361203999126207e-8,1.1550442160209813e-8,1.2257197159398328e-8,2.2123998467491208e-8,5.562335911909774e-8,6.074669928858982e-8,6.847835239669132e-8,7.090789125134736e-8,7.917336436699328e-8,6.612883377479111e-8,8.602322370863192e-8,7.63448927487317e-8,4.4105563389090614e-8,3.744822680498791e-8,3.4311213752423424e-8,4.77309115045497e-9,5.773914650968754e-9,-9.98130634364811e-9,5.958170971426821e-8,6.901983272982555e-8,6.39233899360177e-8,8.576886604335936e-8,9.316204261587299e-8,8.330788528825654e-8,6.977084473533674e-8,6.827108605741516e-8,4.3229157975545246e-8,3.759115710804302e-8,3.246344215122473e-8,-3.902636667685766e-10,8.0743124457456e-11,-1.6550104812524308e-8,-2.5251028602950902e-8,-4.30454866747866e-8,-4.823876828232599e-8,-3.160049207446161e-8,-1.8865913081336088e-8,-3.1650779752963615e-8,-2.171542073100691e-8,1.719617962252098e-8,1.1181240099437224e-8,2.8900530970327888e-8,4.265828818718153e-8,6.000796377829441e-8,8.01137925169913e-8,7.697212703514474e-8,7.987134585782352e-8,7.79219547590885e-8,9.284655001408661e-8,8.706239173834931e-8,7.458024714259013e-8,6.262380538340784e-8,4.691455501949314e-8,2.2405934752548005e-8,2.7312338045837848e-8,-3.792574498711621e-9,5.7628826815720545e-9,-1.050223819189581e-8,-1.891636119811983e-8,-2.6713859268475452e-8,-2.106232761488217e-8,-3.100246224227935e-8,-1.2225352947693262e-8,-1.1973860849118025e-8,9.267489830230262e-10,2.1267864109119332e-8,4.0026706176866e-8,5.612129855589678e-8,7.555301246563607e-8,8.298334635804414e-8,7.944163563748642e-8,1.0194427577426214e-7,8.512136926840243e-8,1.0098735183881319e-7,8.080374003505933e-8,7.528313941611672e-8,6.913959257486274e-8,7.287867384697612e-8,4.717377944866272e-8,4.293862415664647e-8,3.36010451474705e-8,8.408383519079864e-9,8.35653478127284e-9,-1.2756086105013152e-8,-1.2727917457151176e-8,-3.109617417474124e-8,-1.5384624542606217e-8,-1.864467448088847e-8,-6.456903770697446e-9,-5.842113535618525e-9,3.602492359796216e-9,2.102808400107502e-8,5.818851874324047e-8,5.844293024334796e-8,7.809744386958867e-8,8.71011756647293e-8,9.080610187166256e-8,1.0222289527501258e-7,1.1763386601859523e-7,9.250476210315705e-8,9.328023387806433e-8,9.981976012975872e-8,8.112191179826727e-8,6.819235864680535e-8,6.182631639116271e-8,5.091179165556231e-8,2.500537846719688e-8,1.8574721533961662e-8,-5.499602758094304e-9,-1.9188928137309048e-9,-1.9834140686983533e-8,2.8598442127283976e-9,-1.2568180013664575e-8,-8.392632828035973e-9,-7.85251503117097e-10,6.337795223853382e-9,2.3681052678470743e-8,4.234232477878579e-8,7.272886223062655e-8,8.252756259022491e-8,7.863495033047217e-8,1.0634141792566404e-7,1.1090751803322872e-7,1.1288962554839642e-7,1.0877421948955314e-7,1.1866995543848373e-7,1.0168257139725594e-7,9.635842582812008e-8,7.743973060006177e-8,6.800497623615887e-8,5.98938248017245e-8,4.755064585930024e-8,2.60694994278746e-8,2.3471006216379007e-8,1.1122112211828873e-8,4.289412429355712e-9,5.0805643465072665e-9,5.407812123804358e-9,1.483594236591224e-8,1.6910144400682666e-8,3.095037212786281e-8,2.6462936646162094e-8,4.6377118279988796e-8,5.2947966396800884e-8,6.588473870516566e-8,8.680373325322925e-8],"d":{"stable":false,"bins":[5,5],"peak":[6.022768921463452e-8,5.888756630712851e-8],"phase":3.081437699879182},"want":false},"brief_packet":{"y":[-1.9881244977692434e-8,-1.3950808810140027e-8,-3.195984566242118e-8,-2.271609065037576e-8,-1.1056789124432715e-8,-1.6864426657389164e-8,-3.166344911808692e-8,-1.3913905257411945e-8,-2.4487649601111067e-8,-1.936109882657864e-8,-1.433558904576048e-8,-7.1277692896432275e-9,-2.366643991057583e-8,-2.471078891939564e-9,-5.51557410514143e-9,-2.015293616575846e-8,-9.877037610484468e-9,-1.3793140927301434e-8,-2.2311751495496945e-8,-2.5116108729296366e-8,-2.5754724067300215e-8,-1.8491876103535148e-8,-2.3482024504931275e-8,-7.018560360744998e-9,-1.0216269076342742e-8,-1.564558968943496e-8,-1.8648388378078543e-8,-4.745786524900287e-9,5.150261307101482e-10,-2.036179554805145e-8,-1.574693070687203e-8,2.669160187888396e-9,-1.3698496035510715e-8,-8.8822761188043e-9,-1.0724988085998446e-8,4.64858725884738e-9,2.0536412858669835e-9,-1.600782660746951e-9,6.4107216633876495e-9,8.177312837091816e-9,-1.3379983604195539e-8,-5.8548603983849236e-9,4.289057808447267e-9,-9.232242439024767e-9,6.530909546985391e-10,-8.206044135881798e-9,2.7337312401143283e-9,8.809513486910105e-9,-9.186174626982357e-9,-2.184303989615023e-8,-6.697048899920979e-10,-2.648924203914466e-8,-1.5664235272078467e-8,-4.402982874541042e-8,-3.899526481932057e-8,-5.191188359565955e-8,-4.482798250009586e-8,-4.931510815047644e-8,-2.5566081661809382e-8,-2.8630273337154308e-8,-2.4409364387158677e-8,2.98349072932973e-9,2.46424668612219e-8,4.609909092006064e-8,3.756812782225804e-8,5.3701051159545285e-8,9.323125019722489e-8,9.587579021547782e-8,8.882141240617665e-8,8.380606971100807e-8,8.243137812044468e-8,7.58841312073894e-8,5.0048628791041635e-8,2.0633230417945876e-8,-5.449137831154454e-9,-3.670487022959462e-8,-3.7080373803388054e-8,-5.918744700351596e-8,-7.49955119580302e-8,-8.346298609215288e-8,-8.524217920106236e-8,-9.363543601879791e-8,-7.286805367667707e-8,-5.43833108615854e-8,-2.64407259498106e-8,-2.508737063001364e-8,5.44299387752957e-9,8.004677970447412e-9,3.990246379248136e-8,5.153465515499554e-8,4.4439940518857205e-8,4.7972783230955096e-8,4.600547503260969e-8,3.413939255807191e-8,4.744290472227235e-8,4.386108521741131e-8,2.8638400985583337e-8,2.3664648330084753e-8,2.717977903260168e-8,6.456267745409202e-9,-5.344227140688348e-9,1.7371201037545525e-9,8.888497300013767e-9,-7.834742775134634e-9,-1.4779038488265351e-9,-2.71891033589709e-9,-4.938699514784324e-10,1.5890130376010244e-8,9.926752846788968e-9,1.4657215870851311e-8,1.4991517840183698e-8,2.750386114937399e-8,1.4341398188785165e-8,1.0002518037407705e-8,2.9865454467944016e-8,2.2790398036397246e-8,2.05375394405212e-8,1.5830772579230214e-8,2.0262286052475804e-8,6.933384665930692e-9,3.011976378299228e-8,2.7116105318715787e-8,4.533334625200569e-9,9.932143912689457e-9,2.0523305351696784e-8,5.557200490279149e-9,2.1095416539951133e-8,1.896728232340802e-8,1.8682926773826532e-8,1.8675034826699926e-8,7.150465503392194e-9,2.5969966032054982e-8,3.39201779723661e-8,2.8172526625248012e-8,2.204539824417894e-8,3.081501373127728e-8,1.8286632710979857e-8,2.6656549239012862e-8,3.6191720963768786e-8,1.7777172195127168e-8,3.159827566673173e-8,2.6428371992211595e-8,2.66123494859216e-8,1.4594238871295656e-8,1.1722544066173961e-8,2.7088499986218047e-8,3.503310978687064e-8,1.4227719913278697e-8,1.339272732069404e-8,3.942969140912538e-8,1.920750104060623e-8,2.2238470987219783e-8,2.170721660998001e-8,2.6023636365250158e-8,3.51331450557542e-8,2.369118682489269e-8,2.1483638783337505e-8,1.792709346412751e-8,3.484047594701753e-8,3.452184345740556e-8,3.065437332527525e-8,2.994541274358564e-8,2.7442304464596178e-8,1.730694415068928e-8,3.6892228100006464e-8,1.9892001605937996e-8,4.213255070507018e-8,3.6372615005002475e-8,3.5654115958415394e-8,3.228142422231409e-8,3.882173278339787e-8,2.61810745764106e-8,3.883022241900035e-8,2.989360984344231e-8,3.1096683744435954e-8,3.793195266745299e-8,4.218614483066131e-8,4.3646655964657567e-8,4.9191987439980935e-8,4.4315952667027576e-8,3.07854999434149e-8,4.621572489943009e-8,2.5660632874814588e-8,4.1358357434159856e-8,2.458050009049415e-8,2.5835534016601453e-8,2.9431387253105513e-8,4.5289878905750765e-8,3.335799810849129e-8,4.3723939723335206e-8,4.894038777425886e-8,3.7382351455278707e-8,4.9228501008823516e-8,3.7564115199260416e-8,4.4024452179670335e-8,2.8686769002117218e-8,4.384565239958465e-8,3.648282188083977e-8,4.1263608049601315e-8,3.1611165870912375e-8,2.8543683657422662e-8,3.19622746957466e-8,5.446034085005522e-8,4.02758414009586e-8,4.658033384941519e-8,4.41231010472402e-8,3.894306072965264e-8,4.458342830557377e-8,5.7672738404944534e-8,3.381589354854077e-8,3.9381288066506386e-8,5.3941304781474176e-8,4.601378653757274e-8,4.5958856507204476e-8,5.3800057765096426e-8,5.757385036814958e-8,4.595644741691649e-8,5.25590461594984e-8,3.9481042303144934e-8,5.136204555723816e-8,3.855356509052217e-8,6.285470465477555e-8,4.543789352849126e-8,4.4147915151901544e-8,4.314062215574086e-8,3.901618778984994e-8,4.315330320596695e-8,4.744131537619978e-8,6.314897218160332e-8,5.884298649337143e-8,4.2265282314270736e-8,5.946656473446638e-8,5.6337040880694986e-8,5.389434206020087e-8,4.889015909284354e-8,6.148641862068325e-8,5.062699603103101e-8,5.449095513578504e-8,4.726979583874345e-8,5.134088767785579e-8,5.7734386147931224e-8,6.002528845053166e-8,5.243052445352078e-8,6.213839990738779e-8,5.977824790589511e-8,6.001796330418438e-8,6.4541300740093e-8,6.503680652845651e-8,7.10591823104769e-8,6.635774980019778e-8,7.065857744961978e-8,5.405173158738763e-8,6.019289962016046e-8,5.21626508301124e-8,5.0545396078377964e-8,5.7829765317030255e-8],"d":{"stable":false,"bins":[5,7],"peak":[2.782383282581734e-8,2.798686925913537e-9],"phase":0.5604567901504867},"want":false}},"N":128,"dt":0.03125,"bins":[3,4,5,6,7,8,9,10,11,12],"amplitudeFloor":4e-8,"dominanceFloor":3,"phaseTolerance":0.45}
```


## Checkpoint 49 — preregistration: time-step sensitivity of the signed weak feedback (2026-12-19)

**Question:** Is the signed local full-minus-loss signal sufficiently stable under temporal refinement even before any longer tone measurement? This is a physical/numerical diagnostic only: no spectral search, arithmetic signals, zeta data, or model fitting are inputs or outputs. No live solver or web changes. The stock boundary replacement and parameters are held as in checkpoint 46. The chosen n=32/64 and excitations x=0.47/0.40 intentionally revisit that checkpoint; they are not holdouts. Only vary dt=1/64,1/128,1/256; observe the same physical time 0..3 at all 49 times j/16. Read the actual signed complex field at both x=3/8 and 5/8 (row zero, uniform-y excitation). At each probe compute full minus loss divided by 0.05 (initial field RMS), and its max magnitude over the observation interval. Save wall-only signed observations in the same normalization as a separate comparator. Different step sizes reapply the hard boundary at different cadences; this study measures actual time-step sensitivity of that solver configuration, not a pure floating-point error or a continuum error bound. No frequencies are inspected.

**Registered integrity:** finite with no cap/fold/reset at every step, exact full/loss match and positive generated phi at step one, wall-only final phi zero, exact zero on both x walls after every noninitial step. Execute twice in fresh deterministic CPU processes against the same immutable stock math blob. Require identical receipts. For each of eight cells (two grids × two excitations × two probes) measure S=max of the finest signed-contrast magnitude, E_coarse=max coarse-minus-mid difference of signed contrasts, E_fine=max mid-minus-fine difference. Pass cell only if S>2e-8, E_fine≤S/4 and E_fine≤0.75 E_coarse; these are screening thresholds, not a confidence interval. All eight and all integrity gates are needed only to make a later longer physical tone screen eligible, not to infer any tone. If the screen fails, isolate cutoffs/projection cadence before measuring tones. No retuning within this run. Keep both receipts' hash and all decision metrics in this report.

Exact isolated harness (argument: stock math source bytes at the pinned blob; no files outside scratch):

```python
import hashlib, json, os, sys, types
from pathlib import Path
import numpy as np
import torch

os.environ["LINEUM_DEVICE"]="torch-cpu"
torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
assert sys.version.split()[0]=="3.12.16" and np.__version__=="2.3.5" and torch.__version__=="2.9.1+cpu"
data=Path(sys.argv[1]).read_bytes()
blob=hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
assert blob=="bb877021810691223a0eb960a45493a2e351112a"
src=data.decode()
key="        # --- HARD PADDING WALL & PML Absorbing Boundary"
stop="        amp_post = torch.abs(psi)"
start=src.index(key); end=src.index(stop,start)
assert src.count(key)==1 and "pml_depth = 6" in src[start:end]
replacement="""        ix = torch.arange(size, device=device)
        wall = 31 * size // 32
        width = 6 * size // 32
        d = torch.minimum(ix, wall-ix)
        psi = psi * torch.exp(-20.0 * (d < width).to(phi.dtype)[None, :] * cfg.dt)
        psi[:, d <= 0] = 0.0

"""
m=types.ModuleType("lineum_coupling_screen")
sys.modules[m.__name__]=m
exec(compile(src[:start]+replacement+src[end:],m.__name__,"exec"),m.__dict__)
assert m.ExecutionPolicy.uses_pytorch() and str(m.ExecutionPolicy.get_device())=="cpu"
DT=1/64
D=.01
T=3
def packet(n,center):
    x=np.arange(n)/n
    k=np.arange(1,10)
    amps=np.exp(-.5*((k-5)/2.)**2)
    a=np.sum(amps[:,None]*np.exp(2j*np.pi*k[:,None]*(x[None,:]-center)),axis=0)
    a*=.05/np.sqrt(np.mean(np.abs(a)**2))
    return np.broadcast_to(a[None,:],(n,n)).copy()
def rms(z):
    return float(np.sqrt(np.mean(np.abs(z)**2)))
def run(n,center,den):
    dt=1/den
    a=packet(n,center)
    z=np.zeros((n,n))
    ix=np.array([3*n//8,5*n//8])
    names=("boundary","loss","full")
    cfg={name:m.CoreConfig(dt=dt,psi_diffusion=D*n*n,phi_diffusion=.05*(n/32)**2,
        drift_strength=(-.004 if name!="boundary" else 0.)*(n/32),reaction_strength=0.,
        phi_diffusion_scales_with_dt=True,mode_coupling_strength=.001,use_mode_coupling=(name!="boundary"),
        use_mu=False,disable_quantum_noise=True,disable_pml=True,wave_lpf_enabled=False,
        physics_mode_psi="wave_baseline",stencil_type="ISOTROPIC") for name in names}
    states={name:dict(psi=a.copy(),phi=z.copy(),kappa=np.ones((n,n)),mu=z.copy()) for name in names}
    guard=False; first=False; wallzero=True; samples=[]
    for j in range(3*den+1):
        if j:
            for name in names:
                s=states[name]
                if name=="loss": s=dict(s,phi=z.copy())
                res=m.step_core(s,cfg[name])
                t=res["telemetry"]
                guard=bool(guard or t["cap_triggers"] or t["fold_triggers"] or t["is_nan"] or not np.isfinite(res["psi"]).all() or not np.isfinite(res["phi"]).all())
                wallzero=bool(wallzero and np.all(res["psi"][:,[0,31*n//32]]==0))
                states[name]=res
            if j==1:
                first=bool(np.array_equal(states["loss"]["psi"],states["full"]["psi"]) and np.array_equal(states["loss"]["phi"],states["full"]["phi"]) and np.max(states["full"]["phi"])>0)
        if j%(den//16)==0:
            b,l,c=(states[name]["psi"][0,ix] for name in names)
            trace=(c-l)/.05
            samples.append(dict(t=j/den,b=[[float(v.real),float(v.imag)] for v in b/.05],d=[[float(v.real),float(v.imag)] for v in trace]))
    return dict(samples=samples,valid=bool(first and wallzero and not guard and np.all(states["boundary"]["phi"]==0)))
def traces(row,k):
    v=np.array([x[k] for x in row["samples"]])
    return v[:,:,0]+1j*v[:,:,1]
cases=[]
for n in (32,64):
    for center in (.47,.40):
        r=[run(n,center,den) for den in (64,128,256)]
        d=[traces(row,"d") for row in r]
        b=[traces(row,"b") for row in r]
        summary=[]
        for i in range(2):
            def peak(z): return float(np.max(np.abs(z[:,i])))
            a=peak(d[2]); e0=peak(d[0]-d[1]); e1=peak(d[1]-d[2])
            passed=bool(a>2e-8 and e1<=.25*a and e1<=.75*e0)
            summary.append(dict(x=(.375,.625)[i],signal=a,coarse_delta=e0,fine_delta=e1,ratio=e1/a if a>0 else None,wall_fine_delta=peak(b[1]-b[2]),passed=passed))
        cases.append(dict(n=n,center=center,runs=r,summary=summary))
valid=all(row["valid"] for c in cases for row in c["runs"])
passed=sum(int(s["passed"]) for c in cases for s in c["summary"])
print(json.dumps(dict(valid=valid,passed=passed,eligible=bool(valid and passed==8),cases=cases,denominators=[64,128,256],blob=blob,env=dict(python=sys.version.split()[0],numpy=np.__version__,torch=torch.__version__)),sort_keys=True,allow_nan=False))
raise SystemExit(0 if valid else 1)
```


## Checkpoint 50 — time-step sensitivity: 8/8 pass on the signed feedback contrast (2026-12-19)

**Outcome:** Two fresh deterministic runs gave byte-identical receipts; integrity passed in all 12 grid/excitation/step combinations. All eight local probe contrasts passed the frozen screen. Peak signed feedback at the finest step was 1.6006e-7 to 2.4944e-7 relative to initial RMS. Halving from 1/128 to 1/256 changed the signed history by 7.486e-10 to 1.408e-9, or 0.374% to 0.846% of that contrast, at the same physical sample times. The wall-only signed history, by contrast, changed by 0.001376 to 0.002588 in initial-RMS units; the paired subtraction is essential. This is measured temporal robustness of the paired result in the stated isolated wall setup, not an absolute error bound, spatial convergence test, or evidence of a stable frequency. No frequencies were fitted, no new seed/position was tested, and no arithmetic/Riemann comparison occurred.

**Continuity / next gate:** The contrast is larger than the tested temporal change. Longer phase-sensitive physical measurements may be designed, not inferred from these three units. Before executing such a study, freeze longer windows and signed projections, independent nulls including boundary-cadence variation, an untested excitation, and separate spatial sensitivity; address the known off-bin limitation or restrict interpretation to registered bins. Treat a short transient and a wall-dependent echo as separate from a persistent native mode. No continuity with any arithmetic hypothesis was established.

**Receipt:** command `PYTHONPATH=<locked-deps> PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -B screen.py stock.py` in two fresh processes. Exact harness SHA-256 `711ce21ddb5959801744784128467fac29fb1c93af6fd0ac05caa58306d6a2d0`; both stdout receipts SHA-256 `a2d85e3f2a86a4d34faeb329f0b46c59db0bcafbe0df4e75e73623c4248d5027`. Each receipt contains 49 matched signed complex samples per run; regenerate from the frozen harness. Decision values retained exactly below.

```json
{"meta":{"blob":"bb877021810691223a0eb960a45493a2e351112a","denominators":[64,128,256],"eligible":true,"env":{"numpy":"2.3.5","python":"3.12.16","torch":"2.9.1+cpu"},"passed":8,"valid":true},"rows":[{"center":0.47,"n":32,"summary":[{"coarse_delta":2.916413237604935e-9,"fine_delta":1.1244577717433432e-9,"passed":true,"ratio":0.0062769623110615095,"signal":1.7914043704894953e-7,"wall_fine_delta":0.0013762782330165634,"x":0.375},{"coarse_delta":2.9662854295327313e-9,"fine_delta":1.0291789127592587e-9,"passed":true,"ratio":0.004503426826950558,"signal":2.2853239373185396e-7,"wall_fine_delta":0.0013769419082298843,"x":0.625}]},{"center":0.4,"n":32,"summary":[{"coarse_delta":3.1662016026793242e-9,"fine_delta":1.1035661881796227e-9,"passed":true,"ratio":0.00442423942865967,"signal":2.494363621079951e-7,"wall_fine_delta":0.0014252166222828773,"x":0.375},{"coarse_delta":2.0980567738269064e-9,"fine_delta":7.485794560250612e-10,"passed":true,"ratio":0.0037385043425080264,"signal":2.0023501043277283e-7,"wall_fine_delta":0.0014182499685794511,"x":0.625}]},{"center":0.47,"n":64,"summary":[{"coarse_delta":7.006982915444176e-9,"fine_delta":1.3544798499128309e-9,"passed":true,"ratio":0.008462398789098087,"signal":1.6005861738137135e-7,"wall_fine_delta":0.002550941795811657,"x":0.375},{"coarse_delta":5.6843343074752805e-9,"fine_delta":1.2952643749283712e-9,"passed":true,"ratio":0.006335790291711485,"signal":2.0443611850961088e-7,"wall_fine_delta":0.002540690959154917,"x":0.625}]},{"center":0.4,"n":64,"summary":[{"coarse_delta":7.76758810583077e-9,"fine_delta":1.35439112670928e-9,"passed":true,"ratio":0.00600007192684067,"signal":2.2572914845413076e-7,"wall_fine_delta":0.002587969448442135,"x":0.375},{"coarse_delta":5.462670528555936e-9,"fine_delta":1.4082796188734743e-9,"passed":true,"ratio":0.0063221938768527304,"signal":2.2275172927384727e-7,"wall_fine_delta":0.0024627531229301195,"x":0.625}]}]}
```
