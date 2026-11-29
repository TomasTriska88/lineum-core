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
