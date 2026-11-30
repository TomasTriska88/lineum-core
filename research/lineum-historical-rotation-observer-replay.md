# Historical rotation-observer replay and evidence recovery

**Status:** recovered exploratory numerical checkpoint; exact replay of retained arrays, no new physical claim.  
**Version:** 0.1.0  
**Evidence cutoff:** 2026-11-29  
**Repository:** TomasTriska88/lineum-core; target branch: develop.  
**Run ID:** historical-rotation-observer-recovery-20261129-seed23  
**Scope:** standalone archival recovery of the August 2025 observer comparison, not a member of the continuous-source cosmology programme. No current Core equation, canonical audit, whitepaper, production state, or private counterpart was changed.  
**Evidence level:** reproduced archived numerical observer arrays in the recorded environment. No claim of robust physical channels, localized particles, or stability.

## 1. Decision and chronology

The historical ribbon-like structures must not be interpreted as physical currents solely because they look coherent or move over time. Two observers of one shared trajectory can highlight different quantities. A display interpolation change and an observer change must be distinguished.

Historical source and changes:
- Pre-optimization implementation: commit [5484b3b](https://github.com/TomasTriska88/lineum-core/blob/5484b3b28de5bd0d500a6a2cf7007c7eb894d614/lineum.py), source blob 90255c6191794778c722cf9759160c770bf7f01e.
- [ebaf5df](https://github.com/TomasTriska88/lineum-core/commit/ebaf5df8e82ea1b2d26c71892e801a988dcd1f06), 2025-08-19 13:50:54 UTC: replace Matplotlib imshow animation with direct colormap/Pillow export, default nearest-neighbour scaling.
- [29b3327](https://github.com/TomasTriska88/lineum-core/commit/29b3327a6ab9155ccede934b4320145121ed2398), 2025-08-19 14:07:33 UTC: change phase-gradient/curl observer to wrapped central differences and periodic indexing.
- [6bcd755](https://github.com/TomasTriska88/lineum-core/commit/6bcd7553d38922a2366855ad6463182700604ee0), 2025-08-19 14:40:35 UTC: restore old curl calculation while retaining direct single-field GIF export. This also modifies composite export and image size.
- Subsequent exploratory comparison in chat produced a four-panel GIF and an NPZ with sampled old/new observer values from a single historical trajectory. The original standalone runner was not preserved in Git; the exact original GIF renderer and exact original 2025 animation were not recovered. The generated illustrative images preceding that numerical comparison are not evidence.
- This checkpoint recovers the retained numerical archive using the historical source and a newly transcribed executable replay. It is a recovery, not a new preregistered mechanism experiment.

## 2. Source, scope and protocol

Historical spec6_false configuration, seed 23, size 128 x 128, 1000 updates, constant kappa=0.5, low-noise false, exhale true, noise 0.005. The exact executable expression order and parameters are in the companion `scripts/research/historical_rotation_observer_replay.py`. Preserve the legacy real/complex dtypes, RandomState draw order, gradient edge conventions, and post-observation Phi injection at each detected amplitude maximum (0.2 into its clipped 3 x 3 neighborhood). This injection is part of the old trajectory, not a new physical law. Phi maxima are sampled before the injection. No present Core import or new physical calibration.

Both observers use the same post-evolution Psi phase at each sample. Old: np.gradient returns array-axis derivatives in axis order, but the historical variable names and derivative usage yield a difference of directional second derivatives of the wrapped angle, multiplied by kappa. The discontinuity at the chosen angle branch cut can give false strong signals. New: wrapped central phase differences in explicit spatial axes, then central curl and kappa. This is not identical to a phase-safe plaquette winding detector; neither map by itself demonstrates transport. Both observers are readouts here, not separate dynamical updates.

Sample steps: odd 1..49, then 50,60,...,1000 (121 frames). All arrays are C-order little-endian for hashing. Steps: int64 (121,); old and new: float64 (121,128,128); maxima: float64 (121,3) columns step, max abs(Psi), max abs(Phi), before Phi injection. Reproduction command: `python -u scripts/research/historical_rotation_observer_replay.py`. Recorded environment: CPython 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Linux x86_64 glibc 2.41. Exact hashes may be environment-sensitive; differences must be investigated, not silently accepted.

## 3. Recovered receipt

Retained exploratory NPZ: 16,628,099 bytes; SHA-256 db723fe63335f9705787214efc7b9d75c55e5bd9523fc6bcb6a92cf7ad1cf36b; ZIP CRC checks passed; all four numeric arrays finite. This container hash identifies the recovered archive, not an original 2025 artifact or a published binary. All decision-relevant arrays can be regenerated directly by the companion. The retained visual GIF hash was d6699c2c0d341ad04164923a5698d024c9d96a5a2adada7af3cbe3756667db2b (16,879,627 bytes), not a claim that its exact rendering was reproduced.

| Array | SHA-256 of C-order little-endian array bytes |
|---|---|
| steps | 746fe3acf26d52e4ff309aaa2b8daf9e2294cd8754396a7b817733963df192fc |
| old | 91cd3da41c8eb75c7e8305a67da0d152abb3a958300aabc0e1e1feecf307b878 |
| new | 7ccb5c0febfc8c67e5d37f8468a8c5dde680bd518d41d8c1423cb45abcfeb38f |
| maxima | 0bc4758a0c0ed0eec64a59ac9061418208d0b1325cf19e1e395a739cb4714db8 |

Independent check against retained data: direct per-frame comparisons returned exact equality for 121/121 old frames and 121/121 new frames (1,982,464 values per observer); maximum absolute observer error 0; maximum relative amplitude error 0; maximum absolute Phi-max error 0. A standalone replay subsequently regenerated the four arrays without reading the archive and matched all four stored byte hashes; exit 0. Companion source SHA-256 a6cc5a8a1e83444c8256ccd5bd6dae6071717f25624ff33ebc3e3d0ac89730da; Git blob 8ec8114420ca4ca67e43e0fc667ec01d1b781dc0. This independent transcription/archival comparison checks reproduction, not independent validation of physical interpretation.

Observed final max abs(Psi) = 1.4959404501812877e141, max abs(Phi) = 2879.079280901581. Finite floating-point numbers are not evidence of bounded physical dynamics. This trajectory exhibits runaway amplification; apparent visual persistence is not proof of stability.

## 4. Prior negative evidence and limits

The distinct July 2025 migration audit [Historical Vortex Migration Provenance Audit](foundations/lineum-historical-vortex-migration-provenance-audit.md), v1.0.0, blob 3931c7c01b0764a794d46adf21b00866b186e399, already demonstrated the wrapped-angle false signal on a nonsingular plane phase: 847 historical curl cells above its 0.1 threshold versus zero winding cells above 0.5. Do not duplicate that known-answer test merely to reproduce the conclusion. Its eight unbounded historical runs are distinct from this seed-23 recovery.

The old readout cannot be promoted to a flow map. The new readout cannot be promoted to a definitive map of vortex identities without an independent winding/identity observer. Neither observer array nor its visual coherence establishes spontaneous channels, conservation, gravity, emergent spatial dimensionality, or biological information processing. The old retained archive omitted the underlying Psi snapshots. The recovered deterministic runner can regenerate them, but the present recovery did not test signal transmission, frozen-field phase-rotation invariance, or causal interventions.

## 5. Next gate

Do not start a mechanism experiment before this recovery is committed and independently read back, relevant public and authorized counterpart evidence is checked, and a distinct protocol is frozen in the owning report. First isolate an observer test on frozen phase snapshots, not a new full evolution: changing the angle reference must not change a physical inference that is supposed to depend only on relative phase. Such a readout test is not a claim that the full historical update law is globally phase-symmetric. Reuse the prior smooth-phase negative control. A subsequent causal transport test must use bounded current dynamics, identical injected probes, a physically justified observable, appropriate matched nulls, and perturbation/cut controls. No restoration of the old observer into production, new physics term, or canonical claim is authorized by this recovery.

## 6. Checkpoint classification

Recovery comparison: PASS_EXACT_ARCHIVED_ARRAYS. Physical channel claim: UNRESOLVED. Historical dynamical boundedness: not demonstrated, runaway observed. Exact original 2025 animation reproduction: UNVERIFIED. Full repository test suite and canonical simulation: not run, no current engine changes. No private source, device measurement, or application state is required to reproduce this public historical test.

## 7. Frozen reference-angle discriminator (v0.2.0)

**Status:** preregistered, not executed. Run ID: historical-reference-angle-20261129-seed23.
Source: recovery commit 26614805bf01fb83647c0175d5501de4026cd38a, exact replay script blob 8ec8114420ca4ca67e43e0fc667ec01d1b781dc0. Execute the exact replay once, instrumenting only the readout immediately before the unique line starting with four spaces and "particles =". Require the existing four archive hash assertions to pass. At post-evolution steps 1, 25, 100, 1000, use the same frozen phase and kappa. Do not feed transformed values back into evolution. All quantities are dimensionless model diagnostics.

For each frozen snapshot let z = exp(i*phase), and let z_a = z*exp(i*a) for a = 0, pi/2, pi, 3*pi/2. Evaluate the historical old and new observers with angle(z_a) using their original edge conventions and kappa=0.5. Independent invariant comparison: nearest-neighbour complex products conj(z_a)*roll(z_a,-1,axis=j) for j=0,1. These preserve relative phase under a common rotation by direct complex multiplication, without differentiating angle labels. Also sum wrapped directed nearest-neighbour phase increments around periodic elementary squares and round to integer winding. Do not claim this is the current Core transport law. The test only changes the reference of the frozen readout, not the physical state.

Metrics for each snapshot and angle:
- RMS(old_a - old_0), RMS(new_a - new_0) over the complete grid, including original observer edge behavior.
- Relative L2 difference for old and new (divide by baseline L2 norm; if zero, report null).
- Fraction of old cells with abs(old)>0.1 whose mask differs from baseline, measured across all grid cells; threshold fixed from prior negative-control audit, not fitted.
- Maximum absolute complex-link difference over both directions, and count of differing integer winding cells.
- Maximum unit-amplitude deviation; exact archive replay hashes remain mandatory.

Frozen decision: if any nonzero angle yields old RMS > 1e-6 while link difference <= 1e-12 and winding mismatches = 0, the raw legacy map fails reference invariance on the tested snapshot. New-map RMS <= 1e-12 at all angles is required to pass that reference-invariance screen. Any violation of independent link/winding checks blocks interpretation. No finite precision claim at exact branch-cut ties; report observed violations rather than adjust thresholds. A failure says only the old map is not an invariant physical path map, not that no underlying structure exists. A pass cannot establish transport, stable particles or a physical law. No live system change, no canonical audit. Machine-readable result to be retained in this owning report with procedure, environment and actual metrics before subsequent experiments.

## 8. Reference-angle discriminator: executed receipt (v0.2.1)

**Status:** frozen screen executed, legacy map fails reference invariance at all four snapshots; newer readout passes within the tested domain.  
**Preregistration:** 11f15facb212a1827d34950ccc6452faa6f9a0a4, unchanged Section 7.  
**Execution:** isolated Linux CPython 3.13.5, NumPy 2.3.5, SciPy 1.17.0; no package installation, repository checkout, current engine or live system operation. Local command: `python -u probe.py` with the exact recovery script copied as `replay.py` beside it. Exit 0. No changes to the evolution, seed, thresholds, or sampling.  
**Source SHA-256:** a6cc5a8a1e83444c8256ccd5bd6dae6071717f25624ff33ebc3e3d0ac89730da; instrumented replay SHA-256 1ae1494842f37fe890df15ce35111f427b60fc41744c382dd49a10514adffc0c. Probe SHA-256 5a3c72d7ab9f09e5803ec3e3674c9b230c43dc082c1466eab528685eebdd2573. Local JSON receipt SHA-256 5f5388346221bb5f07dd6457261849c5a92ae46cab424bcf2097a3cdcb6f2d3d; the full numerical rows are retained below, and the script regenerates the receipt (environment string may differ). All four exact archive hashes in Section 3 passed again.

The old readout is not a map of invariant physical paths: changing the reference of the frozen observation without altering relative phases changes its values by 125.4–172.7% of the baseline L2 norm. The thresholded active mask changes membership at 5.84–10.55% of all cells. The new readout's largest RMS change is 6.062439340591192e-17. Direct complex neighbour-product changes are at most 2.482534153247273e-16, with zero differing winding cells in every comparison. The four zero-angle rows have zero old/new RMS and relative L2, mask change, link difference and winding mismatches. Maximum unit-amplitude deviation is 2.220446049250313e-16 in every row.

Nonzero-angle rows (angles in radians, complete grid, dimensionless):

| step | angle | old RMS | new RMS | old rel L2 | new rel L2 | mask fraction | max link difference | winding mismatches |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|1.5707963267948966|0.7529705289365031|5.755292924772132e-17|1.4856602414518079|1.2783064942904674e-16|0.10479736328125|1.7772239894833365e-16|0|
|1|3.141592653589793|0.8752459387489488|6.062439340591192e-17|1.7269176451408381|1.3465266984002504e-16|0.09234619140625|2.482534153247273e-16|0|
|1|4.71238898038469|0.7574075771121969|5.842560798677128e-17|1.494414828531524|1.2976895372413343e-16|0.10400390625|2.482534153247273e-16|0|
|25|1.5707963267948966|0.5899108556847229|4.288273922075071e-17|1.516079205922554|1.5619623838224265e-16|0.09686279296875|1.7772239894833365e-16|0|
|25|3.141592653589793|0.6472744587205383|4.461649199016438e-17|1.663504473488533|1.6251126549543997e-16|0.1025390625|2.482534153247273e-16|0|
|25|4.71238898038469|0.5936644379609032|4.4008483325731785e-17|1.5257259652282986|1.6029665262289688e-16|0.09002685546875|2.482534153247273e-16|0|
|100|1.5707963267948966|0.4096389353708114|2.9955788373361237e-17|1.4414369971511334|2.1087177185912372e-16|0.09820556640625|1.7772239894833365e-16|0|
|100|3.141592653589793|0.42810982658953795|3.082773520982737e-17|1.5064323471388619|2.1700978338734241e-16|0.10552978515625|2.482534153247273e-16|0|
|100|4.71238898038469|0.4167461908974179|3.0849224340282505e-17|1.4664459994203725|2.171610546861748e-16|0.0977783203125|2.482534153247273e-16|0|
|1000|1.5707963267948966|0.2149325508964322|1.543977310333762e-17|1.2541704530571658|3.6319543682671895e-16|0.05841064453125|1.5700924586837752e-16|0|
|1000|3.141592653589793|0.22859916766084434|1.726843106175141e-17|1.33391764289739|4.062116276455582e-16|0.06512451171875|2.2729511820139823e-16|0|
|1000|4.71238898038469|0.2523946186894803|1.8331467167059062e-17|1.472768419444794|4.312178152394889e-16|0.077392578125|2.482534153247273e-16|0|

Independent analytic check: conjugate(z_i exp(i a)) z_j exp(i a) = conjugate(z_i) z_j, because the two common phase factors cancel. This is a relative-phase identity, not a proof of global phase symmetry for the full historical update. The measured link products and periodic plaquette winding use this different representation rather than the old directional second derivative of angle labels. They support the premise that the reference change leaves relative phase unchanged. The new central-difference curl is not thereby proved to identify every vortex; it has distinct sampling and aliasing behavior. One seed, four dependent snapshots and one historical unbounded trajectory do not justify a population or stability claim. No transport intervention was performed; no external physical measurement, current-engine test, new field term, or whitepaper promotion.

Frozen verdict: LEGACY_REFERENCE_INVARIANCE_FAIL (12/12 nonzero comparisons); NEW_REFERENCE_INVARIANCE_PASS (16/16); INDEPENDENT_LINK_AND_WINDING_PASS (16/16); physical channels remain UNRESOLVED. A reference-dependent contour can be persistent if the phase pattern is persistent. This does not exclude reference-invariant interfaces or relative-phase gradients from carrying useful information, but a causal propagation experiment must not label routes using the raw legacy contour.

Next gate: select a bounded current-Core transport observable derived from the implemented update, compare with existing retained channel/transport evidence, and preregister a probe with matched controls before any further mechanism execution. Do not repeat this reference-angle discriminator as a new discovery.

### Exact executed probe

```python
import json
from pathlib import Path
import hashlib
import sys
import numpy as np
import scipy

source = Path(__file__).with_name('replay.py').read_bytes()
assert hashlib.sha1(b'blob '+str(len(source)).encode()+b'\0'+source).hexdigest() == '8ec8114420ca4ca67e43e0fc667ec01d1b781dc0'
rows = []

def observers(z, kappa):
    p = np.angle(z)
    x, y = np.gradient(p)
    old = (np.gradient(y, axis=1) - np.gradient(x, axis=0)) * kappa
    dx = 0.5 * np.angle(np.exp(1j * (np.roll(p, -1, axis=1) - np.roll(p, 1, axis=1))))
    dy = 0.5 * np.angle(np.exp(1j * (np.roll(p, -1, axis=0) - np.roll(p, 1, axis=0))))
    new = (0.5 * (np.roll(dy, -1, axis=1) - np.roll(dy, 1, axis=1))
           - 0.5 * (np.roll(dx, -1, axis=0) - np.roll(dx, 1, axis=0))) * kappa
    return old, new

def links(z):
    return [np.conj(z) * np.roll(z, -1, axis=j) for j in (0,1)]

def winding(l):
    y,x = map(np.angle,l)
    return np.rint((x + np.roll(y,-1,axis=1) - np.roll(x,-1,axis=0) - y)/(2*np.pi)).astype(np.int64)

def rms(a):
    return float(np.sqrt(np.mean(a*a)))

def relative(d, b):
    denom = np.linalg.norm(b)
    return float(np.linalg.norm(d)/denom) if denom else None

def observe(t, phase, kappa):
    z = np.exp(1j*phase)
    o,n = observers(z,kappa)
    l = links(z)
    w = winding(l)
    for a in (0,np.pi/2,np.pi,3*np.pi/2):
        za = z*np.exp(1j*a)
        oa,na = observers(za,kappa)
        la = links(za)
        wa = winding(la)
        d = {'step':t,'angle_rad':float(a),'old_rms':rms(oa-o),'new_rms':rms(na-n),
             'old_rel_l2':relative(oa-o,o),'new_rel_l2':relative(na-n,n),
             'old_mask_change_fraction':float(np.mean((np.abs(oa)>0.1)!=(np.abs(o)>0.1))),
             'max_link_diff':float(max(np.max(np.abs(la[j]-l[j])) for j in (0,1))),
             'winding_mismatches':int(np.count_nonzero(wa!=w)),
             'max_unit_amplitude_deviation':float(np.max(np.abs(np.abs(za)-1)))}
        rows.append(d)
        print(json.dumps(d,allow_nan=False),flush=True)

needle=b'    particles = (amp > 0.12) & (amp == maximum_filter(amp, size=3))\n'
assert source.count(needle)==1
instrumented=source.replace(needle,b'    if i+1 in (1, 25, 100, 1000):\n        observe(i+1, phase, kappa)\n'+needle)
exec(compile(instrumented,'historical_rotation_observer_replay.py','exec'),{'observe':observe})
assert len(rows)==16
nonzero=[r for r in rows if r['angle_rad']!=0]
assert all(r['max_link_diff']<=1e-12 and r['winding_mismatches']==0 for r in rows)
summary={'run_id':'historical-reference-angle-20261129-seed23','python':sys.version,'numpy':np.__version__,'scipy':scipy.__version__,
         'source_sha256':hashlib.sha256(source).hexdigest(),'instrumented_sha256':hashlib.sha256(instrumented).hexdigest(),
         'archive_hash_assertions':'PASS','rows':rows,'old_fail_snapshots':sorted({r['step'] for r in nonzero if r['old_rms']>1e-6}),
         'new_reference_invariant':all(r['new_rms']<=1e-12 for r in rows),'links_and_winding_invariant':True}
output=Path(__file__).with_name('result.json')
output.write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
print('RECEIPT_SHA256',hashlib.sha256(output.read_bytes()).hexdigest(),flush=True)
```

## 9. Owner-reopened readout utility: full-reference integration (v0.3.0)

**Status:** frozen analytic/known-answer protocol, not executed. Run ID: legacy-reference-integral-20261129-interior.
Owner direction: preserve the possibility that the historical observer is useful for a different quantity, even though its raw output fails reference invariance as a physical path/rotation map. Retain the previous negative result. Do not restore it as the canonical curl or modify the evolution. This is a readout-only branch of the same observer investigation, not a second research programme or a transport test.

Question: does integrating over every possible common phase reference produce a nontrivial invariant diagnostic, and can it falsely report a signal on a smooth nonrotating field?

The exact historical observer in the recovery companion uses two np.gradient calls along each axis and their difference, multiplied by kappa. Restrict this analytic test to an interior cell at least two cells from the original nonperiodic observer edges. For unit grid spacing its stencil is S(a) = sum_i c_i W(theta_i + a), with the four phase labels at x-2, x+2, y-2, y+2, c = kappa*(1,1,-1,-1)/4, kappa = 0.5. W wraps to [-pi,pi). The central coefficients cancel. All quantities are dimensionless model readouts. At boundaries a different stencil is required; no boundary or dynamics claim.

Define uniform-reference mean M = integral_0^(2*pi) S(a) da/(2*pi), and squared strength Q = integral_0^(2*pi) S(a)^2 da/(2*pi). Measure both by exact piecewise-constant integration: because sum(c)=0, S is constant between cuts a = (pi-theta_i) mod 2*pi. Sort cut positions with 0 and 2*pi, evaluate midpoint S, weight by interval length. Independently derive Q using circular pairwise phase differences: for d_ij = (theta_i-theta_j) mod 2*pi, E[(W_i-W_j)^2] = d_ij*(2*pi-d_ij), hence Q = -sum_{i<j} c_i*c_j*d_ij*(2*pi-d_ij). This identity follows by expanding the pairwise squared differences with sum(c)=0. The signed mean is zero by integration of each wrapped label. These equations do not define a physical current.

Freeze six deterministic fixtures in the declared stencil order: uniform [0.3,0.3,0.3,0.3]; smooth horizontal ramp [-0.2,0.2,0,0]; smooth vertical ramp [0,0,-0.2,0.2]; directional contrast [0,0,0.2,0.2]; cancelling matched pairs [0,0.2,0,0.2]; mixed [0.1,1.3,-1.7,2.4]. For each, compare common shifts 0, 0.37, pi, 5.1 radians and axis exchange (swap the first and last pairs). Record M, Q from interval integration, Q from the independently derived pairwise formula, and maximum discrepancies across all transformations. Floating-point acceptance: |M| <= 1e-12; |Q_interval-Q_pair| <= 1e-12; invariant Q under common shift and axis swap <= 1e-12; Q >= -1e-12. Uniform and cancelling pairs must give |Q| <= 1e-12, ramp and directional contrast must give Q > 1e-6. Mixed fixture must give Q > 1e-6. No parameter tuning or threshold replacement if any check fails. The smooth ramps are samples of a globally linear, nonsingular local phase field (zero phase curvature and winding locally), not samples of physical flows. These controls distinguish the new diagnostic from a pure curvature or vortex detector.

Interpretation frozen: passing establishes the exact reference-independent squared legacy readout only within the stated stencil/math, not actual channels, physical utility, stability, or information transport. A positive smooth-ramp result prohibits interpreting this quantity as rotation or curvature alone. A null result on matching pairs means it is not a universal detector of phase gradients. A subsequent test must compare it with ordinary circular-gradient strength and physically derived transport, with equal-capacity controls, before adding any new observer to Core. No runtime, package or canonical whitepaper change. Retain executable check and numerical results in this report before advancing.

## 10. Full-reference integration: analytic and known-answer result (v0.3.1)

**Status:** PASS_MATHEMATICAL_SCREEN; physical utility remains UNRESOLVED.  
**Frozen protocol:** Section 9, commit 839683ee46644447b4b0aa3c620df4cdd6b361e4.  
**Execution:** ECMAScript V8 binary64, isolated arithmetic only. Six fixtures, four shifts, two axis assignments: 48/48 checks passed. No simulation replay, installation, current Core modification, or physical measurement. No thresholds changed.

For a pair of wrapped angles with directed circular separation d in [0,2*pi), their ordinary signed difference has magnitude d over fraction 1-d/(2*pi) of reference choices, and magnitude 2*pi-d over fraction d/(2*pi). Thus its expected square is d*(2*pi-d). For zero-sum stencil coefficients, expanding the sum of pairwise squared differences gives the stated Q identity. Uniform integration over a complete period is reference-invariant by a change of integration variable. Axis exchange negates S and preserves Q; signed integration M is identically zero. This derivation is independent of the numerical interval partition, though both use the same frozen stencil and mathematical assumptions.

| Fixture | Q interval | Q pair |
|---|---:|---:|
| uniform | 0 | 0 |
| horizontal ramp | 0.039269908169872275 | 0.03926990816987245 |
| vertical ramp | 0.039269908169872275 | 0.03926990816987245 |
| directional contrast | 0.07603981633974456 | 0.0760398163397449 |
| cancelling matched pairs | 0 | 0 |
| mixed | 0.2770505842315749 | 0.27705058423157497 |

Across all 48 rows: max absolute signed mean 3.7770412801015033e-16; max absolute interval/pair disagreement 3.469446951953614e-16; max baseline discrepancy under common shift 3.3306690738754696e-16 and axis exchange (including shifts) 3.3306690738754696e-16. All below the frozen 1e-12 tolerance. All Q nonnegative within tolerance; uniform and cancelling pairs null; both linear ramps, contrast and mixed positive under frozen criteria.

**Interpretation:** the reference-integrated squared legacy observer is a nontrivial, exact reference-invariant local phase-pattern diagnostic. It is not a vortex detector, not a pure curvature detector (linear ramps are positive), not a universal gradient detector (identical horizontal and vertical pairs cancel), and not a physical current. Its nonlocal-in-stencil phase-distance weighting amplifies small nonzero differences relative to ordinary squared phase distance; even the reference-independent version may be redundant or less useful than conventional circular-gradient measures. This is a reason to compare, not a reason to promote it. The raw reference-dependent contours remain available as exploratory visualizations without undoing the corrected rotation observer. The result does not establish that the old historical ribbons represent physical filaments, learned paths, or any transport mechanism. No current engine, canonical equations, production or whitepaper edits.

**Next gate:** compare the exact diagnostic with phase-gradient and winding maps on the same frozen historical fields, including matched smooth-ramp controls and the previous unbounded-trajectory limitation, before selecting any causal transport experiment on bounded current dynamics. Compare independent predictive value against conventional local phase differences; do not infer transport from overlap or apparent contour persistence alone. Preserve one owning report. Full repository tests and CI were not executed as part of this arithmetic check.

### Reproduction of the executed arithmetic check

Run the following standalone ECMAScript in an ordinary V8 environment. It regenerates all 48 rows, the baseline table and maxima without any project-specific dependency or field evolution.

```javascript
const T=2*Math.PI,mod=x=>((x%T)+T)%T,W=x=>mod(x+Math.PI)-Math.PI,c=[.125,.125,-.125,-.125];
const fixtures={uniform:[.3,.3,.3,.3],horizontal_ramp:[-.2,.2,0,0],vertical_ramp:[0,0,-.2,.2],directional_contrast:[0,0,.2,.2],cancelled_pairs:[0,.2,0,.2],mixed:[.1,1.3,-1.7,2.4]};
function interval(t){const cuts=[0,T,...t.map(x=>mod(Math.PI-x))].sort((a,b)=>a-b);let m=0,q=0;for(let i=1;i<cuts.length;i++){const lo=cuts[i-1],hi=cuts[i];if(hi===lo)continue;const s=t.reduce((r,x,j)=>r+c[j]*W(x+(lo+hi)/2),0),w=(hi-lo)/T;m+=w*s;q+=w*s*s}return {m,q}}
function pair(t){let q=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){const d=mod(t[i]-t[j]);q-=c[i]*c[j]*d*(T-d)}return q}
const rows=[];let max={mean:0,agreement:0,shift:0,swap:0};for(const [name,t] of Object.entries(fixtures)){const baseline=interval(t).q;for(const shift of [0,.37,Math.PI,5.1])for(const swap of [false,true]){const v=(swap?[t[2],t[3],t[0],t[1]]:t).map(x=>x+shift);const {m,q}=interval(v),p=pair(v);max.mean=Math.max(max.mean,Math.abs(m));max.agreement=Math.max(max.agreement,Math.abs(q-p));max[swap?"swap":"shift"]=Math.max(max[swap?"swap":"shift"],Math.abs(q-baseline));if(Math.abs(m)>1e-12||Math.abs(q-p)>1e-12||Math.abs(q-baseline)>1e-12||q< -1e-12)throw Error("frozen test failed");if(["uniform","cancelled_pairs"].includes(name)?Math.abs(q)>1e-12:q<=1e-6)throw Error("fixture gate");rows.push({name,shift,swap,m,q,p})}}
console.log(JSON.stringify({runtime:"ECMAScript V8 binary64",n:rows.length,max,baselines:rows.filter(r=>r.shift===0&&!r.swap),rows,verdict:"PASS"}));
```

The printed output adapter is the only difference from the executed isolated evaluator; all numerical expressions, fixtures and assertions are identical.

## 11. Matched-gradient direction and frozen-field comparison (v0.4.0)

**Status:** preregistered; not executed. Run ID legacy-integral-map-20261129-seed23.
Question: does Q distinguish more than scalar circular gradient magnitude, and is that distinction robust against spatial orientation? This tests readouts, not material transport.

Analytic control: unit-amplitude planar phase theta=kx*x+ky*y on the interior, |k|=0.2 rad/cell, angles beta=0,pi/8,pi/4,3*pi/8,pi/2. For stencil phase labels [-2*kx,2*kx,-2*ky,2*ky], define conventional matched-radius G=mean of squared principal differences of these four phases from center phase, divided by 4 (rad^2/cell^2); G=|k|^2/2. Local winding is zero. Set kappa=.5. With a=max(2|kx|,2|ky|), b=min(...), all differences < pi, expand the pair formula in Section 9 to derive Q=pi*kappa^2*(a-b)/4. Require pair Q and independent interval Q agree with this formula within 1e-12; G constant within 1e-12; diagonal Q <=1e-12, axial Q >1e-6. This is a grid-orientation discriminator, not proof of continuum rotational symmetry or a physical anisotropy. A pass establishes non-equivalence to scalar G, but difference alone does not establish added value over standard directional phase gradients.

Historical readout comparison: exact recovery script blob 8ec8114420ca4ca67e43e0fc667ec01d1b781dc0; insert a read-only callback at the same unique pre-particle-injection location at steps 1,25,100,1000. Require original four archive hashes to pass before accepting historical metrics. On interior cells [2:-2,2:-2], Q from six pair distances of radius-two phases, G from their principal differences to center as above, A=abs(gx2-gy2) where gx2 and gy2 are the squared differences to center averaged over opposite pairs and divided by 4. W=1 if any of the four adjacent elementary plaquettes has nonzero integer winding (wrapped directed nearest-neighbour links). Record Pearson r(Q,G), r(Q,A), mean Q for W=0 and W=1, W fraction, and Jaccard overlap between top 10% Q and top 10% G (stable descending ordering by flattened row-major index, k=floor(0.1*N)). Require Q nonnegative within 1e-12, Q invariance under common shift .37 <=1e-12 and exact interval integration agreement <=1e-12 on 16 fixed interior locations (array indices 0,31,62,93 in each dimension of the cropped map). Record all four snapshots; correlations are descriptive only, no fitted threshold, no causal or statistical significance claim. If archive hash or invariant check fails, stop historical interpretation and preserve the failure. No runtime/production changes.

Interpretation: Q different from G on matched ramp directions establishes orientation selectivity, not emergent channels. Historical association or low overlap is not independent predictive utility. The subsequent bounded transport experiment must include directional gradients, not just scalar G, as a competitor.

## 12. Matched-gradient direction and frozen-field comparison: result (v0.4.1)

**Status:** PASS_MATHEMATICAL_AND_ARCHIVAL_READOUT_SCREEN. Orientation selectivity demonstrated; independent transport utility UNRESOLVED.  
**Protocol:** Section 11, preregistration commit 5929753cfa09de04e989846a39c68b1e9b456fdb.  
**Execution:** isolated CPython 3.13.5, NumPy 2.3.5, SciPy 1.17.0, with byte-exact historical recovery script blob 8ec8114420ca4ca67e43e0fc667ec01d1b781dc0. Instrumented replay SHA-256 1ae1494842f37fe890df15ce35111f427b60fc41744c382dd49a10514adffc0c. First runtime initialization failed without an execution result; the complete retry succeeded. The original four archive SHA-256 assertions all passed. No changes to the historical update, thresholds, or sampling. No current engine, private system, production, or whitepaper modification.

Analytic derivation: for a>=b>=0 and a+b<pi, 2a<pi, write F(d)=d*(2*pi-d). The two within-pair differences are 2a and 2b; the four cross-pair differences are a-b and a+b, each twice. Thus Q=(kappa/4)^2*[2F(a-b)+2F(a+b)-F(2a)-F(2b)]=(kappa/4)^2*4*pi*(a-b). The quadratic terms cancel. With a=2*max(abs(kx),abs(ky)), b=2*min(...), Q=pi*kappa^2/2*abs(abs(kx)-abs(ky)). A uniform plane ramp therefore produces an axis-dependent diagnostic despite identical scalar gradient magnitude and zero winding. This proof assumes the stated interior stencil and small phase increments; no continuum rotational-invariance claim.

| Ramp angle (degrees) | G | Q pair | Q interval | Q analytic |
|---:|---:|---:|---:|---:|
|0|0.01999999999999999|0.0785398163397449|0.07853981633974481|0.07853981633974483|
|22.5|0.020000000000000007|0.04250544230926848|0.0425054423092685|0.04250544230926846|
|45|0.019999999999999983|2.7755575615628914e-17|0|1.0899589056276974e-17|
|67.5|0.020000000000000004|0.042505442309268476|0.042505442309268504|0.042505442309268456|
|90|0.01999999999999999|0.07853981633974488|0.07853981633974481|0.07853981633974483|

All five ramp controls passed. The scalar-gradient magnitude is identical to numerical precision while the diagonal diagnostic is zero within tolerance.

Historical trajectory: 15,376 interior cells per snapshot. G is scalar radius-two gradient strength; A is directional difference; W is the adjacent-plaquette winding indicator. The ten-percent selection contains 1,537 cells. All 64 fixed interval checks and full-map common-phase shift checks passed; four original archive hashes passed exactly. Raw metrics:

| Step | Q min | max shift error | max interval error | Pearson Q,G | Pearson Q,A | mean Q W=0 | mean Q W=1 | W fraction | top intersection | Jaccard |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|0.002217838300095698|3.885780586188048e-16|1.6653345369377348e-16|0.007787201567611548|0.5790973424258331|0.2047599278324048|0.20500488767038352|0.7191727367325702|39|0.012850082372322899|
|25|0.0010565937179718293|3.608224830031759e-16|1.3877787807814457e-16|0.3335480454498398|0.5791270166769839|0.13615498475898677|0.1611592314797729|0.13677159209157128|243|0.08583539385376192|
|100|5.170394617357542e-05|4.198030811863873e-16|9.020562075079397e-17|0.5455125142649682|0.7480010481144628|0.06574643854389293|0.1239889950631488|0.03414412070759625|567|0.22616673314718788|
|1000|4.675903975500523e-05|3.0357660829594124e-16|1.734723475976807e-16|0.6116581545205294|0.7242639009748072|0.021594919469176483|0.12902028289944228|0.003121748178980229|1022|0.4980506822612086|

**Decision:** Q is not equivalent to scalar circular-gradient strength and is not a map of vortices. Its association with directional gradient contrast is stronger than its association with scalar gradient magnitude at all four tested snapshots. A late association with winding is descriptive only, with severe imbalance in winding-positive cells; it does not demonstrate vortex identity or transport. Reference invariance is not spatial orientation invariance. The matched-gradient ramp counterexample rules out interpreting raw Q as orientation-independent structure strength. It does not show that Q is useless as a directional readout on a discrete grid. Nor does a correlation below one establish added predictive information over full local phase differences: Q is algebraically derived from those differences. The four samples are dependent and the historical dynamics run away in amplitude. No causality, learned channels, gravity, stability, or general physical law is inferred.

**Next gate:** do not change the historical observer or current curl law. On bounded current-Core dynamics, derive an actual update-specific transport observable and compare Q against scalar and directional circular-gradient controls, amplitude/terrain controls, matched orientation, and held-out initial fields. Separate a diagnostic of local phase arrangement from causal connectivity. Freeze a distinct transport protocol in this owning report before executing; avoid duplicate previous transport studies. Full repository test suite not run; this is isolated research arithmetic and replay only.

### Reproduction of the executed check

Use the exact existing companion as the input file. Save the code below as a standalone probe and invoke `python -u probe.py /path/to/scripts/research/historical_rotation_observer_replay.py`. The source loading adapter replaces the in-session byte literal used in execution; all numerical expressions, sampling, and assertions are preserved.

```python
import numpy as np, scipy, sys, hashlib, json
from pathlib import Path
src = Path(sys.argv[1]).read_bytes()
blob = hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()
print(sys.version, np.__version__, scipy.__version__, blob)
assert blob=="8ec8114420ca4ca67e43e0fc667ec01d1b781dc0"
T=2*np.pi
c=np.array([.125,.125,-.125,-.125])
def wrap(x):
    return (x+np.pi)%T-np.pi
def pair(t):
    q=np.zeros_like(t[0])
    for i in range(4):
        for j in range(i+1,4):
            d=(t[i]-t[j])%T
            q-=c[i]*c[j]*d*(T-d)
    return q
def interval(t):
    cuts=np.sort(np.r_[0,T,(np.pi-t)%T])
    lo=cuts[:-1]; hi=cuts[1:]
    s=c@wrap(t[:,None]+(lo+hi)[None,:]/2)
    return float(np.sum((hi-lo)/T*s*s))
ramps=[]
for beta in [0,np.pi/8,np.pi/4,3*np.pi/8,np.pi/2]:
    kx,ky=.2*np.cos(beta),.2*np.sin(beta)
    t=np.array([-2*kx,2*kx,-2*ky,2*ky])
    g=float(np.mean(wrap(t)**2)/4)
    q=float(pair(t))
    qi=interval(t)
    a,b=sorted([2*abs(kx),2*abs(ky)],reverse=True)
    expected=np.pi*.5**2*(a-b)/4
    assert abs(q-expected)<1e-12 and abs(qi-expected)<1e-12 and abs(g-.02)<1e-12
    ramps.append(dict(beta=float(beta),G=g,Q=q,interval=qi,analytic=float(expected)))
assert ramps[2]["Q"]<=1e-12 and ramps[0]["Q"]>1e-6 and ramps[-1]["Q"]>1e-6
print("RAMPS",json.dumps(ramps),flush=True)
rows=[]
def observe(t,p,k):
    center=p[2:-2,2:-2]
    arms=np.stack([p[2:-2,:-4],p[2:-2,4:],p[:-4,2:-2],p[4:,2:-2]])
    q=pair(arms)
    shifted=pair(wrap(arms+.37))
    delta=wrap(arms-center)**2/4
    g=delta.mean(axis=0)
    a=np.abs(delta[:2].mean(axis=0)-delta[2:].mean(axis=0))
    x=wrap(np.roll(p,-1,axis=1)-p)
    y=wrap(np.roll(p,-1,axis=0)-p)
    w=np.rint((x+np.roll(y,-1,axis=1)-np.roll(x,-1,axis=0)-y)/T).astype(int)
    w=((w!=0)|(np.roll(w,1,axis=0)!=0)|(np.roll(w,1,axis=1)!=0)|(np.roll(np.roll(w,1,axis=0),1,axis=1)!=0))[2:-2,2:-2]
    shift=float(np.max(np.abs(q-shifted)))
    integ=max(abs(q[y,x]-interval(arms[:,y,x])) for y in [0,31,62,93] for x in [0,31,62,93])
    assert np.min(q)>=-1e-12 and shift<=1e-12 and integ<=1e-12
    topk=int(.1*q.size)
    sq=set(np.argsort(-q.ravel(),kind="stable")[:topk])
    sg=set(np.argsort(-g.ravel(),kind="stable")[:topk])
    row=dict(step=t,n=q.size,Q_min=float(q.min()),shift_error=shift,interval_error=float(integ),r_QG=float(np.corrcoef(q.ravel(),g.ravel())[0,1]),r_QA=float(np.corrcoef(q.ravel(),a.ravel())[0,1]),mean_Q_W0=float(q[~w].mean()),mean_Q_W1=float(q[w].mean()) if w.any() else None,W_fraction=float(w.mean()),top_jaccard=len(sq&sg)/len(sq|sg),top_intersection=len(sq&sg))
    rows.append(row)
    print("MAP",json.dumps(row),flush=True)
needle=b'    particles = (amp > 0.12) & (amp == maximum_filter(amp, size=3))\n'
assert src.count(needle)==1
instrumented=src.replace(needle,b'    if i+1 in (1, 25, 100, 1000):\n        observe(i+1, phase, kappa)\n'+needle)
print("INSTRUMENTED",hashlib.sha256(instrumented).hexdigest(),flush=True)
exec(compile(instrumented,'historical_rotation_observer_replay.py','exec'),{'observe':observe})
```

## 13. Synthetic-dimension distinction and full-angle observer collision (v0.5.0)

**Status:** frozen protocol, not executed. Run ID legacy-all-angle-collision-20261129.
Owner hypothesis: the apparent spatial depth of the moving ribbons could be a projection of geometry arising from interactions of the four fields rather than a visualization-only artifact. Reopen this as a testable possibility; retain all prior negative results. The historical angle sweep is not a physical viewing-angle sweep.

Public prior art: A. Celi et al., "Synthetic Gauge Fields in Synthetic Dimensions", Phys. Rev. Lett. 112, 043001 (2014), DOI 10.1103/PhysRevLett.112.043001; M. Mancini et al., "Observation of chiral edge states with neutral fermions in synthetic Hall ribbons", Science 349, 1450-1451 (2015), DOI 10.1126/science.aac7605. The latter experiment used nuclear spin as a synthetic coordinate and observed edge-cyclotron dynamics; internal states can implement a lattice coordinate if transitions and observables establish the corresponding connectivity. This is not a discovery of an additional physical spatial axis in nature. The analogy suggests a controlled test of independent state transport, not a warrant to equate Psi/Phi/kappa/mu with interchangeable sites.

Source: develop commit e184e37c72317a21d842b2c0cc5567ea2e39a3fb, lineum_core/math.py blob bb877021810691223a0eb960a45493a2e351112a. In the CPU LAP4 diffusion substep with uniform kappa, the exact explicit operator is psi_next = psi + dt*D*kappa^2*(sum of four nearest neighbours - 4*psi). Other terms are excluded on purpose: this is an isolated source-derived component, not a full Core run. Phi is another transported quantity with different law; kappa is passed through unchanged, mu is a history-dependent local update, and the Psi-to-Phi mode coupling is not symmetric hopping of the same complex state. Multiple field values per x,y do not by themselves establish a spatial coordinate. The distinct spectral wave mode is outside this test.

Frozen analytic control: a periodic N=32 square grid, dt=1, D=.05, kappa=.5, amplitude 1, all other initial fields identical. State A=1 everywhere. State B=exp(i*2*pi*4*(x+y)/N), a diagonal plane phase. State C=exp(i*2*pi*4*(x-y)/N), a diagonal plane phase with different direction. In the interior stencil of Sections 9-12, the two x-arm phases and two y-arm phases are identical multisets in B and C modulo 2*pi. The legacy signed observer therefore vanishes for EVERY phase reference, not merely for the squared angle average; all three fields give identical zero angle stacks in exact arithmetic. A winding-free smooth plane is not a hidden filament. The observer collision is sufficient to disprove unique phase reconstruction from this stencil even with a complete angle sweep in the tested class; it is not a disproof of general emergent geometry.

Numerical cross-check: generate the grid phases by the integer residue m*(x +/- y) mod N before multiplication by 2*pi/N. Evaluate the original interior legacy stencil S(a)=kappa/4*(W(theta_xminus+a)+W(theta_xplus+a)-W(theta_yminus+a)-W(theta_yplus+a)) for 32 equally spaced angle references, W wrap to [-pi,pi). Require max abs(S) <=1e-12 on interior 2..29 in both axes for all three states; verify equality of the integer-residue arm multisets at every interior cell as the all-angle proof, independent of finite sampling. Verify matched unit initial amplitudes to 1e-12. For the isolated periodic diffusion substep compare directly computed complex stencil update with the analytically predicted eigenvalue lambda=1+dt*D*kappa^2*(4*cos(2*pi*m/N)-4) for B,C and lambda=1 for A. Record max complex error, retained mean squared norm, and norm ratio. Require error <=1e-12, A retention within 1e-12 of 1, B,C retention within 1e-12 of lambda^2 and below .99. No parameter tuning; report any failure. This tests that identical stacks can lose information relevant even to ordinary 2D evolution. Finite phase sampling is verification of the exact multiset argument, not a claim about a new spatial axis.

Cross-research boundary: the existing dimensional-transparency draft treats kappa as a visibility factor; this test holds it fixed, so does not decide the draft's proposed material effect. The retained holographic-representation archive 2026-11-26 already reported identical 2D trajectories after a many-to-one mean projection; do not repeat that experiment. The present collision concerns a different map (all angle references of the historical observer, no 3D source or fitted decoder). Existing topology and channel claims remain unchanged. Candidate synthetic-coordinate hypothesis is OPEN; distinguish internal labels, actual transfer among independently addressable states, and physical spatial dimensionality. No new fields, coupling or visualizations deployed.

## 14. Full-angle observer collision: executed result (v0.5.1)

**Status:** PASS of the frozen counterexample. Unique reconstruction of phase from the full interior legacy-angle stack is falsified for the declared input class; native emergent geometry remains OPEN.
**Protocol:** 06723dca2b7564a4246416d718f63cdc24f88989, Section 13.
**Execution:** ECMAScript V8 binary64, isolated arithmetic, no full Core simulation. All frozen assertions passed. No change to parameters, thresholds or interpretation.
Analytic proof: the x-arm residue multiset equals the y-arm residue multiset at every interior point for both diagonal phase ramps, as it does for a uniform phase. Applying any common wrapped-angle reference to these equal multisets preserves their equality, so S(a)=0 for all a. This statement is independent of the number of sampled references. The periodic nearest-neighbour diffusion component acts diagonally on a plane wave: the sum of neighbouring values equals 4 cos(2*pi*m/N) times its central value. For the two diagonal states this yields lambda=0.9853553390593274; uniform state lambda=1. The independent direct complex-stencil computation checks the predicted multiplier.
 
| State | exact integer-multiset matches | sampled observer evaluations | max abs(S) | initial amplitude error | complex update error | mean initial squared norm | mean final squared norm |
|---|---:|---:|---:|---:|---:|---:|---:|
| A uniform | 784 | 25088 | 0 | 0 | 0 | 1 | 1 |
| B diagonal + | 784 | 25088 | 0 | 0 | 5.551115123125783e-18 | 1 | 0.9709251442127365 |
| C diagonal - | 784 | 25088 | 0 | 0 | 5.551115123125783e-18 | 1 | 0.9709251442127365 |

Expected B,C mean squared norm 0.970925144212722; difference approximately 1.45e-14. Total observer evaluations 75,264, all exactly zero; exact all-reference collision follows from the integer argument, not from extrapolation of finite samples. The squared norm is a component diagnostic, not independently established physical energy. Relative squared-norm loss is about 2.90749% for B,C and zero for A in the isolated diffusion step. Other Core terms intentionally omitted; no claim about full-run trajectories.

**Decision:** an arbitrarily fine angular stack can be a many-to-one observation of the original 2D phase field, even when initial amplitude and all other fields are held equal. It cannot alone reconstruct a unique spatial volume or even predict this simple diffusion response. This does not exclude useful partial information in the historical ribbons, other observers, or independently emergent geometry. The stronger proposal of a synthetic coordinate requires independently addressable states and an operational transfer/connectivity test, not just extra stored variables or a plotted height. The current source establishes a directed Psi-to-Phi conversion and other distinct local roles, not an already demonstrated third spatial axis. Retain the previous observer and native laws unchanged.

**Cross-research impact:** constrains using gumičky as a sufficient tomographic readout; does not decide the existing kappa visibility/geometry hypothesis because kappa is held fixed; distinct from the holographic mean-projection collision; no change to vortex, particle, gravity or energy claims. External synthetic-dimension demonstrations justify the analogy of internal-state connectivity but do not validate Lineum's fields as a physical dimension. The next discriminator is to specify a bounded, independently addressable field-state transfer test, with ordinary local conversion, matched spatial transport, and an engineered finite-layer lattice as separate controls; do not infer dimension from response rank alone, and do not duplicate the separate private research lane. No full repository test, CI acceptance, runtime integration or canonical promotion performed.

### Exact reproduction (standalone ECMAScript)

```javascript
const N=32,m=4,T=2*Math.PI,k=.5,D=.05,dt=1;
const mod=(a,n)=>((a%n)+n)%n, wrap=a=>mod(a+Math.PI,T)-Math.PI;
const lambda=1+dt*D*k*k*(4*Math.cos(T*m/N)-4);
const rows=[];
for(const [name,sign] of [["A",0],["B",1],["C",-1]]){
  const r=(x,y)=>name==="A"?0:mod(m*(x+sign*y),N);
  const p=(x,y)=>T*r(x,y)/N;
  const z=(x,y)=>[Math.cos(p(x,y)),Math.sin(p(x,y))];
  let maxS=0,maxAmp=0,maxErr=0,total0=0,total1=0,matching=0;
  for(let y=2;y<N-2;y++)for(let x=2;x<N-2;x++){
    const a=[r(x-2,y),r(x+2,y)].sort((u,v)=>u-v);
    const b=[r(x,y-2),r(x,y+2)].sort((u,v)=>u-v);
    if(a[0]!==b[0]||a[1]!==b[1])throw Error("multiset failure");
    matching++;
    for(let j=0;j<32;j++){
      const alpha=T*j/32;
      const s=k/4*(wrap(p(x-2,y)+alpha)+wrap(p(x+2,y)+alpha)-wrap(p(x,y-2)+alpha)-wrap(p(x,y+2)+alpha));
      maxS=Math.max(maxS,Math.abs(s));
    }
  }
  const expected=name==="A"?1:lambda;
  for(let y=0;y<N;y++)for(let x=0;x<N;x++){
    const v=z(x,y),neighbors=[z(x-1,y),z(x+1,y),z(x,y-1),z(x,y+1)];
    const out=v.map((a,j)=>a+dt*D*k*k*(neighbors.reduce((s,n)=>s+n[j],0)-4*a));
    const s0=v[0]**2+v[1]**2,s1=out[0]**2+out[1]**2;
    total0+=s0;total1+=s1;maxAmp=Math.max(maxAmp,Math.abs(Math.sqrt(s0)-1));
    maxErr=Math.max(maxErr,Math.hypot(out[0]-expected*v[0],out[1]-expected*v[1]));
  }
  const ratio=total1/total0;
  if(maxS>1e-12||matching!==784||maxAmp>1e-12||maxErr>1e-12||Math.abs(ratio-expected**2)>1e-12||(name!=="A"&&ratio>=.99))throw Error("frozen test failed");
  rows.push({name,matching,angle_samples:32,observer_evaluations:matching*32,maxS,maxAmp,maxErr,mean0:total0/N**2,mean1:total1/N**2,ratio,expected:expected**2})
}
console.log(JSON.stringify({runtime:"ECMAScript V8 binary64",N,m,k,D,dt,lambda,rows,verdict:"PASS"}));
```

Only the printed-output adapter differs from the executed isolated evaluator. All numerical expressions and assertions are identical.

## 15. Mu as memory versus independent coordinate: conditional response (v0.6.0)

**Status:** frozen protocol, not executed. Run ID mu-conditioned-phi-response-20261129.
Owner asks whether mu already supplies the hypothesized additional dimension, or whether something emerges beyond mu in the relationships of the existing fields. Preserve both hypotheses. No fifth field or changed equation is authorized by this test.

Citation correction to Section 13: M. Mancini et al., "Observation of chiral edge states with neutral fermions in synthetic Hall ribbons", Science 349, 1510-1513 (2015), DOI 10.1126/science.aaa8736 (PubMed https://pubmed.ncbi.nlm.nih.gov/26404829/). The earlier page/DOI attribution was incorrect. Also relevant: Celi et al., https://arxiv.org/abs/1307.8349; review "Synthetic dimensions for topological and quantum phases", https://www.nature.com/articles/s42005-024-01636-3 (2024). These describe engineered transitions between addressable internal states, not proof of extra physical space. Evidence cutoff 2026-11-29. No correspondence to Lineum asserted.

Source pin: develop ee0b121783ec64720eedd544e5df865a032de122, lineum_core/math.py blob bb877021810691223a0eb960a45493a2e351112a, CPU lines 342-455 and diffusion function. With noise disabled and initial psi=0, the interaction term proportional to initial psi vanishes, and the remaining additive complex forcing is b=drift_strength*(grad_axis0(phi)+i*grad_axis1(phi))*kappa*(1+mu), limited by b/(1+abs(b)/10). Dissipation multiplies by (1-.005*dt); LAP4 diffusion is the reciprocal weighted nearest-neighbour sum with coefficient D*kappa^2*dt for uniform kappa. The readout is just before mode coupling, not the full CPU step. Mu evolution at prescribed zero squared psi norm is mu_next=clip(mu*(1-rho*dt),0,cap) when enabled, unchanged when disabled. In general its update is local in mu and active squared psi norm, with a possible globally defined amplitude threshold; no explicit mu-neighbour transport. Disabling use_mu freezes updates but does NOT suppress its existing feedback. This is not a wave-mode result.

Freeze N=9 square grid, kappa=.5, dt=1, D=.05, drift=-.004, rho=.0001, cap=10. Three fixed Phi maps: all zero, uniform 1, linear Phi(x,y)=.1*x. Identical initial psi=0 in every cell. Compare paired mu maps: all zero versus a unit spike at (4,4). The Phi gradient in both axes follows the current numpy gradient convention (one-sided at edges, centered in interior); diffusion periodic LAP4. Implement direct array calculation of pre-coupling imaginary psi output, since real component is exactly zero in these fixtures. No noise or mode-coupling contribution within this measured substep. For zero and uniform Phi all paired outputs must be exactly zero. For linear Phi independent scalar oracle: u(m)=.995*(-.004*.1*.5*(1+m))/(1+abs(-.004*.1*.5*(1+m))/10); delta=u(1)-u(0); w=.05*.5^2. Difference at spike center = (1-4*w)*delta; at four axial neighbours = w*delta; elsewhere zero. Require maximum absolute error <=1e-12; exactly 5 cells with abs(delta_psi)>1e-12 on linear map, nonzero at center >1e-6. Sum of response differences must equal delta within 1e-12. For prescribed e_psi=0, separately apply exact mu decay/freeze on the spike for 1,10,100 steps, check against (1-rho)^n or 1, tolerance 1e-12 and zero other cells. As positive transport witness, a separate engineered three-site internal-coordinate chain with symmetric nearest-neighbour hopping coefficient .1, reflecting endpoints and initial [1,0,0], must yield [0.9,0.1,0] after one explicit step and [0.82,0.17,0.01] after two, preserve sum 1 within 1e-12. This is a deliberately constructed analogy, not a Core candidate law or matched physical benchmark.

Interpretation frozen: passing establishes conditional activation and ordinary spatial redistribution through Psi, plus static memory in the zero-activity limit, not autonomous propagation in mu or a third spatial coordinate. It does not rule out an emergent effective geometry involving all four fields in other regimes. Distinguish absence of explicit mu-neighbour transport from possible indirect transport or global threshold effects. No conclusion that mu is redundant. The next causal discriminator requires bounded full coupled trajectories and matched field/history controls, independent transfer/readout rather than mere state variation. Existing private research remains separate. No runtime or law change.

## 16. Mu conditional response: executed result (v0.6.1)

**Status:** PASS of frozen component controls; autonomous additional coordinate not established; emergent coupled geometry remains OPEN.
**Protocol:** a2886ddf9b107fba332954654d754c7e7779ef38, Section 15.
**Execution:** ECMAScript V8 binary64, isolated source-derived arithmetic, no full Core simulation. All declared assertions passed. No tuning or changes to protocol.

| Phi fixture | centre response difference | axial neighbour difference | responding cells | sum of differences | maximum oracle error |
|---|---:|---:|---:|---:|---:|
| zero | 0 | 0 | 0 | 0 | 0 |
| uniform 1 | 0 | 0 | 0 | 0 | 0 |
| linear | -0.00018903865752931725 | -0.0000024873507569646975 | 5 | -0.00019898806055717604 | 2.710505431213761e-20 |

Linear fixture: base centre imaginary Psi -0.0001989960200795984; spike centre -0.00038803467760891564. Independent scalar source delta -0.0001989880605571761; reciprocal diffusion weight 0.0125. Real parts identically zero by construction. The isolated pre-coupling substep spreads the locally modified response to the four adjacent XY cells. No extra-axis transport or independent Mu movement follows. Zero and uniform Phi controls produce identically zero Psi with both Mu maps.

Zero prescribed squared-Psi norm, Mu spike after 1, 10, 100 steps: when enabled 0.9999, 0.9990004498800209, 0.9900493386913705; when disabled all 1. No other cell becomes nonzero. Largest discrepancy against geometric-decay formula 1.4432899320127035e-15. Engineered internal chain control yields [0.9,0.1,0] and [0.8200000000000001,0.17,0.010000000000000002]. Sum preserved within tolerance. The latter is a known-answer construction showing explicit layer-to-layer exchange, not spontaneous geometry or a proposed Core modification.

**Decision:** Mu is local history and modulates response to the Phi terrain; its update has no explicit neighbour-to-neighbour transport. In the zero-activity limit it remains in place or decays. In the selected nonzero-gradient fixture, adding a Mu trace changes ordinary XY Psi response; the trace alone in the zero or uniform Phi fixture does not initiate movement from zero Psi. These are bounded facts about source-derived components, not general claims about nonlinear coupled dynamics. Mu can influence effective connectivity without serving as an independent coordinate. No conclusion that it is unnecessary. The owner's joint-field emergent geometry hypothesis remains open; it requires intervention/readout on bounded coupled trajectories, distinguishing phase/amplitude, gain/loss, memory and actual connectivity, and matching full field histories. No full repository test, CI acceptance, runtime integration or canonical promotion performed.

### Reproduction of the executed arithmetic check

```javascript
const N=9,k=.5,dt=1,D=.05,drift=-.004,rho=.0001,cap=10,c=4;
const grid=fn=>Array.from({length:N},(_,y)=>Array.from({length:N},(_,x)=>fn(x,y)));
const mod=i=>(i+N)%N;
const spike=grid((x,y)=>x===c&&y===c?1:0),zero=grid(()=>0);
const w=D*k*k*dt;
function calc(phi,mu){
 const pre=grid((x,y)=>{
 const lo=Math.max(0,x-1),hi=Math.min(N-1,x+1),g=(phi[y][hi]-phi[y][lo])/(hi-lo);
 const b=drift*g*k*(1+mu[y][x]);
 return dt*b/(1+Math.abs(b)/10)*(1-.005*dt);
 });
 return grid((x,y)=>pre[y][x]+w*(pre[mod(y-1)][x]+pre[mod(y+1)][x]+pre[y][mod(x-1)]+pre[y][mod(x+1)]-4*pre[y][x]));
}
const u=m=>.995*(-.004*.1*.5*(1+m))/(1+Math.abs(-.004*.1*.5*(1+m))/10);
const delta=u(1)-u(0);
const rows=[];
for(const [name,phi] of [["zero",zero],["uniform",grid(()=>1)],["linear",grid(x=>.1*x)]]){
 const a=calc(phi,zero),b=calc(phi,spike);
 const diff=grid((x,y)=>b[y][x]-a[y][x]);
 let maxError=0,nonzero=0,sum=0;
 for(let y=0;y<N;y++)for(let x=0;x<N;x++){
  const d=Math.abs(x-c)+Math.abs(y-c);
  const expected=name==="linear"?(d===0?(1-4*w)*delta:d===1?w*delta:0):0;
  maxError=Math.max(maxError,Math.abs(diff[y][x]-expected));
  if(Math.abs(diff[y][x])>1e-12)nonzero++;
  sum+=diff[y][x];
 }
 if(maxError>1e-12||Math.abs(sum-(name==="linear"?delta:0))>1e-12||nonzero!==(name==="linear"?5:0)|| (name==="linear"?Math.abs(diff[c][c])<=1e-6:[...a.flat(),...b.flat()].some(x=>x!==0)))throw Error("frozen phi gate");
 rows.push({name,center:diff[c][c],neighbor:diff[c][c+1],nonzero,sum,maxError,baseCenter:a[c][c],spikeCenter:b[c][c]});
}
const memory=[];
for(const enabled of [false,true])for(const n of [1,10,100]){
 let m=spike.map(r=>r.slice());
 for(let i=0;i<n;i++)m=m.map(r=>r.map(v=>enabled?Math.max(0,Math.min(cap,v-v*rho*dt)):v));
 const expected=enabled?(1-rho*dt)**n:1;
 const error=Math.abs(m[c][c]-expected),other=m.flat().filter((v,i)=>i!==c*N+c&&v!==0).length;
 if(error>1e-12||other!==0)throw Error("memory gate");
 memory.push({enabled,n,center:m[c][c],expected,error,other});
}
let chain=[1,0,0];const layers=[];
for(const expected of [[.9,.1,0],[.82,.17,.01]]){
 chain=chain.map((v,i)=>v+.1*((i>0?chain[i-1]-v:0)+(i<2?chain[i+1]-v:0)));
 if(chain.some((v,i)=>Math.abs(v-expected[i])>1e-12)||Math.abs(chain.reduce((s,v)=>s+v,0)-1)>1e-12)throw Error("chain gate");
 layers.push(chain);
}
console.log(JSON.stringify({runtime:"ECMAScript V8 binary64",w,delta,rows,memory,layers,verdict:"PASS"}));
```

Only the printed-output adapter differs from the executed isolated evaluator. All numerical expressions and assertions are identical.

## 17. Remote influence via global Mu threshold versus spatial transport (v0.7.0)

**Status:** frozen protocol, not executed. Run ID mu-global-cutoff-causality-20261129.
The owner wants to know whether joint fields create a shortcut or independent transfer path. A source-level confound must be isolated first: the current CPU Mu update with 0<mu_peak_cutoff_ratio<1 uses the maximum pre-coupling squared Psi norm over the entire grid. This can change remote Mu immediately without a spatial propagation path. Its feedback into Psi may then mimic a shortcut. It is an explicitly programmed global dependency, not an emergent third dimension. No equation change is authorized.

Source pin develop 4307ce48eb119bd5c788ac7a5b0788e457aa2ee7, lineum_core/math.py blob bb877021810691223a0eb960a45493a2e351112a, CPU update and LAP4. Translate the deterministic non-clipping mode-coupling path into standalone complex-pair arithmetic, not a full native execution. Uniform kappa=.5, dt=1, Psi D=.05, Phi diffusion=.05 times helper rate .05, rho=.0001, eta=.005, mode coupling=.001, drift=-.004, dissipation=.005, noise disabled. Preserve ordering, including interaction calculated from initial Psi, capped additive Phi gradient, pre-coupling norm, the denominator sqrt(e)+1e-12 in the mode conversion, and Mu update after Phi diffusion. Use one-sided boundary gradients, periodic diffusion. No caps should activate; require abs(Psi)<10, 0<=Phi<10, 0<=Mu<10 and finite throughout. This scope excludes stochastic dynamics, nonuniform kappa and spectral waves.

N=25, target (4,4), remote source (16,16) at toroidal Manhattan distance 24. Baseline initial Psi=1+0i everywhere, Phi=.2, Mu=0. Perturbation changes only remote Psi to 4+0i. Paired two-step trajectories in three conditions: enabled Mu with cutoff=.1 (global threshold), enabled Mu with cutoff=0 (local writing control), and disabled Mu with cutoff=.1 (write-off control). Keep all other parameters fixed. Record target Psi complex values, Phi, Mu, global maximum pre-coupling norm, and target norm before conversion at steps 1 and 2. At step 1 all target Psi/Phi pairs must match within 1e-12, and local target pre-coupling norms must match. In global case target Mu difference magnitude must exceed .001 at step 1, and target Psi difference magnitude must exceed 1e-7 at step 2. Both controls must have target Mu, Phi and Psi differences <=1e-12 at both steps. Independently evaluate step-1 Mu oracle eta*kappa*max(e_target-cutoff*e_max,0)*(1-rho), or eta*kappa*e_target*(1-rho) for cutoff=0, or zero with writes disabled. Require errors <=1e-12. Bound ordinary spatial dependence: in this particular deterministic path without global threshold, Psi has radius at most 2 per step due to Phi gradient then Psi diffusion; Phi has radius at most 3 due to following Phi diffusion; Mu depends locally on pre-coupling Psi with radius <=2. Thus two-step support <=6 in toroidal Manhattan distance, far below 24. No significance inference or physical signal speed claim. Report negative or positive as frozen; no tuning.

Interpretation: a detected remote response in the global branch and not local/write-off branches identifies an existing global arithmetic shortcut, not an emergent geometric connection. A spatially local control does not preclude effective geometry at later times. Any future causal transport or dimension claim must control this global threshold as well as FFT-based spectral propagation and other nonlocal input/observer operations. This is a new bounded confound test, not a repeat of previous historical readouts or private experiments. Keep the physics unchanged.

## 18. Remote Mu threshold causality: executed result (v0.7.1)

**Status:** PASS of preregistered confound test. Programmed global arithmetic dependency identified; emergent spatial shortcut remains unestablished.
**Protocol:** cdb4357285f071e7d513da00b0a05ff25477b977, Section 17.
**Execution:** ECMAScript V8 binary64, deterministic source-derived complex-pair arithmetic, isolated translation of the selected CPU path. All frozen assertions passed. No tuning. No native full repository execution or CI.

The remote perturbation is 24 toroidal Manhattan cells from the target. Without global threshold dependence, the two-step dependency support is at most six cells in this path. This bound concerns the explicit discrete update, not physical signal speed.

| Condition | Step | abs(delta Psi) | delta Phi | delta Mu |
|---|---:|---:|---:|---:|
| Global cutoff .1 | 1 | 0 | 0 | -0.0022451711190023906 |
| Global cutoff .1 | 2 | 0.000008922877818506869 | -8.904746412463638e-9 | -0.004489515614637384 |
| Local cutoff 0 | 1 | 0 | 0 | 0 |
| Local cutoff 0 | 2 | 0 | 0 | 0 |
| Mu writing disabled | 1 | 0 | 0 | 0 |
| Mu writing disabled | 2 | 0 | 0 | 0 |

Step-1 global threshold baseline maximum pre-coupling squared Psi norm = 0.9979536260303322, remote perturbation maximum = 14.79202844652777, target pre-coupling norm unchanged = 0.9979536260303322. Thus baseline target Mu increases to 0.0022451711190023906 whereas perturbed target Mu remains zero. All six step-1 Mu oracle comparisons agree exactly in binary64. The step-2 target Psi feedback difference is real in this fixture; target imaginary Psi remains zero. No clipping or numerical instability occurs. All three conditions produce the expected step-1 local Psi/Phi equality; all local/write-off controls produce exact zero target differences at both steps.

**Interpretation:** This is an existing, explicitly programmed nonlocal threshold, not a geometric path. A distant activity maximum changes which cells acquire memory, and that difference affects later Psi/Phi. The dependence does not carry a localized waveform or demonstrate a continuous additional coordinate. Do not equate it with emergent shortcuts, quantum nonlocality, physical instantaneous signaling or a third spatial dimension. It is not a new field law. Mu is not redundant. Distinguish the effect of stored Mu from its globally conditioned writing. The two-step experiment excludes local propagation as the explanation of this particular distant response, and the two controls isolate the global write threshold in the translated path. It does not exclude other mechanisms in other regimes.

**Cross-research decision:** control the global threshold in all future causal connectivity comparisons. The next useful gate is a bounded local-cutoff comparison of input-to-output transfer with matched initial field amplitude/phase and terrain, separating gain from propagation delay and testing whether learned material permits distinct routes beyond a comparable static local medium. No new equations, no edits to current runtime, no promotion of the dimensional hypothesis. Any full native claim requires independent execution of the pinned implementation; this experiment is a translation, not a native integration test. The separate spectral wave operator has different dependency structure and was not tested.

### Exact reproduction (standalone ECMAScript)

```javascript
const N=25,k=.5,dt=1,D=.05,eta=.005,rho=.0001,mc=.001,drift=-.004,w=D*k*k*dt,wp=.05*.05*k*k;
const grid=f=>Array.from({length:N},(_,y)=>Array.from({length:N},(_,x)=>f(x,y))),mod=i=>(i+N)%N;
const lap=(a,x,y)=>a[mod(y-1)][x]+a[mod(y+1)][x]+a[y][mod(x-1)]+a[y][mod(x+1)]-4*a[y][x];
const clamp=(v,l,h)=>Math.max(l,Math.min(h,v));
function step(s,enabled,cutoff){
 const {r,i,p,m}=s;
 const local=(x,y,j)=>{
  const yl=Math.max(0,y-1),yh=Math.min(N-1,y+1),xl=Math.max(0,x-1),xh=Math.min(N-1,x+1);
  const gy=(p[yh][x]-p[yl][x])/(yh-yl),gx=(p[y][xh]-p[y][xl])/(xh-xl);
  const mult=1+m[y][x],br=drift*gy*k*mult,bi=drift*gx*k*mult,den=1+Math.hypot(br,bi)/10;
  const f=.1*Math.tanh(.04*clamp(p[y][x],0,10)*k*mult/.1),ir=f*r[y][x],ii=f*i[y][x],id=1+Math.hypot(ir,ii)/10;
  return ((j===0?r[y][x]:i[y][x])+(j===0?br:bi)/den*dt+(j===0?ir:ii)/id*dt)*(1-.005*dt);
 };
 const a=grid((x,y)=>local(x,y,0)),b=grid((x,y)=>local(x,y,1));
 const R=grid((x,y)=>a[y][x]+w*lap(a,x,y)),I=grid((x,y)=>b[y][x]+w*lap(b,x,y));
 const e=grid((x,y)=>Math.hypot(R[y][x],I[y][x])**2),emax=Math.max(...e.flat());
 const scale=grid((x,y)=>Math.sqrt(Math.max(e[y][x]-mc*e[y][x]*k*dt,0))/(Math.sqrt(e[y][x])+1e-12));
 const pp=grid((x,y)=>p[y][x]+mc*e[y][x]*k*dt),floor=cutoff>0&&cutoff<1?cutoff*emax:cutoff;
 const out={r:grid((x,y)=>R[y][x]*scale[y][x]),i:grid((x,y)=>I[y][x]*scale[y][x]),p:grid((x,y)=>clamp(pp[y][x]+wp*lap(pp,x,y),0,1e6)),m:grid((x,y)=>{if(!enabled)return m[y][x];const v=m[y][x]+eta*Math.max(e[y][x]-floor,0)*k*(1+m[y][x])*dt;return clamp(v-rho*v*dt,0,10)})};
 const maxPsi=Math.max(...out.r.flat().map((v,j)=>Math.hypot(v,out.i.flat()[j]))),maxPhi=Math.max(...out.p.flat()),maxMu=Math.max(...out.m.flat());
 if(!(maxPsi<10&&maxPhi<10&&maxMu<10&&Math.min(...out.p.flat())>=0&&Math.min(...out.m.flat())>=0))throw Error("bounds");
 return {out,receipt:{r:out.r[4][4],i:out.i[4][4],p:out.p[4][4],m:out.m[4][4],emax,eTarget:e[4][4],maxPsi,maxPhi,maxMu}};
}
const rows=[];for(const [name,enabled,cutoff] of [["global",true,.1],["local",true,0],["off",false,.1]]){
 let A={r:grid(()=>1),i:grid(()=>0),p:grid(()=>.2),m:grid(()=>0)},B={...A,r:grid((x,y)=>x===16&&y===16?4:1)};
 for(let t=1;t<=2;t++){
  const a=step(A,enabled,cutoff),b=step(B,enabled,cutoff);A=a.out;B=b.out;
  const ar=a.receipt,br=b.receipt,dp=Math.hypot(br.r-ar.r,br.i-ar.i),dm=br.m-ar.m,dphi=br.p-ar.p;
  let oracleError=null;
  if(t===1){const oracle=z=>enabled?eta*k*Math.max(z.eTarget-cutoff*z.emax,0)*(1-rho):0;oracleError=Math.max(Math.abs(ar.m-oracle(ar)),Math.abs(br.m-oracle(br)));if(dp>1e-12||Math.abs(dphi)>1e-12||Math.abs(ar.eTarget-br.eTarget)>1e-12||oracleError>1e-12)throw Error("first step");}
  if(name==="global"&&((t===1&&Math.abs(dm)<=.001)||(t===2&&dp<=1e-7)))throw Error("global gate");
  if(name!=="global"&&(dp>1e-12||Math.abs(dm)>1e-12||Math.abs(dphi)>1e-12))throw Error("control");
  rows.push({name,t,base:ar,perturbed:br,dp,dm,dphi,oracleError});
 }
}
console.log(JSON.stringify({runtime:"ECMAScript V8 binary64",N,w,wp,rows,verdict:"PASS"}));
```

Only the output adapter differs from executed evaluator. The table retains all target pair differences; the reproduction emits all individual target values, maxima, and oracle residuals.

## 19. Phi-gradient source versus apparent motion: phase-mirror control (v0.8.0)

**Status:** frozen protocol, not executed. Run ID phi-source-centroid-confound-20261129.
Owner hypotheses: Phi may mediate gravity and hidden structures may influence a common Phi; a global mean, local mean or dynamically isolated regions may replace the global memory threshold in distinct future controls. Preserve these as hypotheses, not law changes. The present step tests a necessary observational distinction before invoking gravity or hidden matter. It does not choose a replacement for the existing law.

Prior evidence: the native galactic radial-locking test (blob 166a3e27f4a7834a177d71d16cf3bca45915bb12) has negative radial shape gates and similar drift-off profiles; no positive galaxy validation. The separate envelope/wake/attraction programme (blob 621cc5f9147dde4a3819e9fc2d3febe05e387cf8) explicitly distinguishes observer effects and collective motion, and requires exact P2 recovery before its own object-level tests. The present isolated analytic counterexample does not run or replace that programme. External gravity comparison: weak equivalence principle concerns equal free-fall acceleration of appropriate test bodies under matched conditions, not equal field intensity. See Einstein Online, "The elevator, the rocket, and gravity: the equivalence principle", https://www.einstein-online.info/en/spotlight/equivalence_principle/ and MICROSCOPE final results, arXiv:2209.15487 (2022). No calibrated mapping of Psi to a free-fall test body, acceleration, mass, or light ray exists in this fixture; no observational gravity or dark-matter claim.

Source pin develop a20e0c776b3319cea42baa41f33162cf4d420bba, lineum_core/math.py blob bb877021810691223a0eb960a45493a2e351112a. Test ONLY deterministic pre-coupling CPU kinematic update: initial interaction term f*Psi/(1+abs(f*Psi)/10) where f=.1*tanh(.04*clip(Phi,0,10)*kappa*(1+mu)/.1); additive forcing b=drift*(grad_axis0(Phi)+i*grad_axis1(Phi))*kappa*(1+mu), limited by b/(1+abs(b)/10); apply dt=1, dissipation .005, periodic LAP4 diffusion D=.05 and uniform kappa=.5. Noise disabled, mu=0, no cap activates. No Phi or Mu evolution or subsequent mode conversion in this substep. Since Phi varies only along x (axis1), all test Psi values and forcing are purely imaginary, so use real scalar arrays for imaginary components, real parts zero exactly.

Frozen fixtures N=17, centre c=8, Phi=.2+.01*(x-c)^2, one-sided gradients at boundary and centred interior. Initial two equal lobes of imaginary Psi at (c-2,c) and (c+2,c), values +.2 or -.2 in the two phase cases, zero elsewhere. Compare each sign with no-pulse background on same Phi and with drift off. Drift=-.004 on, 0 off. Record excess squared amplitude weights (pulse run squared value minus no-pulse background squared value). The centre x is the weighted mean of these excess values, which may be signed; require positive total excess and finite values. At additive source stage no intercell transport occurs. The exact oracle for the background-subtracted centroid offset is 2*(s*.2)*(b_left*(left-c)+b_right*(right-c))/(2*.2^2), since b_left=-b_right; here s=+1 or -1. Require each on centroid offset magnitude >1e-4, agreement with oracle <=1e-12, and opposite signs. Off offsets zero <=1e-12. For the pre-coupling output, require reflected excess maps of + and - agree <=1e-12 and mirrored nonzero centroid offsets >1e-4; all off offsets <=1e-12. Use same no-pulse background for both signs per drift condition. Independently evaluate the no-transport additive-stage oracle without relying on the grid loop. Bound max abs(Psi)<1, no numerical clipping. No fitted parameters, thresholds or interpretation after measurement.

Decision rule: a phase-dependent apparent centroid shift from a purely additive source establishes that a moving squared-amplitude centroid alone is insufficient evidence of attraction or transport; this does not exclude emergent gravity in other regimes or imply that phase-related states represent identical physical bodies. Retain the distinct phase, amplitude, and actual causal transport observables. Future gravity testing belongs to existing attraction programme once recovery gates are met, not a duplicate full particle programme here. Keep this observer-confound work in this report and retain all hypotheses for cross-reference.

## 20. Phi-gradient source versus apparent motion: executed result (v0.8.1)

**Status:** PASS of preregistered observer-confound controls; gravity and hidden-matter hypotheses remain unestablished.
**Protocol:** bb872c717203e2249929cf019f2a0ac32d851a8c, Section 19.
**Execution:** ECMAScript V8 binary64, isolated source-derived arithmetic for deterministic CPU pre-coupling substep. All frozen assertions passed. No tuning. No native full Core suite or CI run.

| Drift | Initial imaginary phase sign | source-stage centroid offset (cells) | analytic oracle | pre-coupling centroid offset (cells) | pre-coupling excess squared norm |
|---:|---:|---:|---:|---:|---:|
| -.004 | +1 | -0.001599987200102265 | -0.0015999872001023995 | -0.0017741757416689856 | 0.07221704008181669 |
| -.004 | -1 | 0.001599987200102265 | 0.0015999872001023995 | 0.0017741757416690452 | 0.07221704008181669 |
| 0 | +1 | 0 | 0 | 2.979163482176048e-17 | 0.0722170400818167 |
| 0 | -1 | 0 | 0 | 2.979163482176048e-17 | 0.0722170400818167 |

Both initial pulse lobes have squared magnitude .04. Additive forcing at left is 0.00007999936000511998 and right -0.00007999936000511998 in imaginary component. For positive initial phase, source-stage background-subtracted left/right weights become 0.04003199974400205 and 0.03996800025599796; negative phase swaps them. Total excess remains 0.08000000000000002 in all four cases. The source-stage analytic centroid formula agrees within 1.35e-16 cells. The maximum pre-coupling mirrored-map error is 2.541098841762901e-21 on and 0 off. All bounds passed. Displacements are tiny and in computational cells, not physical metres or acceleration.

**Decision:** an apparent spatial shift in the squared-amplitude centroid occurs already in a purely cell-local additive substep, before anything is transported between cells. Its direction reverses under phase inversion at fixed initial squared magnitude, Phi, kappa and mu. It persists after the selected interaction, dissipation and diffusion operations. This is a constructive counterexample to identifying centroid displacement with material motion, not proof against emergent gravity. The two phase patterns have not been established as physically identical bodies. The component result is not an equivalence-principle violation in nature. Background-subtracted weights need not be positive pointwise; total excess is positive in these fixtures. No gravitational acceleration, force law, stable particle identity, dark-matter halo or lensing prediction has been measured.

**Cross-research decision:** the existing native radial-locking negative evidence remains unchanged; do not promote Phi gradient to verified gravity solely from a visually moving maximum. The existing separate envelope/wake/attraction programme owns object-level tests and its recovery gate. The observer programme may compare phase-insensitive transport and source/sink accounting independently, with matched input and local cutoff controls, without duplicating that programme. Owner hypotheses about mean-based memory, self-organized isolation and shared Phi remain open, not selected mechanisms. No change to laws, runtime or whitepapers.

### Exact reproduction (standalone ECMAScript)

```javascript
const N=17,c=8,A=.2,k=.5,mu=0,dt=1,D=.05,w=D*k*k*dt;
const grid=f=>Array.from({length:N},(_,y)=>Array.from({length:N},(_,x)=>f(x,y))),mod=i=>(i+N)%N;
const phi=grid(x=>.2+.01*(x-c)**2);
const b=(x,d)=>{const l=Math.max(0,x-1),h=Math.min(N-1,x+1),v=d*(phi[c][h]-phi[c][l])/(h-l)*k*(1+mu);return v/(1+Math.abs(v)/10)};
function calc(sign,d){
 const z=grid((x,y)=>y===c&&Math.abs(x-c)===2?sign*A:0);
 const add=grid((x,y)=>z[y][x]+dt*b(x,d));
 const pre=grid((x,y)=>{const f=.1*Math.tanh(.04*phi[y][x]*k*(1+mu)/.1),v=f*z[y][x];return (add[y][x]+dt*v/(1+Math.abs(v)/10))*(1-.005*dt)});
 const out=grid((x,y)=>pre[y][x]+w*(pre[mod(y-1)][x]+pre[mod(y+1)][x]+pre[y][mod(x-1)]+pre[y][mod(x+1)]-4*pre[y][x]));
 if(Math.max(...add.flat().map(Math.abs),...out.flat().map(Math.abs))>=1)throw Error("bounds");
 return {add,out};
}
function excess(a,z){const g=grid((x,y)=>a[y][x]**2-z[y][x]**2);let sum=0,moment=0;for(let y=0;y<N;y++)for(let x=0;x<N;x++){sum+=g[y][x];moment+=(x-c)*g[y][x]}if(!(sum>0))throw Error("norm");return {g,sum,offset:moment/sum}}
const rows=[];for(const d of [-.004,0]){
 const bg=calc(0,d),records=[];
 for(const sign of [1,-1]){
  const a=calc(sign,d),src=excess(a.add,bg.add),out=excess(a.out,bg.out);
  const oracle=2*sign*A*(b(c-2,d)*(-2)+b(c+2,d)*2)/(2*A*A);
  if(Math.abs(src.offset-oracle)>1e-12|| (d!==0?(Math.abs(src.offset)<=1e-4||Math.abs(out.offset)<=1e-4):(Math.abs(src.offset)>1e-12||Math.abs(out.offset)>1e-12)))throw Error("gate");
  records.push(out);rows.push({drift:d,sign,sourceOffset:src.offset,oracle,sourceNorm:src.sum,finalOffset:out.offset,finalNorm:out.sum,sourceLeft:src.g[c][c-2],sourceRight:src.g[c][c+2]})
 }
 let err=0;for(let y=0;y<N;y++)for(let x=0;x<N;x++)err=Math.max(err,Math.abs(records[0].g[y][x]-records[1].g[y][N-1-x]));
 if(err>1e-12||Math.abs(records[0].offset+records[1].offset)>1e-12)throw Error("mirror gate");
 console.log(JSON.stringify({drift:d,mirrorError:err}));
}
console.log(JSON.stringify({runtime:"ECMAScript V8 binary64",N,c,A,k,w,bLeft:b(c-2,-.004),bRight:b(c+2,-.004),rows,verdict:"PASS"}));
```

Only output adapters differ from the executed isolated evaluator. All numerical expressions and assertions are identical.

## 21. Owner hypothesis: sequential constituent rearrangement (v0.8.2)

**Status:** hypothesis intake / continuity recovery, 2026-11-29. No new experiment, mechanism selection, or law change.

The project owner recalls an early Lineum idea: constituents of an extended object may respond locally toward regions containing more constituents, moving successively rather than translating the entire body as a rigid unit. The object can stretch and progressively rearrange. The original historical date and formulation have not yet been independently recovered; this entry preserves the newly restated hypothesis, not proof of its historical priority or validity.

Keep three alternatives distinct: actual transport of identifiable constituents; local destruction/reformation of constituent patterns with retained object-level identity; and apparent motion of an observer-weighted field with no constituent transport. Section 20 already demonstrates the third confound for a selected amplitude centroid, not the first or second. Its phase inversion is not a comparison of established identical physical bodies. An observed stretch or shift alone cannot distinguish the alternatives. Local density, particle identity, object identity, and attraction are not yet operationally established by that fixture. Attraction of an isolated constituent and response to a distant aggregate remain unresolved. No physical gravity or dark-matter validation is claimed.

**Continuity:** preserve the existing split of ownership in Sections 19–20. Observer-confound work may independently quantify source/sink versus intercell transfer under the existing controls; stable object/constituent tracking and attraction belong to the separate envelope/wake/attraction programme and remain subject to its P2 recovery gate. The newly stated idea is an open variant, not authorization to insert a density-attraction term or bypass the recovery gate. Next permitted step is recovery and review of the owning prior-art evidence, then a frozen discriminating protocol before execution. No new code, full-suite run, or CI claim in this documentation-only checkpoint.

## 22. Phase-even control and local diffusion ledger (v0.9.0)

**Status:** frozen protocol, not executed. Run ID `phi-phase-even-ledger-20261129`. Scope is the same standalone observer-confound programme, not an object-level attraction experiment. The separate P2 programme is blocked at exact runtime recovery (checkpoint 1ed90b08dfbee2a94aee52407418c7d3be6a8304); today's isolated interpreter inventory found Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, no installed Python 3.11 or 3.12 in the inspected PATH/uv list, and the historical raw source URL remained unavailable to the web read route. Do not equate this with a global repository outage or a new numerical negative. The historical RNG mismatch remains open. Do not run P2 or change equations. Current authorized counterpart intake was checked for overlapping work; this narrow accounting control remains on the existing public observer lane and is not a new shared-field mechanism. ClickUp status not reverified; no operational-priority decision.

**Question:** Can the phase-dependent shift in Section 20 survive averaging the two opposite initial phases, and what fraction of the raw first-moment change is a pairwise redistribution versus a local intensity change? Distinguish a numeric squared-amplitude ledger from matter, physical energy or momentum. Freeze the same N=17 periodic lattice, c=8, initial two lobes at (c-2,c),(c+2,c), A=.2, phi=.2+.01*(x-c)^2, k=.5, mu=0, dt=1, drift=-.004 or 0, dissipation .005, D=.05 or 0; no noise, caps or subsequent coupling. Source pin a20e0c776b3319cea42baa41f33162cf4d420bba, math.py blob bb877021810691223a0eb960a45493a2e351112a, CPU kinematic step. Pair each sign with the zero-pulse background under the same parameters.

**Exact mathematical budget:** for scalar imaginary component u after local source, interaction and damping, let w=D*k*k*dt, delta_i=w*sum_neighbors(u_j-u_i). Then (u_i+delta_i)^2-u_i^2 = F_i+S_i+T_i, where F_i=w*sum_neighbors(u_j^2-u_i^2), S_i=-w*sum_neighbors((u_j-u_i)^2), T_i=delta_i^2. F is antisymmetric on each bond and sums to zero over the periodic grid; S and T are local numerical loss/correction terms, not independently established physical energy. Background-subtract each term. Compute norm and first moment sum((x-c)*q) separately, not fractions of a ratio whose denominator changes. Check the pointwise ledger and both sums against direct output. Independently predict the phase-even excess: because the frozen interaction is odd in the input, additive forcing is common, and the remaining map is linear, outputs are B+P and B-P. Averaging the two background-subtracted intensities gives P^2, which must match the zero-drift matched output pointwise. This analytic oracle does not require the flux accounting decomposition. A positive redistribution magnitude with zero first moment is allowed: symmetric spreading is not directed movement.

**Frozen assertions:** absolute tolerance 1e-12 for all pointwise, norm, moment, and phase-even comparisons. All outputs finite and abs(u)<1. Both raw signed offsets on D=.05 reproduce Section 20 within 1e-12, and opposite signs. D=0 has exactly zero diffusion, but source-only phase shifts must exceed 1e-4 cell with drift on, and be zero within tolerance off. Require flux sum zero, and record its moment and L1 magnitude, local stage moment, S and T moments, and actual final offset/norm for all eight matched sign/drift/D cases. For D=.05 require nonzero L1 of excess flux (>1e-4), no requirement for nonzero flux moment. Do not fit thresholds, change source or infer particle identity. If phase averaging fails, retain discrepancy; if it passes, scope conclusion to this mirror pair and frozen linear/odd substep, not all phases, nonlinear time evolution or physical bodies.

**Executable frozen harness (standalone ECMAScript binary64; no dependencies):**

```javascript
const N=17,c=8,A=.2,k=.5,dt=1;
const grid=f=>Array.from({length:N},(_,y)=>Array.from({length:N},(_,x)=>f(x,y))), mod=i=>(i+N)%N;
const phi=x=>.2+.01*(x-c)**2;
const b=(x,d)=>{const l=Math.max(0,x-1),h=Math.min(N-1,x+1),v=d*(phi(h)-phi(l))/(h-l)*k;return v/(1+Math.abs(v)/10)};
const nbr=(g,x,y)=>[g[mod(y-1)][x],g[mod(y+1)][x],g[y][mod(x-1)],g[y][mod(x+1)]];
const sub=(a,b)=>grid((x,y)=>a[y][x]-b[y][x]), sq=a=>grid((x,y)=>a[y][x]**2);
const total=a=>{let n=0,m=0,l1=0;for(let y=0;y<N;y++)for(let x=0;x<N;x++){const q=a[y][x];if(!Number.isFinite(q))throw Error("nonfinite");n+=q;m+=(x-c)*q;l1+=Math.abs(q)}return {n,m,l1}};
const maxabs=a=>Math.max(...a.flat().map(Math.abs)), close=(x,y)=>{if(Math.abs(x-y)>1e-12)throw Error("tolerance")};
function calc(sign,d,D){
 const z=grid((x,y)=>y===c&&Math.abs(x-c)===2?sign*A:0);
 const add=grid((x,y)=>z[y][x]+b(x,d));
 const u=grid((x,y)=>{const f=.1*Math.tanh(.04*phi(x)*k/.1),v=f*z[y][x];return (add[y][x]+v/(1+Math.abs(v)/10))*.995});
 const w=D*k*k*dt;
 const delta=grid((x,y)=>w*nbr(u,x,y).reduce((s,v)=>s+v-u[y][x],0));
 const out=grid((x,y)=>u[y][x]+delta[y][x]);
 const F=grid((x,y)=>w*nbr(u,x,y).reduce((s,v)=>s+v*v-u[y][x]**2,0));
 const S=grid((x,y)=>-w*nbr(u,x,y).reduce((s,v)=>s+(v-u[y][x])**2,0));
 const T=sq(delta);
 if(maxabs(u)>=1||maxabs(out)>=1)throw Error("bound");
 return {z,add,u,out,F,S,T};
}
const rows=[];let maxLedger=0,maxEven=0;
for(const D of [.05,0])for(const d of [-.004,0]){
 const B=calc(0,d,D),even=[];
 for(const sign of [1,-1]){
  const R=calc(sign,d,D),init=sub(sq(R.z),sq(B.z)),src=sub(sq(R.add),sq(B.add)),pre=sub(sq(R.u),sq(B.u)),q=sub(sq(R.out),sq(B.out)),F=sub(R.F,B.F),S=sub(R.S,B.S),T=sub(R.T,B.T);
  const residual=grid((x,y)=>q[y][x]-pre[y][x]-F[y][x]-S[y][x]-T[y][x]);maxLedger=Math.max(maxLedger,maxabs(residual));close(maxabs(residual),0);
  const n=total(q),p=total(pre),f=total(F),s=total(S),t=total(T),source=total(src);
  close(f.n,0);close(n.n-p.n,f.n+s.n+t.n);close(n.m-p.m,f.m+s.m+t.m);
  if(!(n.n>0))throw Error("norm");
  if(D===0){close(f.l1+s.l1+t.l1,0)}else if(!(f.l1>1e-4))throw Error("redistribution control");
  const offset=n.m/n.n;
  if(d===0)close(offset,0);else if(D===.05)close(offset,-sign*.001774175741669);else if(Math.abs(offset)<=1e-4)throw Error("source-only gate");
  if(d===0)close(source.m,0);else if(Math.abs(source.m/source.n)<=1e-4)throw Error("source stage gate");
  rows.push({D,d,sign,sourceMoment:source.m,localMoment:p.m-total(init).m,preNorm:p.n,preMoment:p.m,fluxNorm:f.n,fluxMoment:f.m,fluxL1:f.l1,sinkNorm:s.n,sinkMoment:s.m,timeCorrectionNorm:t.n,timeCorrectionMoment:t.m,finalNorm:n.n,finalMoment:n.m,offset});
  even.push(q);
 }
 const off=sq(calc(1,0,D).out),e=grid((x,y)=>(even[0][y][x]+even[1][y][x])/2-off[y][x]);maxEven=Math.max(maxEven,maxabs(e));close(maxabs(e),0);
}
console.log(JSON.stringify({rows,maxLedger,maxEven,verdict:"PASS"}));
```

**Next gate:** run exactly the frozen harness in a safe isolated runtime, retain all rows, errors, independent analytic check and limitations here before another decision. If it passes, the evidence is an observer/accounting discriminator only; the object's real constituent motion, P2 replay, attraction and external gravity tests remain unresolved.

## 23. Phase-even control and local diffusion ledger: executed receipt (v0.9.1)

**Status:** PASS of the frozen Section 22 observer/accounting test, 2026-11-29. Protocol commit `14faa4f1211fca42dfd898fcf675f82b2abc16be`; run ID `phi-phase-even-ledger-20261129`. Executed the frozen harness in isolated ECMAScript V8 binary64 with only the final output adapter changed to text. All eight sign/drift/diffusion cases passed the predeclared absolute tolerance 1e-12; no retuning. Maximum pointwise ledger residual 4.133520782600986e-18; maximum pointwise phase-even vs drift-off residual 6.938893903907228e-18.

**Raw machine-readable output:** column order explicitly preserved below. D and d are diffusion and drift, sign is initial imaginary sign, all moments are unnormalized numeric squared-amplitude moments in computational cell coordinates. The background-subtracted F, S and T are the declared decomposition, not physical current, energy or matter.

```csv
D,d,sign,sourceMoment,localMoment,preNorm,preMoment,fluxNorm,fluxMoment,fluxL1,sinkNorm,sinkMoment,timeCorrectionNorm,timeCorrectionMoment,finalNorm,finalMoment,offset
0.05,-0.004,1,-0.00012799897600818122,-0.000127329927699385,0.07996350458886278,-0.000127329927699385,-1.0842021724855044e-19,2.168404344971009e-19,0.007996350458886277,-0.007996350458886277,-7.957929489014678e-7,0.00024988595184019627,-8.859964628279982e-19,0.07221704008181669,-0.000128125720648296,-0.001774175741668986
0.05,-0.004,-1,0.00012799897600818122,0.000127329927699385,0.07996350458886278,0.000127329927699385,1.0842021724855044e-19,0,0.007996350458886277,-0.007996350458886277,7.957929489014678e-7,0.0002498859518401962,8.012931681025681e-19,0.07221704008181669,0.0001281257206483003,0.0017741757416690452
0.05,0,1,0,0,0.07996350458886278,0,0,-2.168404344971009e-19,0.007996350458886279,-0.007996350458886279,2.168404344971009e-19,0.0002498859518401961,1.0164395367051604e-20,0.0722170400818167,2.151463686025923e-18,2.979163482176048e-17
0.05,0,-1,0,0,0.07996350458886278,0,0,-2.168404344971009e-19,0.007996350458886279,-0.007996350458886279,2.168404344971009e-19,0.0002498859518401961,1.0164395367051604e-20,0.0722170400818167,2.151463686025923e-18,2.979163482176048e-17
0,-0.004,1,-0.00012799897600818122,-0.000127329927699385,0.07996350458886278,-0.000127329927699385,0,0,0,0,0,0,0,0.07996350458886278,-0.000127329927699385,-0.0015923505148262268
0,-0.004,-1,0.00012799897600818122,0.000127329927699385,0.07996350458886278,0.000127329927699385,0,0,0,0,0,0,0,0.07996350458886278,0.000127329927699385,0.0015923505148262268
0,0,1,0,0,0.07996350458886278,0,0,0,0,0,0,0,0,0.07996350458886278,0,0
0,0,-1,0,0,0.07996350458886278,0,0,0,0,0,0,0,0,0.07996350458886278,0,0
```

**Independent analytic checks:** the local identity follows by expanding the direct square, using 2*u_i*(u_j-u_i)=(u_j^2-u_i^2)-(u_j-u_i)^2. Each bond's F contribution is antisymmetric, so its global sum is zero for this uniform periodic fixture. Background-subtracted pre-diffusion excess is supported only at the two interior lobes; redistributing this excess by the symmetric four-neighbor operator gives zero first-moment change because the neighbor x-coordinate offsets sum to zero at each interior lobe and none of these excess transfers crosses the periodic seam. This independently predicts the measured zero F moment despite nonzero F L1. Oddness of the limited local interaction and linearity of the remaining frozen maps imply B+P and B-P outputs; [(B+P)^2-B^2+(B-P)^2-B^2]/2=P^2, independently predicting the observed phase-even map matching drift-off. These are analytical checks against the direct numerical output, not formal theorem-prover results or a native full Core execution.

**Lay conclusion and exact decision:** picture two stationary lamps whose brightness changes oppositely: their brightness-weighted centre can shift without moving either lamp. Here the source-only offset survives even with intercell diffusion disabled. With diffusion enabled there is measurable redistribution (F L1 about 0.00799635), but its first moment is zero within tolerance; the raw directed moment is accounted for by the local update and the much smaller S correction, not net directed F transfer. Averaging the opposite-phase pair removes the drift-dependent excess intensity pointwise to numerical precision in this one frozen step. The final normalized displacement also depends on the decreasing total excess norm; it is not a displacement of conserved material. This is a stronger accounting demonstration of the Section 20 observer confound, not a discovery of a new gravity mechanism or an experimental refutation of real constituent rearrangement.

**Impact / limits:** supports the existing observer-confound classification; constrains interpreting squared-amplitude centroid motion as physical advection; actual topological constituent tracking and two-body attraction depend on the separate P2 programme and are not yet compared. Phase-inverted states are not proven physically equivalent, and averaging is a diagnostic control, not a physical phase-invariant law of matter. All estimates are in computational cell coordinates; no mapping to acceleration, force law, real-world equivalence principle, dark matter, or lensing. Mean/local-memory and dynamical isolation variants remain open. No Core equation, code, whitepaper, production state or private counterpart changed. Full Core test suite and CI not run. ClickUp mode unsynchronized. Next: preserve the phase-even and source/sink ledger as candidate observer controls; before selecting a new shared-field or attraction experiment, recover its owning prior art and prerequisite replay rather than extending this counterexample into a particle claim.

## 24. Amplitude-matched observer collision with prescribed vortex position (v0.10.0)

**Status:** frozen known-answer observer protocol; not executed. Run ID `amplitude-phase-position-collision-20261129`. Owner clarification: the apparent successive reorganization of field patterns might itself constitute motion of matter if particles are persistent field processes rather than material beads. This is a question, not a confirmed particle mechanism; the use of "virtual" is not a claim about virtual particles in perturbative quantum field theory. Preserve the earlier distinction among material transport, pattern continuity through local turnover, and intensity-only apparent motion.

Existing prior art: the collective vortex particle identity preregistration (blob 3c84624ed0a0bd961d7e344a3629761c2d8b2fc0) already allows membership turnover while macroscopic relations persist; the envelope/wake/attraction preregistration (blob 621cc5f9147dde4a3819e9fc2d3febe05e387cf8) owns native object identity and attraction and explicitly requires exact P2 recovery. Section 7 of the present report previously used phase winding to check common-reference invariance. Sections 20 and 23 establish a local intensity/centroid confound and a phase-mirror averaging control; they do not prove that the local reformation of a complete structure cannot be particle motion. P2 runtime gate remains open. This test is exclusively an elementary readout counterexample, not a collective observer calibration on P2, a trajectory generated by Core, or a proposed new field law. No native particle, force, transfer or conservation claim.

**Question and fixtures:** Can a complete squared-amplitude movie distinguish a prescribed moving phase defect from a fixed defect or from no defect? Use 17 by 17 open sampled sites (x,y integers 0..16); no periodic wrap, time evolution, or solver. Five ordered synthetic frames t=0..4, unit sample spacing. For all lanes use exactly the same positive amplitude envelope A=0.1+exp(-((x-(5.5+t))^2+(y-8.5)^2)/8). For stationary-vortex lane use unit complex direction of (x-5.5,y-8.5); moving-vortex lane use direction of (x-(5.5+t),y-8.5); null lane use constant complex direction (1,0). Conjugation sign s=+1 or -1 and common reference rotation alpha=0 or pi/3, applied identically at every site. Multiply by A. The zero of the underlying directional construction is at a half-integer point, never a sampled site. These are imposed snapshots, not a dynamic model. Read squared amplitude, its x centroid, and signed winding of the four directed edges of each elementary square. Sum atan2(cross,dot) around each square, divide by 2*pi and round to nearest integer. Independent known-answer oracle: the zero of the linear vector direction lies strictly inside exactly one elementary square for each vortex lane; for other squares the loop excludes the zero and must have degree zero. Constant-direction lane has zero winding. Conjugation flips the sign, common rotation and positive scaling leave the degree unchanged. This check is geometric, not another implementation of the angle sum.

**Frozen acceptance:** for all 5 frames, 3 lanes, 2 signs and 2 rotations (60 cases), require finite values, every unrounded winding within 1e-12 of an integer, and exact match of the complete winding array to the geometric oracle (including zero counts in null). Require pointwise squared-amplitude discrepancy from the prescribed A^2 <=1e-12 in every case; phase-even average of opposite-sign amplitude maps must match A^2 within the same bound, as each individually does. Require amplitude-centroid shift from t=0 to t=4 >3 cells in every lane, and vortex-square x shift exactly 0 or 4 in stationary or moving lanes respectively. Record all case coordinates, sign, rotation, centroid and detected defect counts/locations, max errors. A pass establishes non-identifiability of these prescribed phase configurations from squared amplitude alone; winding detects a known defect location but does not establish object identity, a causal path, material flux, self-maintenance or gravity. A fail retains the actual discrepancy. No fitting.

```javascript
const N=17,eps=1e-12;
const amp=(x,y,t)=>.1+Math.exp(-((x-5.5-t)**2+(y-8.5)**2)/8);
const lanes=["fixed","moving","null"],angles=[0,Math.PI/3],signs=[1,-1];
let maxI=0,maxW=0,maxEven=0;const rows=[],maps=new Map();
for(let t=0;t<5;t++)for(const lane of lanes)for(const s of signs)for(const alpha of angles){
 const cx=lane==="moving"?5.5+t:5.5,cy=8.5;
 const z=Array.from({length:N},(_,y)=>Array.from({length:N},(_,x)=>{
  const u=lane==="null"?1:x-cx,v=lane==="null"?0:s*(y-cy),h=Math.hypot(u,v),a=amp(x,y,t);
  return [a*(u*Math.cos(alpha)-v*Math.sin(alpha))/h,a*(u*Math.sin(alpha)+v*Math.cos(alpha))/h];
 }));
 const I=z.map(r=>r.map(([a,b])=>a*a+b*b));let M=0,X=0;
 for(let y=0;y<N;y++)for(let x=0;x<N;x++){const q=I[y][x],err=Math.abs(q-amp(x,y,t)**2);if(!Number.isFinite(q)||err>eps)throw Error("amplitude");maxI=Math.max(maxI,err);M+=q;X+=x*q;}
 maps.set(JSON.stringify([t,lane,s,alpha]),I);
 const defects=[];let total=0;
 for(let y=0;y<N-1;y++)for(let x=0;x<N-1;x++){
  const p=[z[y][x],z[y][x+1],z[y+1][x+1],z[y+1][x]];
  let w=0;for(let j=0;j<4;j++){const [a,b]=p[j],[c,d]=p[(j+1)%4];w+=Math.atan2(a*d-b*c,a*c+b*d);}
  w/=2*Math.PI;const k=Math.round(w),err=Math.abs(w-k),expected=lane!=="null"&&x===Math.floor(cx)&&y===Math.floor(cy)?s:0;
  if(!Number.isFinite(w)||err>eps||k!==expected)throw Error("winding");
  maxW=Math.max(maxW,err);if(k!==0)defects.push([x,y,k]);total+=k;
 }
 rows.push({t,lane,s,alpha,centroid:X/M,defects,total});
}
for(let t=0;t<5;t++)for(const lane of lanes)for(const alpha of angles){
 const p=maps.get(JSON.stringify([t,lane,1,alpha])),m=maps.get(JSON.stringify([t,lane,-1,alpha]));
 for(let y=0;y<N;y++)for(let x=0;x<N;x++){const e=Math.abs((p[y][x]+m[y][x])/2-amp(x,y,t)**2);if(e>eps)throw Error("even");maxEven=Math.max(maxEven,e);}
}
for(const lane of lanes)for(const s of signs)for(const alpha of angles){
 const a=rows.find(r=>r.t===0&&r.lane===lane&&r.s===s&&r.alpha===alpha),b=rows.find(r=>r.t===4&&r.lane===lane&&r.s===s&&r.alpha===alpha);
 if(!(b.centroid-a.centroid>3))throw Error("centroid shift");
 if(lane!=="null"&&b.defects[0][0]-a.defects[0][0]!== (lane==="moving"?4:0))throw Error("defect shift");
}
console.log(JSON.stringify({cases:rows.length,maxI,maxW,maxEven,rows,verdict:"PASS"}));
```

**Next gate:** run exactly the frozen harness, retain the result and analytic oracle before advancing. Preserve all P2 prerequisites; no reinterpretation of a prescribed moving pattern as a spontaneously moving particle. ClickUp mode unsynchronized; no task priority decision or private material in this fixture.

## 25. Amplitude-matched observer collision: executed receipt (v0.10.1)

**Status:** PASS of frozen known-answer screen, 2026-11-29. Protocol commit `6d17f4d0bfcf949b45b0a1ca9a17af759d5fc489`, Section 24, run `amplitude-phase-position-collision-20261129`. Executed the frozen harness in isolated ECMAScript V8 binary64, replacing only the final console output adapter with text. 60/60 cases passed; all 15,360 elementary-square winding comparisons matched the geometric oracle (256 per case). No thresholds changed. Max squared-amplitude error 4.440892098500626e-16, max winding-to-integer error 4.417437057588218e-17, max phase-even intensity error 2.220446049250313e-16.

**Machine-readable receipt:** grouped losslessly by frame and lane. The four centroid columns correspond in order to (sign=+1, rotation=0), (+1,1.0471975511965976), (-1,0), (-1,1.0471975511965976). Each non-null case returned exactly one defect at integer square coordinates (defect_x,defect_y) with winding and total equal to the sign. Null cases returned empty defects and total 0. No other defects. This reconstructs all sixty rows.

```csv
t,lane,c_pos_0,c_pos_rot,c_neg_0,c_neg_rot,defect_x,defect_y
0,fixed,5.854872140346746,5.854872140346747,5.854872140346746,5.854872140346748,5,8
0,moving,5.854872140346746,5.854872140346747,5.854872140346746,5.854872140346748,5,8
0,null,5.854872140346747,5.854872140346747,5.854872140346747,5.854872140346747,,
1,fixed,6.71203301668857,6.712033016688571,6.71203301668857,6.712033016688571,5,8
1,moving,6.712033016688569,6.712033016688571,6.712033016688569,6.712033016688569,6,8
1,null,6.71203301668857,6.712033016688569,6.71203301668857,6.712033016688569,,
2,fixed,7.570597390878321,7.570597390878324,7.570597390878321,7.570597390878323,5,8
2,moving,7.570597390878323,7.5705973908783255,7.570597390878323,7.570597390878321,7,8
2,null,7.570597390878321,7.570597390878323,7.570597390878321,7.570597390878323,,
3,fixed,8.429402609121668,8.429402609121668,8.429402609121668,8.429402609121668,5,8
3,moving,8.429402609121668,8.429402609121672,8.429402609121668,8.429402609121668,8,8
3,null,8.429402609121668,8.429402609121668,8.429402609121668,8.429402609121668,,
4,fixed,9.287966983311419,9.287966983311419,9.287966983311419,9.287966983311419,5,8
4,moving,9.287966983311417,9.287966983311419,9.287966983311417,9.287966983311419,9,8
4,null,9.287966983311419,9.287966983311419,9.287966983311419,9.287966983311419,,
```

**Independent mathematical oracle:** multiplication by positive amplitude and uniform unit phase rotation cannot change the degree of the mapped loop about zero. The unnormalized affine vector (x-cx,y-cy) maps each unit square to an axis-aligned unit square translated by (-cx,-cy); the only square containing the origin has lower corner (floor(cx),floor(cy)). The other loops exclude zero. The directions traced along the straight affine edges change continuously through angles of magnitude below pi, because no edge intersects zero. Thus principal directed phase increments recover +1 for the containing square and zero elsewhere. Conjugation reflects the loop and reverses the sign. Constant direction maps every loop to a single direction with degree zero. The prescribed positive amplitude makes the intensity identical across all three lanes by construction, independently of the winding calculation. This is a geometric known-answer check, not a proof of natural defect dynamics or a formal-prover run.

**Narrow verdict:** the intensity centroid advances about 3.433 cells in every case; the defect advances zero cells, four cells, or is absent, depending on the prescribed configuration. Therefore even a complete intensity-only movie, including its phase-even diagnostic, cannot uniquely identify the underlying phase-defect displacement in this input class. A readout of phase winding discriminates the elementary known locations under these controls. The pattern was imposed, not evolved. A conserved winding count and a sequence of positions alone do not establish persistent particle identity, actual causal transport, collective repair, energy or mass conservation, attraction, or physical gravity.

**Impact and next gate:** supports Sections 19-23 as observer limitations, adds a constructive non-identifiability example without treating reformation of a complete pattern as necessarily illusory. Owner's clarified field-process hypothesis remains open; compatible in principle with the registered collective-turnover variant, not evidence for it. Actual P2 collective observer audit, self-maintenance and attraction still belong to their existing programme after exact runner/RNG recovery; this known-answer screen neither replaces nor advances its locked stages. No Core code, equations, whitepapers, dependency or production changes. No full repository suite or CI run. ClickUp mode unsynchronized. Next: return to the owning P2 technical recovery gate or use these readout controls only in an explicitly frozen, non-overlapping observer protocol; no physical mechanism selection from this receipt alone.

## 26. Consecutive historical phase-defect continuity readout (v0.11.0)

**Status:** frozen protocol, not executed. Run ID `historical-spacetime-winding-20261129-seed23`. The P2 exact-runtime recovery remains blocked (1ed90b08dfbee2a94aee52407418c7d3be6a8304). A current read of the original P2 runtime metadata supplies version numbers but no OS, compiler or binary provenance; the isolated runtime inventory still has CPython 3.13.5, NumPy 2.3.5, SciPy 1.17.0, no installed 3.11/3.12. Do not weaken the historical P2 RNG gate. Instead use the independently recovered and already byte-replayed **distinct historical 2025** trajectory in Sections 1–8, as an observer-only diagnostic. This is not the P2 collective baseline, a new mechanism, a stable-particle identification, or a gravity test. The historical trajectory is known to amplify without bound (Section 3), and its amplitude-maximum-triggered Phi injection is retained unchanged. Current source pin: companion blob 8ec8114420ca4ca67e43e0fc667ec01d1b781dc0, SHA-256 a6cc5a8a1e83444c8256ccd5bd6dae6071717f25624ff33ebc3e3d0ac89730da. Run the exact companion, requiring all four archived array hashes, inserting a read-only callback at the unique pre-particle-injection line for consecutive post-evolution steps 1 through 16 inclusive. No RNG draw, update, seed, mask or feedback is changed. Full replay is only a provenance check; measure the 15 early intervals, selected before execution and not a stability claim.

**Question:** Can the known-answer phase winding readout distinguish unchanged winding squares from nontrivial lateral phase-defect connections between consecutive natural historical snapshots? A phase defect is a signed integer winding of the sampled complex field, not a labeled material particle. Construct principal link angles on the two periodic spatial axes and between successive sampled frames. On a cube, the six oriented plaquette windings must sum to zero (discrete telescoping of edge angles), provided there is no undefined phase or ambiguous branch tie. This is a geometric accounting identity, not a physical conservation law or a proof of continuous trajectories between frames. Count cubes with two unit face crossings: vertical only (top/bottom), one temporal and one spatial side (turn), two spatial sides (side), and nonzero other cubes (complex). No arbitrary assignment of individual identities through complex cubes. Counts describe a discretely sampled phase configuration; no inference of physical transport, stable collective, energy, gravity, or continuous-time path.

**Frozen checks:** for both signs of a known fixed and one-cell moving vortex on a 17x17 grid, and the constant-phase null, independently confirm interior spatial winding positions (5,8) and (6,8) when applicable, no fixed interior side crossings, nonzero moving interior side crossings, and zero null activity. Use the same positive amplitude envelope and phase direction as Section 24 at t=0,1. Periodic seam artifacts excluded from the synthetic location check (one-cell interior slice); full cube closure is still checked. For historical samples require finite nonzero magnitudes, phase link margin from absolute pi > 1e-10, integer residual <= 1e-10, exact equality of integer winding arrays from independently computed wrapped-angle-difference links versus conjugate-product links, exact cube closure, and full four-array historical hashes. No minimum historical lateral activity asserted: a zero count, ties, or failed check must be retained rather than retuned. Report per interval winding positive/negative counts at both endpoints, cube-class counts, max integer residual, min branch margin, min amplitude. No persistence or particle criterion. This does not bypass the P2 collective/attraction ownership gate. No production, private-system or equation change; ClickUp unsynchronized.

**Executable adapter (Python 3, NumPy and SciPy already available in isolated replay environment):**

```python
import hashlib, json, pathlib, sys
import numpy as np
from collections import Counter

eps = 1e-10
def wrap(a):
    return (a + np.pi) % (2*np.pi) - np.pi

def audit(a,b):
    if not (np.isfinite(a).all() and np.isfinite(b).all()):
        raise AssertionError("nonfinite")
    amin = float(min(np.abs(a).min(), np.abs(b).min()))
    assert amin > 0
    a,b = a/np.abs(a),b/np.abs(b)
    def links(z,v,method):
        pairs = [(z,np.roll(z,-1,1)),(z,np.roll(z,-1,0)),
                 (v,np.roll(v,-1,1)),(v,np.roll(v,-1,0)),(z,v)]
        if method == 0:
            return [np.angle(np.conj(p)*q) for p,q in pairs]
        return [wrap(np.angle(q)-np.angle(p)) for p,q in pairs]
    def faces(ls):
        x0,y0,x1,y1,t = ls
        xy0 = x0+np.roll(y0,-1,1)-np.roll(x0,-1,0)-y0
        xy1 = x1+np.roll(y1,-1,1)-np.roll(x1,-1,0)-y1
        xt = x0+np.roll(t,-1,1)-x1-t
        yt = y0+np.roll(t,-1,0)-y1-t
        f = np.stack([xy0,xy1,xt,yt])/(2*np.pi)
        w = np.rint(f).astype(np.int64)
        return w, float(np.max(np.abs(f-w)))
    L=links(a,b,0); margin=float(min(np.pi-np.abs(q).max() for q in L))
    assert margin > eps
    w,e=faces(L); other,e2=faces(links(a,b,1))
    assert max(e,e2)<=eps and np.array_equal(w,other)
    xy0,xy1,xt,yt=w
    f=np.stack([-xy0,xy1,np.roll(yt,-1,1),-yt,-np.roll(xt,-1,0),xt])
    assert np.all(f.sum(axis=0)==0)
    n=np.abs(f).sum(axis=0); temporal=np.abs(f[:2]).sum(axis=0)
    classes=np.zeros(n.shape,dtype=np.int64)
    classes[(n==2)&(temporal==2)]=1
    classes[(n==2)&(temporal==1)]=2
    classes[(n==2)&(temporal==0)]=3
    classes[(n!=0)&(n!=2)]=4
    counts=[int(np.count_nonzero(classes==k)) for k in range(5)]
    assert sum(counts)==a.size
    summary=dict(positive0=int((xy0>0).sum()),negative0=int((xy0<0).sum()),
                 positive1=int((xy1>0).sum()),negative1=int((xy1<0).sum()),
                 idle=counts[0],vertical=counts[1],turn=counts[2],
                 side=counts[3],complex=counts[4],max_integer_error=max(e,e2),
                 min_branch_margin=margin,min_amplitude=amin)
    return summary,w,classes
y,x=np.indices((17,17))
for s in (1,-1):
    for lane in ("fixed","moving","null"):
        def frame(t):
            cx=5.5+t if lane=="moving" else 5.5
            z=(x-cx)+1j*s*(y-8.5) if lane!="null" else np.ones(x.shape,complex)
            return (.1+np.exp(-((x-5.5-t)**2+(y-8.5)**2)/8))*z/np.abs(z)
        r,w,cl=audit(frame(0),frame(1))
        interior=np.s_[1:-1,1:-1]
        for j in (0,1):
            expect=np.zeros((17,17),dtype=int)
            if lane!="null": expect[8,5+(j if lane=="moving" else 0)]=s
            assert np.array_equal(w[j][interior],expect[interior])
        lateral=int(np.isin(cl[interior],[2,3,4]).sum())
        assert (lateral>0) if lane=="moving" else (lateral==0)
        if lane=="null": assert r["idle"]==289
        print("CONTROL",json.dumps(dict(lane=lane,sign=s,interior_lateral=lateral,**r)),flush=True)
rows=[]; prev=None
def capture(t,z):
    global prev
    if t>16: return
    if prev is not None:
        r,_,_=audit(prev,z)
        rows.append(dict(start=t-1,end=t,**r))
    prev=z.copy()
src=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=="a6cc5a8a1e83444c8256ccd5bd6dae6071717f25624ff33ebc3e3d0ac89730da"
needle=b"    particles = (amp > 0.12)"
assert src.count(needle)==1
exec(compile(src.replace(needle,b"    capture(i+1,psi)\n"+needle),"historical_replay.py","exec"),{"capture":capture})
assert len(rows)==15
print("RESULT",json.dumps(dict(rows=rows,verdict="PASS")),flush=True)
```

Reproduce with one-thread environment variables and `python -I -B probe.py replay.py`; exact historical source is the companion specified above. The callback is read-only and carries the original source through all 1000 historical steps. Record actual outputs including any failure before selecting another scientific step.

## 27. Consecutive historical phase-defect continuity readout: executed receipt (v0.11.1)

**Status:** PASS of the frozen observer-only protocol, 2026-11-29. Run `historical-spacetime-winding-20261129-seed23`; protocol commit `c902b8fe1decafd7d7a1b61741fc15ce71da9107`. Local isolated Linux CPython 3.13.5, NumPy 2.3.5, SciPy 1.17.0; command `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -I -B probe.py replay.py`; exit 0. Exact copied original runner SHA-256 a6cc5a8a1e83444c8256ccd5bd6dae6071717f25624ff33ebc3e3d0ac89730da; probe SHA-256 72e42f6d730e7a44fd5609bb04fb279873fea2c6cc5ae2c7388cc006a8631b16. Temporary isolated scratch, no dependencies installed, no repository checkout, no host/live Grid operation. The original source hash and all four original array hashes passed: steps 746fe3acf26d52e4ff309aaa2b8daf9e2294cd8754396a7b817733963df192fc, old 91cd3da41c8eb75c7e8305a67da0d152abb3a958300aabc0e1e1feecf307b878, new 7ccb5c0febfc8c67e5d37f8468a8c5dde680bd518d41d8c1423cb45abcfeb38f, maxima 0bc4758a0c0ed0eec64a59ac9061418208d0b1325cf19e1e395a739cb4714db8. Thus the read-only callback did not change those retained historical observables.

**Known-answer controls:** six of six passed. Columns and exact values:
```csv
lane,sign,interior_lateral,positive0,negative0,positive1,negative1,idle,vertical,turn,side,complex,max_integer_error,min_branch_margin,min_amplitude
fixed,1,0,2,2,2,2,285,4,0,0,0,2.8271597168564594e-16,0.12532398649154652,0.1000000001237819
moving,1,2,2,2,2,2,283,2,4,0,0,2.8271597168564594e-16,0.12532398649154652,0.1000000001237819
null,1,0,0,0,0,0,289,0,0,0,0,0.0,3.141592653589793,0.10000000012378191
fixed,-1,0,2,2,2,2,285,4,0,0,0,2.220446049250313e-16,0.12532398649154652,0.1000000001237819
moving,-1,2,2,2,2,2,283,2,4,0,0,2.220446049250313e-16,0.12532398649154652,0.1000000001237819
null,-1,0,0,0,0,0,289,0,0,0,0,0.0,3.141592653589793,0.10000000012378191
```
Periodic seam contributions are retained in full counts but excluded from the synthetic interior location assertion, as frozen. The intended signed interior winding and its prescribed zero/one-cell displacement were recovered.

**Complete historical rows:** all 15 consecutive intervals passed independent principal-angle vs normalized-complex-link winding equality, finite nonzero sample amplitudes, branch-margin and integer-residual gates, and exact oriented face closure in all 245760 cubes. No exclusions or threshold changes.
```csv
start,end,positive0,negative0,positive1,negative1,idle,vertical,turn,side,complex,max_integer_error,min_branch_margin,min_amplitude
1,2,2294,2294,1967,1967,11319,3519,1463,72,11,3.5339496460705744e-16,0.0001264795744781999,0.00016947651436288104
2,3,1967,1967,1691,1691,12145,3119,1073,44,3,3.5339496460705744e-16,0.0001264795744781999,0.0002633259213296562
3,4,1691,1691,1483,1483,12775,2757,820,25,7,3.5339496460705744e-16,0.00023704156436377133,0.0003833012877983232
4,5,1483,1483,1310,1310,13198,2424,733,26,3,3.5339496460705744e-16,1.1423395235965472e-05,0.0003833012877983232
5,6,1310,1310,1176,1176,13578,2188,590,25,3,3.3306690738754696e-16,1.1423395235965472e-05,0.0003510721120480789
6,7,1176,1176,1031,1031,13867,1915,584,18,0,3.5339496460705744e-16,3.3490833627247696e-05,0.00027193291292730896
7,8,1031,1031,941,941,14177,1749,444,13,1,3.5339496460705744e-16,2.0966632123364803e-05,0.00022841010915296747
8,9,941,941,839,839,14366,1554,452,12,0,3.3306690738754696e-16,2.0966632123364803e-05,0.00022841010915296747
9,10,839,839,768,768,14596,1433,344,9,2,3.3306690738754696e-16,0.00016528875067756132,0.0004197366300328062
10,11,768,768,703,703,14728,1299,338,16,3,3.3306690738754696e-16,0.0010914698097668207,0.0005670948866849657
11,12,703,703,644,644,14895,1212,268,8,1,3.5339496460705744e-16,2.9691457448244307e-05,0.00035330029523973107
12,13,644,644,580,580,15002,1079,288,14,1,3.5339496460705744e-16,2.9691457448244307e-05,0.00035330029523973107
13,14,580,580,537,537,15146,1009,216,13,0,3.3306690738754696e-16,0.00024935513175705637,0.0010679110286027898
14,15,537,537,506,506,15219,929,228,8,0,3.5339496460705744e-16,0.0005830559711448302,0.0008783475973567178
15,16,506,506,481,481,15309,905,164,6,0,3.5339496460705744e-16,0.0005830559711448302,0.0008783475973567178
```
Total cube classes in that order: 210320, 27091, 8005, 309, 35. These are counts of space-time sampling cubes, **not counts of distinct particles or tracked identities**. All 15 intervals contain lateral connections; complex cells are retained without arbitrary path assignment. Maximum integer residual 3.5339496460705744e-16; minimum branch margin 1.1423395235965472e-05 rad, above frozen 1e-10; smallest sampled amplitude 0.00016947651436288104, nonzero. Positive and negative winding counts both decline from 2294 to 481 between steps 1 and 16. Total absolute winding count falls from 4588 to 962 (3626 fewer), not evidence of a stable object population.

**Independent check and interpretation:** each oriented principal link appears on two faces of its enclosing cube with opposite signs, so the real face sums telescope before rounding. Exact integer face closure verifies arithmetic consistency of the sampled links rather than dynamical conservation of matter. The second angle-link construction and known positions in the prescribed controls test implementation equivalence and detection correctness independently of the natural run. The two constructions share the same sampled fields and principal-branch convention. Lateral phase-defect connections are observed on an evolving historical trajectory, not solely on imposed toy snapshots. This advances the readout from Section 25 into a reproduced historical simulation; the initial random phase field and legacy update generated the changing patterns without prescribed defect positions. The observed disappearance/change of defects and ambiguous connections prevent identifying a stable particle, attributing a unique identity, or claiming net directed transport. Temporal aliasing/interpolation, resolution, source/dissipation and the historical runaway trajectory remain limitations. The reported counts do not measure actual spatial mass flow, conserved energy, or attraction. The P2 exact-runtime gate and its separate collective identity and attraction programme remain unresolved; the historical 2025 replay cannot substitute for them. No Core law, code, whitepaper, production state, dependencies, or full repository test/CI changed or run. ClickUp mode unsynchronized. Next: return to P2 recovery; retain this measured readout as a candidate diagnostic, not permission to infer motion of matter or run new object-level experiments before their gates.

## 28. Fundamental-interaction historical provenance and owner constraints (v0.11.2)

**Status:** retrospective continuity restoration; evidence cutoff 2026-11-29. Programme membership: standalone historical rotation/observer replay. No new experiment or mechanism selected. Two connector interruptions reported RemoteProtocolError (server disconnected without sending a response); subsequent branch/report readbacks confirmed unchanged Section 27 commit. This does not establish a general GitHub outage. The prior conversation's historical retrieval and owner direction are restored here.

**Owner hypothesis/constraint:** A persistent field process may constitute matter even when its constituents turn over. Skyrmion-like organization is a candidate analogy. An independent field may be needed but must not be added merely to fit an expected label. All four fundamental interactions remain eventual comparison targets. Preliminary agent hypothesis: phase of Psi and a scalar such as Phi could define an orientation observer; suggested kappa and mu roles are conjectures. Neither a constructed three-component orientation nor phase winding establishes magnetism. Existing fields, a new coupling between them, an independent directional/gauge degree of freedom, and the null of no corresponding effect remain distinct unranked variants.

**Public historical evidence, pinned at Section 27 commit unless specified:**
- `whitepapers/2-cosmology/hypotheses/39-cosmo-hyp-four-forces-hadrons.md`, blob 11249d68dd6eda556a2f30b9b6625f21f7098ab5: proposed Phi deformation as gravity, diffusion as short-range binding, destructive resonance/core collapse as decay, composite vortices as particle candidates. The numbered list lacks an explicit electromagnetic mechanism. The document explicitly warns that stable N>=3 composites were not consistently observed in tested Eq-11 simulations.
- `whitepapers/2-cosmology/extensions/02-cosmo-ext-unified-psi-scale.md`: historical Omnispectrum proposal, not verified electromagnetism. `whitepapers/2-cosmology/extensions/03-cosmo-ext-lineum-standard-model.md`, blob 2ee576141018173a8cc397a92ba5b066876b9d40: proposed electricity and directional-stress magnetic analogy, with later negative-result boundaries. `whitepapers/2-cosmology/hypotheses/30-cosmo-hyp-lineum-vs-standard-model.md`, blob 4be552a792f5db66df52810bbc22698a6e19aa21: diffusion-confinement hypothesis and multivortex stability falsification target. `whitepapers/2-cosmology/extensions/04-cosmo-ext-vortex-rigidity.md`, blob 938ee11afa280c16f30b3983d97f54f9f9173430: early phase-locking results explicitly deprecated for current Eq-11.1; records open-vacuum composite survival and scaling failures. Large extensions reviewed only in relevant excerpts, not every embedded experiment.
- `research/foundations/lineum-vortex-chirality-parity-existing-hypothesis-audit.md`, blob 8eb7ff8a82099017fc05bbb5a048b56868ea1f98: historical spinor falsification label, proposed vector-gauge successor, missing exact Track D equation/runner/results. `research/foundations/lineum-vortex-chirality-path-discriminator.md`, blob 0dbe638072eb3de0e2ece619e31ee9d3eca98fb1: failed achiral-null gate; sub-grid localization passed only in analytic renderer. Do not duplicate or reopen those studies on partial evidence.
- Newly recovered exact historical provenance: closed unmerged PR #3 (232 commits), commit 9dbdbd328caad80ed36cc8f9435927fb95a79c5d, author timestamp 2026-03-25T09:35:13Z, title "Docs: Conclude Track C topology (Spinor falsification) and authorize Track D (Vector Gauge Field)". Actual changed-file list: portal/package.json (+1/-1), whitepapers/1-core/experiments/validation/hydrogen_wave_core.md (+42/-40), whitepapers/3-ontology/hypotheses/25-ontology-hyp-philosophical-armory.md (+5/-0). Diffs concern version metadata, hydrogen report formatting, and an exotic-particle speculative paragraph/time calibration caveat, respectively. No implementation of the titled vector gauge field in this commit. It establishes a historical decision label, not a spinor reproduction receipt or proof of a gauge mechanism. Other historical commits not excluded.

**Narrow verdict:** existing historical proposals do not establish the four interactions. Cohesion alone is not strong interaction, decay alone is not weak interaction, and directionality alone is not electromagnetism. Sections 23, 25 and 27 constrain intensity-only observers without establishing stable identity or force laws. Before mechanism selection recover the exact owning prior art, compare directional response, source behavior, range, symmetries and conservation/transition observables, and complete current empirical and cross-research comparisons. Root programme, all historical branches, complete current solver, counterpart primary evidence, and full empirical comparison remain not_yet_compared for this four-force decision. P2 particle and attraction studies still require exact archived RNG/runtime recovery. No new Core law, code, whitepaper, deployment or CI change. ClickUp mode unsynchronized; no task priority assertion. No third-party material incorporated.

**Next permitted step:** retrieve actual historical Track D changed paths and commit evidence via read-only PR #3 history, compare against owning chirality audit reopen conditions, retain bounded gaps. Do not choose a new field or run an object-level experiment before the applicable scientific and programme continuity gates. Section 27 P2 recovery remains an independent outstanding gate.

## 29. Historical directional-field hypothesis retrieval (v0.11.3)

**Status:** bounded public historical provenance audit, evidence cutoff 2026-11-29. No numerical experiment, mechanism selection, or current implementation conclusion. Programme membership remains standalone. Predecessor Section 28 committed at 96bf4dc319aebc960a70554c66c1f36808ba079f before this retrieval.

Read-only PR #3 commit enumeration: pages 1-3 contain 100, 100, 32 commits. The exact Track C/D marker 9dbdbd328caad80ed36cc8f9435927fb95a79c5d is entry 5 of page 2 (entry 105 overall, one-based). The subsequent 127 titles were examined; none explicitly reports a vector-gauge implementation. This is a title screen, not proof of absence. Relevant actual diff lists were inspected at d49820a4c173ff5d2adfad1b15afbc979d24b167 (March 27 historical todo update), de594ddda0640c387c422f9a3e937be3f81fc228 (March 29 packaging), 4de09e9996708b18b4b463f5ae8e3e7b62243871 (equation documentation), and 56baf67b82c0a280ce1711eac18953e7f90741bc (April 14 equation history). No explicit Track D implementation identified in the selected changed-path/patch screen; not all 127 full diffs were audited. Complete recursive trees at marker, March 29 packaging, and unmerged PR head d15e60d26e181aed39a55ab60e1ea413dba5904d returned 1597, 1599, 1650 entries, all untruncated (tree SHAs 3dcedc7158237f1cd0bb6d67c7d0c5ee1578fb8d, 1b975b1cb621fc6988a817a24e74ed8ef9c2be6e, 4b5286144494990af43ef9e083c1009d39c431bf respectively). Canonical-at-that-ref lineum_core/math.py blob unchanged between marker and packaging (24cd0cf0f56dea69e33a954568742686b1c55413), differs at PR head (d0c3a7e8ba04757a070195f5b3dc00520a33df1a). Filename screening outside scratch found no gauge/spinor/magnetically named artifact; does not exclude implementation inside generically named files. No old branch checkout, scratch retrieval or historical solver execution.

**Material newly retrieved prior art:** immutable historical `todo.md` at marker commit, blob b4c7b81383d7e65f4bb859e817959ff77df2e9b0, 2079 lines. Used only as archival hypothesis provenance, not current backlog. Six matching text lines for Track C/D, vector gauge, spinor falsification, skyrmion, gauge field, magnetic field. Lines 1150-1153 explicitly propose an axion-electrodynamics analogy: Phi as a pseudoscalar-like candidate coupled to emergent vector formations derived from the Psi phase (spin-aura expression curl(grad(arg(Psi)))); suggested observable is amplification of ordered vortex/magnetic-like formations by macroscopic Phi oscillations, plus a speculative aggregation analogy. This is a historical proposed test, not a retained successful run. External source cited by that old text was not independently audited here; no external material or physical validation imported.

A distinct old Eq-8 proposal at lines 1705-1706 and repeated at 1900-1901 interprets background-fluid velocity as an analogue vector potential, its curl as a magnetic-like quantity, and an anchored rotor response as a spin-coupling analogue. Its asserted equivalences are historical claims, not demonstrated here. Lines 1749-1753 explicitly leave native topological phase coefficient, rotor inertia and collective-mode separation pending; the old document already invokes skyrmion topology as an analogy, not a native derivation. A repeated pending passage occurs at 1943-1947. The historical claim of spinor validity conflicts with the later falsification label, and the recovered material does not settle that conflict. Distinguish derived phase circulation from independently evolving directional state, and distinguish an observer definition from a dynamical coupling.

**Impact:** this recovers two distinct historical candidate families relevant to the owner's current question about existing fields versus a new field: Phi/phase-vortex coupling and fluid-velocity/vorticity analogy. Retain the independent vector-gauge extension as unresolved, not proven or rejected by the filename/title search. The exact Track D equation, implementation, executable receipt and independent verifier still not recovered. The owning chirality audit's reopen gate remains unmet. The empirical comparison, complete historical source audit, counterpart primary evidence, and P2 recovery remain open; no new mechanism selected. Preserve prior negative results. No Core code, equations, whitepapers or deployment changed; no new experiment or full suite/CI executed. ClickUp mode unsynchronized.

**Next gate:** inspect the exact historical solver blobs and equation text at the three pinned states for the proposed directional variables and coupling operations; audit the recorded phase/vorticity observer separately from actual back-reaction. Do not equate absence in a bounded historical snapshot with impossibility in the current field set. Recover owning programme requirements before any new mechanism experiment; keep the exact P2 runtime gate unchanged.

## 30. Historical solver directional feedback audit (v0.11.4)

**Status:** bounded static implementation/provenance audit; evidence cutoff 2026-11-29. Section 29 was committed at d8719f110e6309fdc64092c3fb00a5ede42d8666 before retrieval. No numerical experiment, new mechanism, field assignment or current solver verdict.

**Source pins and readback:** complete historical lineum_core/math.py at 9dbdbd328caad80ed36cc8f9435927fb95a79c5d and de594ddda0640c387c422f9a3e937be3f81fc228, both blob 24cd0cf0f56dea69e33a954568742686b1c55413, 555 split lines, independently confirmed equal UTF-8 text. At unmerged PR #3 head d15e60d26e181aed39a55ab60e1ea413dba5904d, blob d0c3a7e8ba04757a070195f5b3dc00520a33df1a, 605 split lines. Read both unique full implementations including NumPy and PyTorch paths. Reviewed the full older equation-history document (whitepapers/1-core/02-core-equation.md, 6d9dc2f435ba9fa632308ef6aa0abad0cebbf2b8); it describes scalar Phi responding to intensity, static kappa and the mu memory multiplier. The later equation-history blob 64f8341551d5737a6eb4919030bbb85a4b50380c was retrieved and screened for directional terminology, not exhaustively audited. Its line 671 explicitly labels electromagnetic mapping open/unverified; line 344 describes historical flow-vector diagnostics and wake channels. Those prose claims are not reproduced here.

**Actual historical computation, not a physical identification:** in both unique solver blobs, the input state contains complex Psi and real Phi, kappa, mu plus an optional external scalar delta used in amplitude-gradient computation. Returned physical state contains Psi, Phi, kappa, mu (plus telemetry on PyTorch). No additional independently evolved vector potential, background velocity, spinor, circulation, or phase-gradient state is returned or read as a separate degree of freedom in these two implementations. The additive complex source from Phi is b = d*kappa*(1+mu)*(D0 Phi + i D1 Phi), followed by b/(1+abs(b)/10). D0/D1 denote the actual array-axis gradient components; no spatial vector convention assumed. Default d=-0.004. The other local interaction is a real coefficient times Psi, with magnitude soft limit: a=0.1*tanh(0.04*clip(Phi,0,10)*kappa*(1+mu)/0.1), term a*Psi/(1+abs(a*Psi)/10). Stochastic source and noise use exp(i arg(Psi)); they depend on local phase, not an explicit signed-circulation measurement. Diffusion mixes neighboring complex values with real kappa weights; PyTorch wave mode uses a scalar Fourier symbol and complex phase multiplier. Thus relative phase can affect amplitude by interference. Feedback to Phi reads post-propagation I=abs(Psi)^2 via energy-transfer or reaction update, and mu uses thresholded I when enabled. This is a genuine two-way coupling between fields, but not a separately identified phase-curl-to-Phi feedback term. The later solver adds escape fold/overflow, boundary and spectral telemetry behavior, not an independently evolving gauge field in the inspected code. Do not equate this narrow negative static finding with failure of an emergent effective directional response.

**Independent structural cross-check:** scan all lines in each pinned file for actual state reads/returns and directional keywords, then trace the assignments rather than relying on keyword absence. Marker/packaging NumPy state lines 203-208, source 228-244, diffusion 253, Phi feedback 259-271, mu 282, return 291; PyTorch state 333-337, source 361-372, wave 396, diffusion 473, feedback 483-504, return 517-521. Later-head NumPy corresponding lines 210-215, 235-251, 260, 266-278, 289, 298; PyTorch 340-344, 368-379, 412, 489, 499-509, 540, 563-567. Case-insensitive whole-word search for curl, vorticity, magnetic, spinor, gauge, vector_potential, phase_grad, velocity returned zero lines in each solver. This search is only corroboration; data-flow inspection supplies the bounded interpretation. The two repeated historical blobs are not independent experimental replicates.

**Observer boundary:** Section 29's historical curl(grad(arg(Psi))) proposal is not an explicit update term in either inspected solver. An important exact mathematical distinction is that for a twice continuously differentiable single-valued phase theta away from defects, curl(grad theta)=0 (commuting mixed derivatives). Nonzero closed-loop phase winding around excluded zeros/defects is consistent with that identity. The physical comparison is limited to public factual background: the PNAS article "Phenomenology of transition to quantum turbulence in flows of superfluid helium", DOI 10.1073/pnas.2302256121, describes quantized circulation associated with phase defects; University of Arizona College of Optical Sciences Opti 501 Questions & Answers (https://wp.optics.arizona.edu/opti501/questions-answers/) distinguishes electromagnetic potentials and magnetic field B=curl A. Retrieved 2026-11-29 via public search snippets for factual comparison only; no external source code, data, diagrams or expressive text copied, no claim of license to reuse protected material, full articles not audited. Matching a circulation observer does not establish Maxwell dynamics, independent gauge degrees, force response or charge. This audit leaves both derived and independent directional candidates open.

**Impact and next gate:** the old four-field solver has real reciprocal coupling and phase-sensitive evolution without explicit circulation feedback or a separate magnetic state. Historical Track D implementation and receipt remain unlocated; no global claim about all old branches. Current full solver audit, complete cross-programme intake and P2 exact-runtime recovery still open. Next perform a bounded source-level comparison of the current Core step's actual state and update path, including any independently evolving phase/current/connection variables and the scope of its test evidence; reconcile with existing chirality/collective identity reports before freezing any new experiment. No new field chosen or ruled out. No production, code, equation, whitepaper or dependency modification; full suite/CI not run. ClickUp mode unsynchronized. This is a documentary checkpoint, not a scientific numerical PASS.

## 31. Active Core directional feedback audit and symmetry constraint (v0.11.5)

**Status:** source-level audit and conditional algebraic consequence; evidence cutoff 2026-11-29. Section 30 committed at a4de242b2d089e3a8deb0ecf93a5b063459879cd before retrieval. No numerical experiment, new mechanism selection, or physical identification.

Read the full 782-line current lineum_core/math.py, blob bb877021810691223a0eb960a45493a2e351112a at the preceding commit. The input state in NumPy lines 345-350 and PyTorch lines 507-511 is complex Psi, real Phi/kappa/mu and optional external scalar delta. Returned state at 447-466 and 740-759 is Psi/Phi/kappa/mu plus telemetry. Dispatch at 762-773 uses explicit execution policy. The two-phase gradient components enter the additive complex Phi source at 383-386 and 537-540; the local interaction remains real times Psi (378-381, 535, 548-550). Neighbor diffusion uses real kappa weights (247-316, 395, 656). The PyTorch wave branch instead applies the Fourier multiplier exp(i*psi_diffusion*symbol*dt) at 575-588 with real symmetric symbol, optionally filtered and projected. Source/noise follows local phase (370-372, 545-546, 643-644). Post-propagation I=abs(Psi)^2 feeds Phi in either energy-transfer or reaction mode (397-424, 662-707); mu uses thresholded I (426-436, 709-719). Neither reads signed winding as an explicit variable. The real kappa map is passed through, not updated by Core. Full-file case-insensitive whole-word search for curl, vorticity, magnetic, spinor, gauge, vector_potential, phase_grad, velocity gave zero matching lines; independent assignment tracing above is the substantive evidence. Current changes relative to the historical implementations include explicit execution routing, safe angle handling, optional dt scaling of Phi diffusion, and telemetry. They do not add a separately evolving directional state to this step path.

**Conditional exact-arithmetic symmetry:** For the deterministic diffusion branch (NumPy or PyTorch), set disable_quantum_noise=true and drift_strength=0. Start two states (z,Phi,kappa,mu,delta) and (conj(z),Phi,kappa,mu,delta), with identical finite real auxiliary fields and real configuration, no externally different input and well-defined finite updates. Complex conjugation C(a+ib)=a-ib reverses signed phase winding wherever defined without changing pointwise magnitude. The zero-drift additive source vanishes. The local interaction is f(Phi,kappa,mu,abs(z))*z with f real; caps rescale by real magnitude factors; damping is real; the neighbor operator is a sum of real coefficients times differences of z. Every such operation commutes with C. Hence the two pre-transfer Psi values remain conjugates, and their I maps are identical. Phi reaction/transfer, diffusion, clamping/fold, and thresholded mu feedback are real functions of identical inputs, so Phi and mu remain identical. The final mode-transfer normalization is real, preserving the conjugate relationship. This gives induction for every subsequent step under the same conditions. The statement concerns exact arithmetic, not bitwise floating-point execution, singular phase observers or a general spatial mirror transformation. The deterministic reset criterion based on NaN and magnitude also does not select a handedness in the finite regime. This is an analytical consequence of the inspected update operations, not a measured native execution or formal proof-assistant result.

**Boundaries of that constraint:** (1) With nonzero drift the common additive complex b generally does not commute with C; for pre-source z and b, abs(z+b)^2-abs(conj(z)+b)^2=4*Im(z)*Im(b), even without any actual winding or transport. Earlier Sections 19-25 already identify this source/observer confound. (2) In the PyTorch wave path, conjugation changes the sign of i in the Fourier multiplier (equivalently the isolated real-even-symbol propagator's time sign); a forward wave step need not commute with C. Therefore differing post-propagation intensity is possible without an explicit winding feedback term, but not guaranteed for any particular initial state. (3) Identical scalar intensity does not mean identical phase/current organization, nor rule out direction-sensitive interactions involving an independently prepared probe. These distinctions preserve the candidate families without selecting a field or mechanism. The proof does not claim that a magnetic field exists or is impossible.

**Test evidence scope:** inspected source of tests/test_lineum_core_math.py (d1f097c6ef54b04aece7d2ff65e5409757ed6a99: basic diffusion, cap, shapes/finiteness), tests/test_lineum_core_noise_bypass.py (81af4e734fbdb0624940b5a9f28a8e36d93e1e3f: noise bypass), tests/test_wave_core.py (085e302e7c70c5dadcee45fe479bb70eaa8cd264: propagation, norm, golden validation, smoke), tests/test_wave_core_contract.py (54227e2393928c40de8a6b318a75476a877977a9: contract anchors), lineum_core/profiles.py (3a21be878bc61c7c8612c1040acf01c4d4869f90) and tests/test_core_profiles.py (36d8e56d6b5a10281e3b7b4ca0c43f13880c149e). The named RD0-C1 profile requires diffusion/LAP4/noise-off/reaction/no-mu and dt-scaled Phi diffusion, not a validated general wave or magnetic profile. None of these inspected tests asserts the above complete conjugate scalar-feedback comparison. No claim about every test in repository; none executed here.

**Cross-programme boundary:** re-read head, verdict, reopen triggers and relevant path-failure passages of the existing chirality audit (8eb7ff8a82099017fc05bbb5a048b56868ea1f98) and path discriminator (0dbe638072eb3de0e2ece619e31ee9d3eca98fb1), not their complete lineage. The exact historical Track C/D marker and paths recovered in Section 28 narrow the earlier provenance gap but do not recover an executable vector-gauge experiment or authorize its implementation. The prior charge-aware achiral control failed; sub-grid analytic localization passed; the complete path observer remains unvalidated and P2 application prohibited. Do not select a replacement null or reopen that separate negative-result lane here. Current finding is a bounded implementation/symmetry constraint, not a chirality/path verdict. Full external empirical and cross-repository primary comparison, broader root continuity intake, and P2 exact-runtime recovery remain open. No external material incorporated in this checkpoint.

**Next gate:** prepare the minimal existing-field control comparison only after the remaining relevant prior-art/ownership intake is satisfied: equal-amplitude conjugate phase states with drift disabled as the diffusion symmetry control, and distinguish isolated wave propagation and common-source effects before interpreting any scalar difference. This is a proposed verification target, not a frozen numerical protocol or authorization to launch an object-level experiment. No new field chosen or ruled out. No code, equations, whitepapers, deployment or dependencies changed. No numerical run or full tests/CI. ClickUp mode unsynchronized.
## 32. Exact non-winding wave interference counterexample (v0.11.6)

**Status:** bounded analytical known-answer result, evidence cutoff 2026-11-30. Previous Section 31 commit: 201204752ae1e5b50277bba2391c06ecd88550d6. No numerical experiment, full native-step verification, mechanism selection, or physical correspondence. Standalone historical rotation-observer programme.

**Question:** Can a forward wave step separate the intensity maps of initially conjugate states even when neither state has any phase winding? If yes, a scalar difference alone is not an identifying observation of vortex orientation.

**Exact source mapping:** lineum_core/math.py blob bb877021810691223a0eb960a45493a2e351112a at the preceding commit. The LAP4 kernel at lines 493-498 has centre -4 and four unit nearest neighbours; its Fourier symbol is lambda(kx,ky)=2 cos(kx)+2 cos(ky)-4. The isolated wave propagation at lines 575-588 multiplies each mode by exp(i*D*lambda*dt), with D=psi_diffusion. Consider only this periodic Fourier substep, without local source, low-pass filter, projection, PML, amplitude caps or scalar updates. This is a precisely stated mathematical restriction, not a claim that the whole native step is identical to it.

**Construction and derivation:** on an 8 by 8 periodic grid choose c(x,y)=cos(pi*x/2), A=1 and B=1/4 (dimensionless illustrative choices). Let z_plus=A+i*B*c and z_minus=A-i*B*c. They are conjugates with identical pointwise initial intensity A^2+B^2*c^2. The constant mode has lambda=0, while both nonconstant modes at kx=+/-pi/2, ky=0 have lambda=-2. Thus for theta=-2*D*dt, the propagated fields are w_plus=A+i*B*exp(i*theta)*c and w_minus=A-i*B*exp(i*theta)*c. Direct expansion gives

```text
I_plus  = A^2+B^2*c^2-2*A*B*sin(theta)*c
I_minus = A^2+B^2*c^2+2*A*B*sin(theta)*c
I_plus-I_minus = -4*A*B*sin(theta)*c
```

Since Re(w_plus) and Re(w_minus) are each at least A-B=3/4 at every site and every theta, both fields stay in the open right half-plane. Neither has a zero or nonzero closed-loop phase winding; the continuous cosine interpolation also has this property. Nevertheless choose D*dt=pi/4, so theta=-pi/2. Then w_plus=1+c/4 and w_minus=1-c/4. At x=0, the derived intensities are 25/16 and 9/16, difference 1. At x=2 the difference reverses, and at x=1 and 3 it vanishes. The spatial mean difference is exactly zero because the cosine has zero mean. Independent algebraic cross-check: resolve the cosine into the two Fourier exponentials, each with coefficient 1/2 and identical multiplier -i at this illustrative step; adding the constant yields the two real fields above, confirming the same intensity difference by direct squaring. No floating-point execution or formal proof assistant was used. This is an analytical counterexample, not an observed native run or a physical energy measurement.

**Interpretation:** wave propagation can turn relative phase into spatial intensity contrast without vortices, while preserving equal global squared norm in the isolated unitary substep. Since the scalar feedback in Section 31 reads intensity, a scalar contrast may arise from such ordinary interference if the particular feedback is sensitive to it. This result does not establish that Phi or Mu actually separate in a full Core trajectory, that a vortex transmits its orientation, that a protected object exists, or that a new field is necessary. It narrows the interpretation of a possible future comparison: a matched non-winding conjugate control is necessary alongside winding states, and a spatially integrated intensity alone can hide a local difference. The zero-drift deterministic diffusion symmetry of Section 31 is unchanged.

**Prior-art boundary:** complete historical chirality audit and path-discriminator reports at the preceding commit confirm the older geometric fixture was not a native Core trajectory. Its sub-grid localization passed in the analytic renderer; its charge-aware achiral control failed. This analytical witness neither repairs that separate programme nor requires its re-execution. The remaining cross-programme and public empirical intake gates are not declared complete; no private evidence is incorporated. No new field selected, no P2 use, no Core/whitepaper/deployment changes. Full suite and native numerical tests NOT RUN; ClickUp unsynchronized.

**Next permitted gate:** complete the remaining applicable prior-art and ownership intake, then freeze an existing-field experiment distinguishing deterministic diffusion, isolated wave propagation, full scalar feedback and additive common-source effects, with the exact non-winding witness above as a known-answer control. Do not select an object-level mechanism or advance to P2 before its independent gates.

## 33. Empirical comparison: direction-sensitive vortex observations (v0.11.7)

**Status:** bounded public factual source audit, 2026-11-30; predecessor 45b93df1a5ef44b5157335a6e3ffa7d56b214d95. No native numerical experiment, new mechanism, protocol freeze or physical equivalence. The following intake is limited to public facts, not reproduction of third-party technical material.

**Source and rights intake:** Sang Won Seo, Bumsuk Ko, Joon Hyun Kim and Y. Shin, "Observation of vortex-antivortex pairing in decaying 2D turbulence of a superfluid gas," Scientific Reports 7, 4587 (2017), DOI 10.1038/s41598-017-04122-9, https://pmc.ncbi.nlm.nih.gov/articles/PMC5496920/. Authors' 2017 copyright and CC BY 4.0 notice inspected at the public HTML source on 2026-11-30, including its third-party-material caveat. Read abstract, introduction, results, discussion and preparation/data-availability method. Supplement and raw observations not retrieved (data available on request); no request sent. No external files retained, no file hash available. Also D. V. Freilich et al., "Real-time dynamics of single vortex lines and vortex dipoles in a Bose-Einstein condensate," Science 329, 1182-1185 (2010), DOI 10.1126/science.1191224, https://pubmed.ncbi.nlm.nih.gov/20813949/; abstract and bibliographic record only, no redistribution grant established. Only factual paraphrase and citation permitted for this intake; no third-party figures, prose passages, data, code, experimental constants as Core parameters, or private evidence incorporated. Target public Core; no dependency, redistribution or derivative implementation. Any broader reproduction needs its own rights and scientific intake.

**Observed in the published experiments, not measured by Lineum:** Seo et al. used density minima for location and a velocity-sensitive optical scattering signal for circulation sign, checking direction reversal against vortices with signs known from motion. Nearby opposite vortices can give weak or canceled directional signals. At about half the critical temperature in their trapped sample, the reported nearest-neighbour sign-correlation statistic was approximately 0.4 versus the random reference 0.5. This is a statistical tendency, not evidence that every opposite-sign pair attracts. Freilich et al. report repeated core tracking, with both moving asymmetric dipole trajectories and stationary symmetric dipoles in a trap. The latter is a counterexample to treating free-space pair translation as a universal observable. Neither article tests Lineum.

**Model comparison and limitation:** Section 32 already gives an exact non-winding intensity contrast at fixed total squared norm. The external experiments distinguish core location from direction-sensitive flow and trajectory evidence; they also show why near cancellation, dissipation and confinement matter. Consequently a density-only readout or an aggregate count is insufficient for the current orientation question. The empirical observations motivate signed winding/phase-current and core trajectory measurements as distinct comparison dimensions, but are not evidence that Lineum has a physical velocity, that its squared norm is kinetic energy, or that its scalar feedback measures circulation. The existing wake/attraction and path-identity studies retain ownership of pair-interaction claims; no new pair protocol is selected here. The exact numerical values in the paper characterize its own experimental regime, not a Core acceptance threshold.

**Next gate:** the scoped public empirical comparison now has a primary experiment reference and a counterexample to universal translation. Complete remaining owning-report and cross-repository provenance intake before freezing the Section 32 existing-field control. Do not select or run a native object experiment on these observations alone. No new equations, fields, production, whitepaper or P2 work; no tests/CI executed. ClickUp unsynchronized. This is a source comparison checkpoint, not a numerical PASS.

## 34. Frozen native first-step non-winding control (v0.11.8)

**Status: PREREGISTERED, NOT RUN.** 2026-11-30; run ID rotation-nonwinding-native-step-20261130-v1. Scope deliberately restricted to implementation verification of the already-derived Section 32 witness and its first scalar writes; not the subsequent vortex/object-level experiment, long-time memory, or P2. The public field-native phase-cohesion fixture uses a different one-dimensional synchronization law, the collective/wake preregistration owns object identity and pair response, and the historical cross-question synthesis owns broad history discrimination. None supplies this matched first-step witness. The existing public wave tests cover norm, reversal, smoke and aggregate Mu validation, not the matched non-winding conjugate scalar-write comparison. No private source, paths or findings imported. Broader ownership/novelty gates remain open for the later object experiment.

**Source/environment:** public lineum_core/math.py at 15f54a3c80e7aa4cb65b5c2ca5958e2f630ab116, Git blob bb877021810691223a0eb960a45493a2e351112a. Extract exact UTF-8 lines 202-246, 282-343, 469-759 inclusive: for each range join lines with LF and append LF, then join ranges with LF. Expected length 16283 bytes; raw SHA-1 e05a5684e4747698f8569808f1270e7129829280. No modifications to extracted physics. Use existing isolated Python/NumPy/PyTorch CPU runtime; no checkout, dependencies installation, live process or deployment. Direct local raw-source retrieval failed DNS; authorized read connector supplied the pinned fragments. Only the device-selection policy is replaced by a CPU-only shim; invoke exact extracted _step_pytorch, not the entire repository/public dispatch. Record actual versions and exit status; no full-suite/CI claim.

**Frozen comparison:** 8x8, LAP4, one dt=1 step, uniform kappa=1, initial Phi=Mu=0, noise and drift off, no PML/filter/projection, fallback Phi reaction (no mode coupling), no Phi diffusion or relative Mu threshold. Two conjugate states per case; amplitude 1 and imaginary modulation 1/4, dimensionless. Five cases, ten native calls: wave with D=pi/4 and D=1/16, diffusion with D=1/16, constant wave and constant diffusion. The diffusion control uses a small explicit step rather than the larger unitary wave illustration. Full expected arrays from closed-form eigenmode algebra, not a second invocation of the native code: wave intensity separation max sin(2D) for nonconstant pair, diffusion and constant pair intensity separation zero; first Phi and Mu writes scale intensity by 0.1792 and 0.0049995 respectively. Uniform positive real part excludes phase zeros and winding. Freeze error tolerance 1e-12, pair sum tolerance 1e-10, min real >0.7, no cap/fold/NaN. Reject any failed gate rather than retune. This establishes only a first-step non-winding confound if successful, not direction-specific rotation or persistent memory. No simulation outcome yet.

**Executable method:** save the exact following Python block as verify_control.py (LF, final LF), raw runner SHA-1 ab5bd3ee92a696a8452917b8391de3046f82e361; invoke python verify_control.py verified_math_fragment.py. Output one JSON receipt; preserve all five rows and run/exit receipt in a following section of this same authoritative report before any new consequential action. If interrupted or a hash/import/gate fails, resume the same run ID and record the precise failure; do not broaden the test or change thresholds. Temporary workspace only, durable output location this report. Source and runner hashes must match before accepting an outcome.

```python
import hashlib, json, math, sys, platform
from pathlib import Path
from dataclasses import dataclass
from typing import Dict, Any
import numpy as np
import torch

src = Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(src).hexdigest() == "e05a5684e4747698f8569808f1270e7129829280"
assert len(src) == 16283
class CPU:
    @staticmethod
    def get_device():
        return torch.device("cpu")
ns = dict(np=np, torch=torch, dataclass=dataclass, Dict=Dict, Any=Any,
          ExecutionPolicy=CPU)
exec(compile(src, "verified_math_fragment.py", "exec"), ns)
torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
N = 8
c0 = np.tile([1., 0., -1., 0., 1., 0., -1., 0.], (N, 1))
cases = [
    ("wave_peak", "wave_baseline", math.pi/4, False),
    ("wave_small", "wave_baseline", 1/16, False),
    ("diff_small", "diffusion", 1/16, False),
    ("wave_constant", "wave_baseline", math.pi/4, True),
    ("diff_constant", "diffusion", 1/16, True),
]
rows = []
for name, mode, D, constant in cases:
    c = np.ones((N,N)) if constant else c0
    cfg = ns["CoreConfig"](dt=1., psi_diffusion=D, phi_diffusion=0., physics_mode_psi=mode,
        reaction_strength=.0007, drift_strength=0., disable_quantum_noise=True,
        wave_lpf_enabled=False, disable_pml=True, use_mode_coupling=False,
        use_mu=True, mu_peak_cutoff_ratio=0., mu_eta=.005, mu_rho=.0001,
        fold_scope="none", fold_mode="baseline", stencil_type="LAP4")
    actual, predicted, errors = [], [], []
    for sign in (1, -1):
        z = 1. + sign*0.25j*c
        state = dict(psi=z.copy(), phi=np.zeros((N,N)),
                     kappa=np.ones((N,N)), mu=np.zeros((N,N)))
        out = ns["_step_pytorch"](state,cfg)
        if mode == "wave_baseline":
            w = 1.+sign*.25j*c*np.exp(-2j*D*(not constant))
        else:
            w = .995*(1.+sign*.25j*c*(1.-2*D*(not constant)))
        e = np.abs(w)**2
        expect = dict(psi=w, phi=.1792*e, mu=.005*(1.-.0001)*e,
                      kappa=np.ones((N,N)))
        err = max(float(np.max(np.abs(out[k]-expect[k]))) for k in expect)
        assert err < 1e-12
        assert out["telemetry"]["cap_triggers"] == 0
        assert out["telemetry"]["fold_triggers"] == 0
        assert not out["telemetry"]["is_nan"]
        assert float(np.min(out["psi"].real)) > .7
        actual.append(out)
        predicted.append(expect)
        errors.append(err)
    p,m=actual
    delta=np.abs(p["psi"])**2-np.abs(m["psi"])**2
    expected_delta=np.abs(predicted[0]["psi"])**2-np.abs(predicted[1]["psi"])**2
    assert float(np.max(np.abs(delta-expected_delta))) < 1e-12
    assert abs(float(delta.sum())) < 1e-10
    maxima=[float(np.max(np.abs(p[k]-m[k]))) for k in ("phi","mu")]
    expected_max=float(np.max(np.abs(expected_delta)))
    assert abs(maxima[0]-.1792*expected_max)<1e-12
    assert abs(maxima[1]-.0049995*expected_max)<1e-12
    rows.append(dict(case=name, intensity_diff=float(np.max(np.abs(delta))),
        phi_diff=maxima[0], mu_diff=maxima[1], sum_diff=float(delta.sum()),
        max_error=max(errors), min_real=min(float(np.min(v["psi"].real)) for v in actual),
        intensity_row=delta[0].tolist()))
assert len(rows)==5
print(json.dumps(dict(run_id="rotation-nonwinding-native-step-20261130-v1",
    source_sha1=hashlib.sha1(src).hexdigest(), runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    python=platform.python_version(), numpy=np.__version__, torch=torch.__version__,
    machine=platform.machine(), rows=rows, completed=True),sort_keys=True,allow_nan=False))
```

**Next gate:** execute exactly the above bounded control and independently verify the receipt; persist result before selecting any broader native-trajectory or object protocol. No equations, whitepapers, CI, P2, product or task changes. ClickUp unsynchronized.

## 35. Native first-step non-winding control result (v0.11.9)

**Status: PASS, isolated native function and closed-form comparison only.** 2026-11-30; frozen protocol commit 560a4d6c30aa38a74ba16a713ebea333337ba6eb, Section 34, run rotation-nonwinding-native-step-20261130-v1. Exact source fragment length 16283 and SHA-1 e05a5684e4747698f8569808f1270e7129829280 verified before execution. Exact frozen runner SHA-1 ab5bd3ee92a696a8452917b8391de3046f82e361 and SHA-256 2ddd2818adb87917b7a9c66d6875c79653cf792f511ca65dc0dc6dadf4d59824. Existing isolated Linux x86_64 CPU runtime, Python 3.13.5, NumPy 2.3.5, PyTorch 2.10.0+cpu. Command: OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python verify_control.py verified_math_fragment.py. Actual exit code 0, stderr empty. All five planned pairs (ten native calls) completed; all frozen assertions passed. No source modification, no full checkout, no dependency installation, no repository-wide test suite or CI run. The device-selection shim is the sole source-extraction adaptation. Receipt SHA-256 7ad24611c04f7f107bc822bdbd6fe5694e408512aa28e1dbcdee337c0e6bf226 (exact JSON line below plus LF).

```json
{"completed": true, "machine": "x86_64", "numpy": "2.3.5", "python": "3.13.5", "rows": [{"case": "wave_peak", "intensity_diff": 1.0, "intensity_row": [1.0, 0.0, -1.0, 0.0, 1.0, 0.0, -1.0, 0.0], "max_error": 8.673617379884035e-19, "min_real": 0.75, "mu_diff": 0.0049995000000000005, "phi_diff": 0.17919999999999997, "sum_diff": 0.0}, {"case": "wave_small", "intensity_diff": 0.12467473338522761, "intensity_row": [0.12467473338522761, 0.0, -0.12467473338522761, 0.0, 0.12467473338522761, 0.0, -0.12467473338522761, 0.0], "max_error": 0.0, "min_real": 0.968831316653693, "mu_diff": 0.0006233113295594454, "phi_diff": 0.022341712222632787, "sum_diff": 0.0}, {"case": "diff_small", "intensity_diff": 0.0, "intensity_row": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], "max_error": 8.326672684688674e-17, "min_real": 0.995, "mu_diff": 0.0, "phi_diff": 0.0, "sum_diff": 0.0}, {"case": "wave_constant", "intensity_diff": 0.0, "intensity_row": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], "max_error": 0.0, "min_real": 1.0, "mu_diff": 0.0, "phi_diff": 0.0, "sum_diff": 0.0}, {"case": "diff_constant", "intensity_diff": 0.0, "intensity_row": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], "max_error": 8.673617379884035e-19, "min_real": 0.995, "mu_diff": 0.0, "phi_diff": 0.0, "sum_diff": 0.0}], "run_id": "rotation-nonwinding-native-step-20261130-v1", "runner_sha256": "2ddd2818adb87917b7a9c66d6875c79653cf792f511ca65dc0dc6dadf4d59824", "source_sha1": "e05a5684e4747698f8569808f1270e7129829280", "torch": "2.10.0+cpu"}
```

**Measured summary:** maximum local intensity/Phi/Mu differences respectively: wave_peak 1 / 0.1792 / 0.0049995; wave_small 0.12467473338522761 / 0.022341712222632787 / 0.0006233113295594454. All three null pairs give exactly zero intensity, Phi and Mu differences. All five pairwise global intensity-sum differences are zero. Largest full-array error against the independent closed-form calculation is 8.326672684688674e-17; minimum real component across measured states is 0.75. No cap/fold/NaN gate fired. The arrays follow the frozen sinusoidal row structure; the entire receipt includes every planned pair, without exclusions. The closed-form comparator is independent of the numerical stepping function, not an independent hardware replication.

**Interpretation:** the original native PyTorch update, under these deliberately restricted first-step settings, writes distinguishable spatial Phi and Mu maps from initially equal-intensity conjugate phase states without a vortex. It does so through interference-generated intensity differences followed by existing scalar accumulation, not by explicitly measuring rotation. A smaller matched propagation coefficient retains the effect, whereas deterministic diffusion and the uniform-phase controls do not. This falsifies a density-only or first scalar-write difference as sufficient evidence of a vortex-specific interaction. It does not show persistence, direction-sensitive vortex coupling, causal memory feedback, physical energy, or a new fundamental force. No new field chosen or ruled out. Settings are illustrative, not validated physical or production parameters.

**Next permitted gate:** transfer the bounded public result to the existing authorized two-way research record; complete remaining prior-art/ownership gates for the later object-level experiment. Any later test must distinguish genuine vortex-relative effects from this matched non-winding interference control and from additive common-source effects, with delayed identical-input and scalar feedback ablations if investigating memory. Do not treat this one-step result as permission to change equations, P2, live systems or whitepapers. ClickUp unsynchronized.
