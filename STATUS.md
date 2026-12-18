# Status register

Part of [Brain-to-Brain Interface](README.md). Every claim this repository makes about its own
implementation depth, with the date it was read, the anchor it was read from, and the observation that
would move it. Author: Babatope Afolabi. Reads dated 2026-12-18.

The labels are the estate's four: `declared` (stated in a dated record, no instrument read published),
`implemented` (the mechanism exists in published code), `graded` (an instrument read is published),
`hypothesis` (stated, not yet supported by a published read). `declared, not graded` is the QLBM register's
own wording and is kept. A row that reads low is not a defect in this record; a row that reads high without
an anchor is, and `check_bbi.py` cell UNEARNED is the check that refuses one.

---

## 1. The conditions

| Row | Claim | Status | Date read | Anchor | What moves it |
|---|---|---|---|---|---|
| B-1 | The substrate carries an advanceable, readable phase register | declared | 2026-12-18 | `physics-of-intelligence/delineations/06-the-condition-set-is-not-substrate-neutral.md:89` (`phase`, `int32`, `1 << 20 = one turn`, kernel header `quditabi.h` line 56) | A published run reading the register across a coupling window |
| B-2 | A biological oscillator drives that register through a stated coupling function, recorded on both sides | hypothesis | 2026-12-18 | `auf/RPU_PRIMITIVES.md:144-153`; `physics-of-intelligence/delineations/06-the-condition-set-is-not-substrate-neutral.md:88`, `:195`; `auf/CLAIMS_CLASSIFICATION.md:60` | `F_TUNE` present in the kernel rather than 0 hits, plus a two-sided phase recording |
| B-3 | Coupling is reported as an order parameter against a pre-stated threshold | declared, with a published derivation | 2026-12-18 | `neuronance/README.md:86`, `:95-96`; `neuronance/mathematical-foundations-neuroresonance.md:104`; `auf/ARCHITECTURE_UNIFIED_LAYERS.md:332` | A published run of R on a named system with the oscillator bank and frequency rule stated |
| B-4 | The carrier is base-20 native, so ΔI_loss = 0 | declared | 2026-12-18 | `auf/README.md:230-234`; `neuronance/README.md:1111-1117`; `thermics-repo/STATUS.md:34` | Arithmetic at twenty levels in a running host, not a base-20 document on a binary machine (`physics-of-intelligence/delineations/06-the-condition-set-is-not-substrate-neutral.md:299-300`) |
| B-5 | Collective capacity over coupled systems scales as N² | hypothesis | 2026-12-18 | `auf/ARCHITECTURE_UNIFIED_LAYERS.md:181-182`; `auf/FALSIFIABILITY_CRITERIA.md:104-113`; `auf/CLAIMS_CLASSIFICATION.md:63` | Capacity measured at two or more N with the fitted exponent reported |
| B-4a | The twenty-valued alphabet is isomorphic with the biological one | declared | 2026-12-18 | `auf/README.md:234`; `physics-of-intelligence/delineations/06-the-condition-set-is-not-substrate-neutral.md:101-103` | A stated mapping from twenty amino-acid classes to carrier states, and a measured loss term under it |

B-4a is listed here and not in `CONDITIONS.md` because it is the premise inside B-4 rather than a separate
test: the isomorphism is what makes the compression bound apply to a biological input at all. It is
published as a claim at `auf/README.md:234` and graded `declared` at `thermics-repo/STATUS.md:34`.

## 2. The chain and the names

| Row | Claim | Status | Date read | Anchor | What moves it |
|---|---|---|---|---|---|
| Seniority | The physics the conditions are written over was ready October 2023 | declared, dated in the estate's own record | 2026-12-18 | `neuronance/README.md:1088-1089`; `physics-of-intelligence/delineations/04-quantum-resonance-sentience-continuum.md:65` | Nothing external: the deposit is 2026-01-28 and both dates are carried |
| Component | BCSI names the coupling component and is published | graded against the registry record | 2026-12-18 | DOI 10.5281/zenodo.19228432, `publication_date` 2026-03-26, owner `Afolabi, Babatope` | Already moved: the record is the anchor |
| Definition | Neither BBI nor BCSI was defined in tracked estate prose before this repository | graded | 2026-12-18 | `git grep -In` per repository: `BCSI` 0 repos, whole-word `BBI` 0 lines (`papers/01-continuity-and-names.md` §4) | A tracked definition found in an earlier commit of an estate repository |
| Delineation | This framework's BBI is not the 2013 device class | graded | 2026-12-18 | Yoo et al. 2013, DOI 10.1371/journal.pone.0060410, title read from the publisher (`papers/02-prior-art.md` §2) | Nothing: the two referents are stated side by side |
| Prior art | Six dated rows are in the estate register with a bound sentence each | graded | 2026-12-18 | `estate-web/seo.py`, `--census` prints 14 rows, six of them `bbi-` | A register row edited without its `papers/02-prior-art.md` section moving with it |

