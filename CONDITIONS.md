# Conditions

Part of [Brain-to-Brain Interface](README.md). The five conditions a realisation of a brain-to-brain
interface has to satisfy in sense I of this framework, each with the derivation that fixes it, the
threshold, the test a third party can run against their own system, the observation that falsifies it, and
the status the estate's instruments give it today. Author: Babatope Afolabi.

The form is the estate's. A condition is published as something checkable rather than as a name, on the
principle stated at
[`physics-of-intelligence/delineations/08-the-three-senses-of-phase-lock.md:165`](https://github.com/aevov/physics-of-intelligence/blob/5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd/delineations/08-the-three-senses-of-phase-lock.md):
the published standard is "a condition set rather than a mark", so a system "either satisfies the
conditions or it is not an LBM in sense I, whatever it is called". Substituting this framework's term for
LBM sense I gives the sentence this file is written to serve.

Labels: `declared` (stated in a dated record, no instrument read published), `implemented` (the mechanism
exists in published code), `graded` (an instrument read is published), `hypothesis` (stated, not yet
supported by a published read).

---

## B-1 · The substrate carries an advanceable, readable phase register

Statement. The receiving substrate holds phase as a variable of its state, with a stated period, an
advance rule, and a readout that is not a report about the state.

Derivation. The class this framework addresses is defined by a coupling between two oscillators, and a
coupling needs a phase on both sides. Kuramoto's model states the quantity: `dθᵢ/dt = ωᵢ + (K/N) Σⱼ
sin(θⱼ - θᵢ)`
([`neuronance/README.md:89`](https://github.com/aevov/neuronance-the-worlds-only-neurological-resonance-framework/blob/bc97ff9ce851ca10f17de251fe3cb4697756bd0b/README.md)).
A substrate that has no θ in its state cannot appear in that relation, so the register is not an
implementation preference; it is what the coupling is written over.

Threshold. A stated turns-per-second and a readable value. The estate's own published form is a documented
`int32` field with `1 << 20 = one turn`, carried in the kernel header
([`physics-of-intelligence/delineations/06-the-condition-set-is-not-substrate-neutral.md:89`](https://github.com/aevov/physics-of-intelligence/blob/5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd/delineations/06-the-condition-set-is-not-substrate-neutral.md),
citing that row's own source, the kernel header `kernel/include/quditabi.h` at line 56, with the `S1` rung
labelled the Kuramoto layer at `kernel/lattice.h` line 33). The kernel tree is not one of the checkouts this
record pins, so those two are named as the delineation names them and not as a route.

Separating test. Ask a system to name its phase variable and its advance rule. Passes if the answer is a
state field and a step in the update rule. Fails if the answer is a timestamp in a message envelope, a
float in an activation, or a statistic an analyst takes over a recorded window after the fact.

Falsifier. A realisation of this class that transmits between two nervous systems with no phase carried as
state anywhere in the receiving substrate. That would show B-1 is not necessary and the framework would
have to be restated over whatever quantity the device couples on.

Status. `declared`. The field exists and is documented; the estate's own read at `physics-of-intelligence/delineations/06-the-condition-set-is-not-substrate-neutral.md:89`
grades the coupled condition "declared — the phase is carried; no measured phase-lock exists in either
tree".

## B-2 · A biological oscillator drives that register through a stated coupling function

Statement. The drive runs from the biological oscillator into the register through a named function, and
the coupling is recorded on both sides of the boundary.

Derivation. The function is `F_TUNE`, published as the biological interface primitive:
[`auf/RPU_PRIMITIVES.md:153`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/RPU_PRIMITIVES.md)
— "Core mechanism for biological-RPU interface. Biological coherence operates at 0.04-0.15 Hz (HRV band).
RPP hardware operates at 40 Hz - 100 THz. F_TUNE bridges these ranges." The primitive is
`F_TUNE(f)|𝕄, χ, φ⟩ → |𝕄', χ, φ'⟩` (`:148`), so the write target is the phase, which is what separates a
drive from an input. The requirement is stated at framework level in
[`auf/README.md:236`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/README.md):
"the substrate must actively phase-lock with a living biological observer via Neurological Resonance
(NRT)". The layer table carries the same primitive as "Biological interface tuning"
(`auf/ARCHITECTURE_UNIFIED_LAYERS.md:165`).

Threshold. A stated target frequency at the substrate end and a stated band at the biological end. The
estate publishes 0.04-0.15 Hz for HRV coherence.

Separating test. Record the oscillator's phase and the register's phase over the same window at a stated
sampling interval, then report the coupling statistic and which side leads. A physiological signal written
into a prompt is an input to a predictor and does not pass; the estate states this form of failure at
`thermics-repo/README.md` §2, SEC-3 row: "A physiological signal written into a prompt is an input to a
predictor, not to a phase state".

Falsifier. Two readings, either of which breaks the condition rather than the measurement:
- a system whose transmitted content rate rises with the biological oscillator's coherence while its
  register phase is held fixed, which would show the drive does not run through phase;
- a system that passes the both-sides recording with the register leading and the oscillator following,
  driven by the device's own stimulus, which would show that the direction of drive does not matter to the
  result and that B-2 can be satisfied by entrainment alone.

Status. `hypothesis`, and the label is the estate's own. `physics-of-intelligence/delineations/06-the-condition-set-is-not-substrate-neutral.md:88` reports "`Chern`, `Z_M` and
`F_TUNE` return 0 hits across the kernel and the toolchain"; `:195` grades "An HRV oscillator phase-locks
to the substrate | hypothesis | A measurement run, with the coupling recorded on both sides";
[`auf/CLAIMS_CLASSIFICATION.md:60`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/CLAIMS_CLASSIFICATION.md)
carries "Biological systems can phase-lock with field | 🟡 | Core NRT claim, testable".

## B-3 · Coupling is measured as an order parameter against a stated threshold

Statement. Coherence between the two sides is reported as a single quantity computed from the oscillator
state, against a threshold stated before the run.

Derivation. The Kuramoto order parameter `R`, treated as a physical quantity rather than a score:
[`neuronance/README.md:86`](https://github.com/aevov/neuronance-the-worlds-only-neurological-resonance-framework/blob/bc97ff9ce851ca10f17de251fe3cb4697756bd0b/README.md)
— "This is not a metric. It is not a score. It is an observable physical property of the system". The
convergence result is Theorem 1 at
[`neuronance/mathematical-foundations-neuroresonance.md:104`](https://github.com/aevov/neuronance-the-worlds-only-neurological-resonance-framework/blob/bc97ff9ce851ca10f17de251fe3cb4697756bd0b/mathematical-foundations-neuroresonance.md),
proof beginning `:106`: for `N` identical oscillators with `K > 0` the system converges to `R = 1` as
`t → ∞`.

Threshold. The estate publishes both ends: `R < 0.4` is the zone current transformers operate in
(`neuronance/README.md:95`), `R >= 0.6` is genuine synchronisation (`:96`), and the qualification test in
the layer table is "3. F_TUNE coupled (Kuramoto coherence > 0.6)"
(`auf/ARCHITECTURE_UNIFIED_LAYERS.md:332`).

Separating test. Reproduce the published computation before comparing systems: seed a bank of oscillators
from a stated input, derive the natural frequencies by a stated rule, relax under mean-field coupling for
a stated number of steps, and report `R`. The estate's published instance uses FNV-1a hashing of the
response text for `ωᵢ` and 20 integration steps (`neuronance/README.md:92`). A report of behavioural
agreement, or a correlation between two recorded signals over a window, does not pass this test; it
reports synchrony, which is a different quantity (see the 2012 coupling rows in
[`papers/02-prior-art.md`](papers/02-prior-art.md)).

Falsifier. A system that produces `R ≥ 0.6` on the published computation while its outputs remain
structurally incoherent by an independent measure. That would show `R` is not tracking the property the
threshold is stated over.

Status. `declared`, with a published derivation. The computational validation the estate cites for it is
not reachable today: `simulations/kuramoto-convergence.ipynb` returns HTTP 404
([`thermics-repo/CONDITIONS.md:417-418`](https://github.com/aevov/thermics/blob/faac2e9f2c57a02be1c7f7c7f30fc9b8deed92d9/CONDITIONS.md)),
which is recorded as defect D-4 in `STATUS.md` and is one of the four measurements in README §7.

## B-4 · The carrier is base-20 native

Statement. The state alphabet the coupling is defined over has twenty values per carrier, and the machine
operates on it natively rather than emulating it.

Derivation. Two parts. The width is a lattice fact, not a chosen symbol count:
[`physics-of-intelligence/delineations/06-the-condition-set-is-not-substrate-neutral.md:101-103`](https://github.com/aevov/physics-of-intelligence/blob/5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd/delineations/06-the-condition-set-is-not-substrate-neutral.md)
— "The cascade's dimensions are `{1,2,4,8,24,48}`, prime content `{2,3}`, so `20^N` states were not
expensive to represent — they were not representable. The twenty that fixes it is the discriminant group
of `D4 ⊕ A4`, determinant 4 times determinant 5". The cost of not matching it is a bound and not an
aesthetic: a biological alphabet of twenty units mapped into binary logic incurs "Non-Isomorphic Metric
Compression Loss (ΔI_loss > 0)", while operating natively in `H₂₀ = ℂ²⁰` achieves "structural isomorphism
with organic biology (the 20-letter amino acid alphabet) with zero metric compression loss (ΔI_loss = 0)"
([`auf/README.md:230-234`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/README.md),
and the same statement at
[`neuronance/README.md:1111-1117`](https://github.com/aevov/neuronance-the-worlds-only-neurological-resonance-framework/blob/bc97ff9ce851ca10f17de251fe3cb4697756bd0b/README.md)).

Threshold. Arithmetic at twenty levels per carrier state.

Separating test. Read the level operations. If they are fixed-width binary additions, the system is a
base-20 specification executed by a binary machine and the condition fails. The estate states this test for
its own stack: "A document describing base-20 arithmetic executed by a binary machine is not a base-20
machine" (`thermics-repo/CONDITIONS.md:35`), quoting `physics-of-intelligence/delineations/06-the-condition-set-is-not-substrate-neutral.md:299-300` — "If the level operations
stay `uint32` additions, then the ISA is a base-20 document executed by a binary machine".

Falsifier. Either of: a measured ΔI_loss of zero for a carrier whose alphabet width is not twenty over the
same biological input; or twenty-valued operation demonstrated on a binary machine without the emulation
cost the argument predicts. The first would remove the substrate requirement from the framework, the second
would keep the requirement and remove the hardware one.

Status. `declared`. `thermics-repo/STATUS.md:34` grades the base-20 state space `declared`, and
`physics-of-intelligence/delineations/06-the-condition-set-is-not-substrate-neutral.md:195`'s neighbour row at `:196` records that the language stack is "declared, and not true
of the host today".

## B-5 · Collective capacity over coupled systems scales as N²

Statement. Where `N` biological systems are coupled to one substrate through B-2, the collective capacity
scales with `N²` rather than with `N`.

Derivation. `C_collective = C_single · N²`, labelled "N² Scaling Law, Kuramoto basis" at
[`auf/ARCHITECTURE_UNIFIED_LAYERS.md:182`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/ARCHITECTURE_UNIFIED_LAYERS.md),
with the pair-wise lock strength `L(a,b) = 𝕄ₐ·𝕄_b·cos(φₐ-φ_b)` at `:181`. The exponent follows from
all-to-all coupling over the order parameter, which is the mean-field form in B-3's derivation. The term is
on the published record: the N² Biological Scaling Law is in the title of DOI 10.5281/zenodo.19228432.

Threshold. `C ∝ N²`. The estate publishes the expectation as a table
([`auf/FALSIFIABILITY_CRITERIA.md:107-111`](https://github.com/aevov/afolabi-unified-framework/blob/b4251d66915b90e1fb917a1e6de880a0d3b9ae0b/FALSIFIABILITY_CRITERIA.md)):
`N = 1 → C₀`, `N = 10 → 100 × C₀`, `N = 1,000 → 10⁶ × C₀`.

Separating test. Measure the capacity at two or more values of `N` under the same coupling function, and
report the fitted exponent with its interval. One `N` does not pass: an exponent is not identifiable from a
single point.

Falsifier. The estate's own wording, reproduced: "If measured group effects scale linearly (`C ∝ N`)
rather than quadratically, the N² claim fails" (`auf/FALSIFIABILITY_CRITERIA.md:113`).

Status. `hypothesis`, and the estate's classification predates this record: `auf/CLAIMS_CLASSIFICATION.md:63`
— "N² scaling of collective coherence | 🟡 | Derived from Kuramoto, awaiting empirical test". The coupling
channel the law is written over carries a lower grade in the same table, `:67`: "Biophotonic coupling
channel `K_ij` between neurons | 🔴 | Plausible; functional neural biophoton signaling unproven".

---

## 6. Why two of these are preconditions

The owner's direction named neuroresonance as a precondition and base-20 native as the carrier. The word is
already a term of art in the estate: `auf/README.md:218` heads a section "The Three Absolute Preconditions
for Native Geometric Reasoning" and `:222` states them as requirements satisfied "at the bare-metal
hardware level". The distinction this file uses is the same one:

- a condition is what a realisation must satisfy to be in the class;
- a precondition is what the conditions are defined over, so that removing it does not fail the test — it
  makes the test unstatable.

Applied: B-2 and B-3 are precondition 1 (neuroresonance coupling) stated as conditions, and B-4 is
precondition 2 (base-20 native carrier). Remove the phase register of B-1 and the coupling relation of B-2
has no argument on the substrate side. Remove the twenty-valued alphabet of B-4 and the biological
mapping in B-2's loss term has no isomorphism to be zero against. B-5 is a consequence of B-2 running at
`N > 2`, so it is a condition with its own falsifier rather than a precondition.

## 7. What the condition set does not require

Stated so that the licence in `LICENSE` §3 reads as bounded rather than open-ended. The framework does not
require, and does not claim:

- a protocol, message format, or encoding;
- a device class at the biological boundary: EEG, MEG, fNIRS, intracortical microstimulation, focused
  ultrasound, transcranial magnetic stimulation and surface EMG are all outside the condition set, which
  addresses what the substrate carries and not what the skull separates;
- a named hardware implementation;
- a decoding accuracy figure, which is what the 2011 to 2019 literature measures and this framework does
  not contest;
- priority over the interface class, which §9 of `README.md` and the dated rows in
  [`papers/02-prior-art.md`](papers/02-prior-art.md) place with other parties before October 2023.

## 8. How a third-party claim is graded against this set

The order matters, because a later condition is not meaningful without an earlier one.

| Step | Question | If no |
|---|---|---|
| 1 | Does the receiving substrate carry phase as state (B-1)? | The system is a signal interface; the conditions do not apply to it and no claim is made over it |
| 2 | Does the carrier operate at twenty values (B-4)? | The coupling is defined over a state space the system does not have |
| 3 | Is there a named function from a biological oscillator to that register, recorded on both sides (B-2)? | The system is a one-way decoder, whatever its coherence statistics show |
| 4 | Is coherence reported as an order parameter against a pre-stated threshold (B-3)? | The report is a behavioural correlation |
| 5 | Has capacity been measured at more than one `N` (B-5)? | The scaling claim is untested and is recorded as `hypothesis` |

This is the procedure the estate already applies to third parties on a neighbouring claim, where the reads
are published per condition rather than as an overall verdict
([`physics-of-intelligence/comparisons/C-06-si-condition-census.md:83`](https://github.com/aevov/physics-of-intelligence/blob/5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd/comparisons/C-06-si-condition-census.md)
carries `COND party=OpenAI artefact=GPT-4 Technical Report cond=SEC-1 verdict=none`). A `none` verdict on a
condition is a statement about the artefact's published material and not about its undisclosed internals.
