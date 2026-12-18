# Paper 02 — Prior art for the interface class

Part of [Brain-to-Brain Interface](../README.md). This paper is the bounding source for the six dated
prior-art rows the estate register carries for this class, and it is the file each row names in its
`bound_src`: `brain-to-brain-interface/papers/02-prior-art.md`. Author: Babatope Afolabi. Read 2026-12-18.

Each row was read from its publisher's registration record and, for the open-access articles, from the
publisher's own page. The instrument was content negotiation against the DOI handle:

```
curl -sL -H 'Accept: application/vnd.citationstyles.csl+json' https://doi.org/<DOI>
```

The log of those reads is `doi-verify-2026-12-18T083053Z.log` in the lane's work directory: 133 lines,
18,067 B, written between 08:30:53Z and 08:41Z on 2026-12-18. Three readings issued from a literature sweep
did not survive that read and are corrected in §4; they are recorded rather than removed, because a reader
who saw the earlier sweep should be able to see what changed.

Two rules govern everything below. A prior-art row names a third party's published work and states what that
work shows and does not show; it does not allege anything about undisclosed internals. And every verified
result in this class predates October 2023, which is why this estate's claim is stated as conditions and not
as the name.

---

## 1. The six rows in the register

| `id` | Party | Work | Their date | Relation |
|---|---|---|---|---|
| `bbi-monkey-dyad-2011` | O'Doherty, Lebedev, Ifft, Zhuang, Shokur, Bleuler, Nicolelis | Active tactile exploration using a brain–machine–brain interface, Nature 479:228-231, DOI 10.1038/nature10489 | 2011-10-05 online date | `grades` |
| `bbi-rat-dyad-2013` | Pais-Vieira, Lebedev, Kunicki, Wang, Nicolelis | A Brain-to-Brain Interface for Real-Time Sharing of Sensorimotor Information, Scientific Reports 3:1319, DOI 10.1038/srep01319 | 2013-02-28 | `grades` |
| `bbi-yoo-2013` | Yoo, Kim, Filandrianos, Taghados, Park | Non-Invasive Brain-to-Brain Interface (BBI): Establishing Functional Links between Two Brains, PLoS ONE 8(4):e60410, DOI 10.1371/journal.pone.0060410 | 2013-04-03 | `disambiguates` |
| `bbi-rao-2014` | Rao, Stocco, Bryan, Sarma, Youngquist, Wu, Prat | A Direct Brain-to-Brain Interface in Humans, PLoS ONE 9(11):e111332, DOI 10.1371/journal.pone.0111332 | 2014-11-05 online date | `disambiguates` |
| `bbi-brainnet-2019` | Jiang, Stocco, Losey, Abernethy, Prat, Rao | BrainNet: A Multi-Person Brain-to-Brain Interface for Direct Collaboration Between Brains, Scientific Reports 9, DOI 10.1038/s41598-019-41895-7 | 2019-04-16 | `disambiguates` |
| `bbi-coupling-term-2012` | Hasson et al.; Dikker et al. | Brain-to-brain coupling, Trends in Cognitive Sciences 16(2):114-121, DOI 10.1016/j.tics.2011.12.007; and Brain-to-Brain Synchrony Tracks Real-World Dynamic Group Interactions in the Classroom, Current Biology 27(9):1375-1380, DOI 10.1016/j.cub.2017.04.002 | 2012-01-04 record / February 2012 issue; 2017-04-27 record / May 2017 issue | `disambiguates` |

`relation` is a closed vocabulary of three values in the register, checked at `estate-web/seo.py:876`:
`postdates`, `grades`, `disambiguates`. Three of these rows take `disambiguates` because the acronym or the
phrase is shared and the referent is not — Yoo 2013 publishes "BBI" as the name of a device class, Rao 2014
and BrainNet 2019 demonstrate that class, and the 2012 row establishes the phrase's public history. `grades`
on the two Nicolelis-lab rows because those are the earliest device-mediated links and are the ones a claim
of first-over-the-class would have to clear.

## 2. What each shows, and the bound on it

### bbi-monkey-dyad-2011 — O'Doherty et al., Nature 479:228-231

Shows. A device-mediated link carrying both directions: motor-cortex signals drive a display and touch is
returned by microstimulation of somatosensory cortex, with the animals using the loop to guide tactile
exploration. This is the earliest of the six.

Bound. The route name is in the article's own title and it is not brain-to-brain: it is a
brain–machine–brain interface, and the subjects are monkeys. It states no substrate condition and no
coupling precondition another engineer could test against their own system.

Register sentence, as filed: "Not first to couple two nervous systems through a device-mediated link. The
record's own title names a brain-machine-brain route, and its abstract describes monkeys using motor-cortex
signals to drive a display while touch is returned by microstimulation of somatosensory cortex, which is an
implanted path in animals. It states no substrate condition and no coupling precondition another engineer
could test against their own system, and that absence is what the estate's record is about."

### bbi-rat-dyad-2013 — Pais-Vieira et al., Scientific Reports 3:1319