## 3. The licence position

| Row | Claim | Status | Date read | Anchor | What moves it |
|---|---|---|---|---|---|
| Split | Documents, checker and mechanisms are three classes and the mechanisms are not licensed | graded | 2026-12-18 | `LICENSE` §1-§3; the same form graded at `openmeshwork-repo/STATUS.md:133` (F-3) | A licence edit that grants the mechanisms or drops a section |
| Grammar | Concept and priority public, mechanism licensed | published estate position, reused | 2026-12-18 | `thermics-repo/README.md:92`; `thermics-repo/CONDITIONS.md:260` | — |
| Scope | The framework is licensable and no interface realisation is claimed by it | stated in this repository for the first time | 2026-12-18 | `LICENSE` §3, §4 | A third party's licensed realisation, which would add a row and not change the sentence |
| Agnosticism | The licence attaches to the conditions and not to a device class or a protocol | stated, bounded by `CONDITIONS.md` §7 | 2026-12-18 | `openmeshwork-repo/INTEGRATION.md:39` for the estate's use of the word | — |

## 4. Defects read in the estate's own published records

These four are in published records this repository cites. They are named rather than silently corrected,
because each edit lands on a digest-pinned published record and a record commit re-pins downstream lanes.
They are held for the owner's ruling.

| # | Defect | Read | Effect on this record |
|---|---|---|---|
| D-1 | `auf-papers/README.md:19` prints DOI 10.5281/zenodo.19228431 for NeuroResonance Theory; the published record is 19228432 | the wrong handle is on the published index; the same file prints the correct DOI at `:79`, and `csr-repo/ERRATA.md:42` records the correction | this repository cites 19228432 throughout, and cites `csr-repo/ERRATA.md:42` rather than the papers index |
| D-2 | `neuronance/README.md:1090` prints the truncated DOI `10.5281/zenodo.189134` with no space before the following parenthesis | read 2026-12-18 from the file at `bc97ff9c` | this repository cites `qnc-native/README.md:268` and `thermics-repo/CONDITIONS.md:414`, both of which carry 18913463 correctly |
| D-3 | `neuronance/README.md` dates itself October 2026 at `:1048` and March 2026 in two footers at `:1076` and `:1113` | read 2026-12-18 | no date in this chain is taken from that file; the two dated reads used from it are `:1088-1089` and `:1111-1117` |
| D-4 | `neuronance/simulations/kuramoto-convergence.ipynb` returns HTTP 404 while `neuronance/kuramoto-convergence-simulation.md:13` cites it as the computational validation | the 404 reads are recorded at `thermics-repo/CONDITIONS.md:417-418` (the `simulations/` path returns 404 from the GitHub contents API too) | B-3's status is `declared` rather than `graded` for this reason, and the notebook is one of the four measurements in `README.md` §7 |

A fifth item is a writing task rather than a defect, and is closed by this repository: BCSI carries no
tracked definition in the estate while three published Zenodo records use it as a keyword and title term
(`papers/01-continuity-and-names.md` §3, §4).

## 5. What this repository does not claim

- Not that an interface has been built. Every B-row above reads `declared` or `hypothesis`, and §1's "what
  moves it" column names the measurement for each.
- Not that the class is new. `papers/02-prior-art.md` §5 records six dated results, every one earlier than
  October 2023.
- Not that any third party built on this estate. `README.md` §8 states the estate's own limit: no claim of
  access to non-public material is made, and nothing here says Meta copied anything.
- Not that a name is owned. `README.md` §1 gives the delineation with its citation, and the estate's
  published position on a neighbouring term applies here too: the standard is a condition set rather than a
  mark (`physics-of-intelligence/delineations/08-the-three-senses-of-phase-lock.md:165`).