Shows. Real-time sharing of sensorimotor information between two rats: an encoder rat's cortical activity
sent to a decoder rat by intracortical microstimulation. The article titles itself "A Brain-to-Brain
Interface", which is the reason it is in the register and not only in §3 below.

Bound. It is an implanted path in two rats. The abstract's suggestion of "networks of brains" is the authors'
proposal, not a demonstrated figure, and this paper does not present it as one. The estate holds conditions on
a substrate rather than a transfer demonstration, so the two are not rival claims to the same thing.

Register sentence, as filed: "Not first to use the phrase brain-to-brain interface for a device-mediated
transfer: the article titles itself that and describes an encoder rat whose cortical activity was sent to a
decoder rat by intracortical microstimulation. It is an implanted path in two rats. The estate holds
conditions on a substrate, not a transfer demonstration, so the two are not rival claims to the same thing."

### bbi-yoo-2013 — Yoo et al., PLoS ONE 8(4):e60410

Shows. The acronym. The article is titled "Non-Invasive Brain-to-Brain Interface (BBI)" and it is the source
of the string this lane is named with. Its abstract states a functional link "between the brains of different
species (i.e. human and Sprague-Dawley rat)": a human volunteer's intention read from steady-state visual
evoked potentials, delivered transcranially to the rat by focused ultrasound.

Bound. One human sender and one rat receiver, not two humans. The row is filed as `disambiguates`: the
acronym is theirs and the referent is not the same object, and this repository's delineation sentence in
`README.md` §1 carries this citation so that the shared string does not read as a shared claim. Nothing here
disputes the result.

Register sentence, as filed: "The acronym is theirs and the referent is not the same object. The article's
abstract states a functional link between the brains of two different species, a human volunteer and a
Sprague-Dawley rat, with the human's intention read from steady-state visual evoked potentials and delivered
transcranially by focused ultrasound. This row separates that demonstrated cross-species link from the
estate's condition set and disputes neither."

### bbi-rao-2014 — Rao et al., PLoS ONE 9(11):e111332

Shows. A direct brain-to-brain interface in humans, non-invasive and cooperative, reported with its numbers:
the pairs destroyed 83.3, 25.0 and 37.5 per cent of the targets in experimental blocks and none in control
blocks. The article states "experiments involving six different subjects", demonstrated originally in August
2013. Its own limitations section names stimulation spatial resolution, and the expectation that interfaces of
this class carry visual, auditory or motor information rather than abstract thought.

Bound. `six subjects` is the article's wording; "three pairs" is a reading of it, so the register carries the
article's own form. The receivers' experience depends on phosphenes induced by transcranial magnetic
stimulation, which is a device-mediated percept and not a shared representation. Nothing in this row grades a
claim about a substrate carrying a phase register, because no interface demonstration is offered as evidence
of one.

Register sentence, as filed: "Human, non-invasive and cooperative, and reported with its numbers: six
subjects, motor imagery decoded from a sender and delivered to a receiver by transcranial magnetic
stimulation, with the pairs destroying 83.3, 25.0 and 37.5 per cent of the targets in experimental blocks and
none in control blocks. The estate publishes a condition set with a test per condition and no interface
demonstration, so nothing in this row grades those measurements."

### bbi-brainnet-2019 — Jiang et al., Scientific Reports 9

Shows. Three human subjects in one task: two senders whose decisions were decoded from EEG, one receiver
stimulated at the occipital cortex by TMS, described by its authors as the first multi-person non-invasive
direct brain-to-brain interface for collaborative problem solving.

Bound. Multi-person here is a network topology over decoders, not a shared state. The estate claims a
substrate and coupling condition set, not a collaboration paradigm. BrainNet is 2019; it is not the 2014 Rao
paper, a conflation an earlier sweep made and §4 corrects.

Register sentence, as filed: "Three subjects, two senders whose decisions were decoded from
electroencephalography and delivered to a receiver by magnetic stimulation of the occipital cortex, described
by its authors as the first multi-person non-invasive direct brain-to-brain interface for collaborative
problem solving. The estate claims a substrate and coupling condition set, not a collaboration paradigm, and
this row names the difference."

### bbi-coupling-term-2012 — Hasson et al. 2012, Dikker et al. 2017

Shows. Neural coupling measured between people in interaction: the 2012 programme paper and the 2017
classroom study, both of which are already in the estate's own literature review at
`auf/LITERATURE_REVIEW.md:96` and `:100`. These are synchrony observations, not device-mediated transmission.

Bound. Two dates are carried in the row because the registration record and the issue differ: 2012-01-04
record against February 2012 issue (Trends in Cognitive Sciences 16(2):114-121), and 2017-04-27 record
against May 2017 issue (Current Biology 27(9):1375-1380). Both records are in the register for one reason:
they establish that "brain-to-brain" is a research term with a long public history ahead of this estate,
which is why the estate states its claim as conditions and not as the name.

Register sentence, as filed: "Neural coupling measured between people in interaction, not transmission
carried by a device. Both records are here for one reason: they establish that brain-to-brain is a research
term with a long public history ahead of this estate, which is why the estate states its claim as conditions
and not as the name."

## 3. Read but not entered as register rows

Three parties are relevant to the class and stay out of the estate-wide register, recorded here so the
omission reads as a decision.

| Work | Read | Why it is not a row |
|---|---|---|
| Renton, Mattingley, Painter, "A comprehensive review and non-statistical meta-analysis of brain-to-brain interfaces (B2BIs) for non-invasive brain communication between dyads of naïve human subjects using non-invasive brain-computer interface (BCI) spellers", Scientific Reports, 2019-12-10, DOI 10.1038/s41598-019-55166-y (preprint 2018-12-06, DOI 10.1101/488825) | publisher's record and abstract, 2026-12-18 | A review and non-statistical meta-analysis, not a demonstration, and its title is about BCI spellers. It belongs in this dossier and not in a register of party claims |
| Bevilacqua et al., JARO 2019, DOI 10.1162/jocn_a_01274; Goldstein et al., PNAS 2018-02-26, DOI 10.1073/pnas.1703643115 | DOI records, 2026-12-18 | Interpersonal synchrony measurements in the same class as the 2012 row. Adding them as separate parties would widen the register without widening the bound |
| Physics-of-brain antecedents: Globus, Progress in Biophysics and Molecular Biology, 2015-07-18, DOI 10.1016/j.pbiomolbio.2015.07.007; Yasue, "Quantum Brain Dynamics and Quantum Brain Field Theory", 2017-03-14; Nishiyama, Tanaka, Tuszyński, Entropy 2024-11-15, DOI 10.3390/e26110981 and Biosystems 2024-06-25, DOI 10.1016/j.biosystems.2024.105259 | DOI records where a handle exists, 2026-12-18 | A minority research programme with no demonstrated interface capability. Relevant to how the estate's coupling claim will be received, not to who did what first |

Not cited, and the reason: Orch-OR, Fisher's quantum brain dynamics, Hu and Wu 2017, Teichner 2008, IIT 4.0
and three light-based consciousness programmes were not verified to a primary record in the 2026-12-18
search. A name that cannot be read from its publisher does not enter a prior-art row.

## 4. Corrections issued by the verification read

The rows above were drafted from a literature sweep and then re-read from the publishers' records. Three
lines did not survive that read and two were refined. This table is kept because the earlier readings
circulated in the lane's inventory, and a later reader should be able to see which reading a register row
was filed from.

| Sweep reading | What the publisher's record states | Verdict |
|---|---|---|
| O'Doherty et al. 2011, two rat dyads shared tactile information | Nature 479:228-231, title "Active tactile exploration using a brain–machine–brain interface"; the abstract describes monkeys using motor-cortex signals to drive a display, with touch returned by microstimulation of somatosensory cortex | wrong species and wrong route name: monkeys, brain-machine-brain |
| Yoo et al. 2013, two humans linked by EEG plus transcranial focused ultrasound | PLoS ONE 8(4):e60410 abstract states a functional link "between the brains of different species (i.e. human and Sprague-Dawley rat)" | one human sender and one rat receiver, not two humans |
| Rao et al. 2014, three sender-receiver pairs of humans | PLoS ONE 9(11):e111332 abstract states "experiments involving six different subjects", demonstrated originally in August 2013; the body reports 83.3, 25.0 and 37.5 per cent against 0 per cent in control blocks | six subjects is the article's wording; three pairs is a reading of it; the accuracies are confirmed |
| Jiang et al. 2019, BrainNet, a multi-person BBI | Scientific Reports 9 abstract: three human subjects, two senders decoded from EEG, one receiver stimulated at occipital cortex by TMS | confirmed, with the subject count and the stimulation site read from the source |
| Hasson 2012 dated 2012-01-04, Dikker 2017 dated 2017-04-27 | registration records created on those dates; issue dates February 2012 and May 2017 | both dates carried in the row, so a reader can see which one bounds a sequence |
| Pais-Vieira et al. 2013, two rats with intracortical microstimulation, networks of brains | two rats, confirmed; the "networks" language is the authors' suggestion in the abstract rather than a demonstrated figure | stands, with the qualification added |

## 5. What the register's date arithmetic gives

The arithmetic column in each row is derived from the two dates in that row and the estate's 2026-03-26
coupling-condition record. Read against the estate's own seniority date of October 2023:

| Row | Days before 2026-03-26 | Position relative to October 2023 |
|---|---|---|
| 2011-10-05 | 5,286 | earlier |
| 2013-02-28 | 4,774 | earlier |
| 2013-04-03 | 4,740 | earlier |
| 2014-11-05 | 4,159 | earlier |
| 2019-04-16 | 2,536 | earlier |
| 2012-01-04 | 5,195 | earlier |

Every figure in that column is a count of days between two dates the register itself carries, and no row
reads later than October 2023. That is the whole reason this repository's claim is written as
conditions-and-tests in `README.md` §2 and §7 rather than as priority over the class. A claim of first over
brain-to-brain interfacing would be met by the 2011 row with a single citation.
