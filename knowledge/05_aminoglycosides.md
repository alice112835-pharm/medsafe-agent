
# Aminoglycoside Renal Safety and Gentamicin Therapeutic Drug Monitoring

## Document Metadata

- Module ID: KB-05
- Document ID: MEDSAFE-AMINOGLYCOSIDES-001
- Document version: 1.0.1
- Last source verification: 2026-12-07
- Primary drug: Gentamicin sulfate
- Drug class: Aminoglycoside antibiotic
- Population: Adult hospitalized patients
- Clinical setting: Acute and critical care
- Primary route: Intravenous
- Reference jurisdiction: United States
- Primary AKI guideline: KDIGO 2012
- Document type: Independently authored research rules
- Clinical review status: PENDING
- Permission review status: PENDING
- Retrieval eligibility: PENDING
- Research use only: true

This module supports experimental medication
safety assessment during acute kidney injury.

Gentamicin is the primary drug of interest.

Class-level pharmacological principles must
not be interpreted as interchangeable
drug-specific dosing instructions.

This module does not authorize autonomous
prescribing or individualized dose adjustment.

---

## 1. Source Registry

Knowledge ID: AG-SOURCE-001
Content type: Source metadata

### Primary prescribing information

Title:
Gentamicin Sulfate Injection, USP

Labeler:
Hospira, Inc.

Repository:
DailyMed, U.S. National Library of Medicine

Application number:
ANDA 062420

SPL version:
22

DailyMed update date:
2026-05-20

Archive publication date:
2026-05-22

Set ID:
977180b3-a222-4282-d485-4a3217674305

Official URL:
https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=977180b3-a222-4282-d485-4a3217674305

Relevant sections:

- Boxed Warning
- Clinical Pharmacology
- Indications and Usage
- Contraindications
- Warnings
- Precautions
- Adverse Reactions
- Dosage and Administration

Expected registry source ID:
DRUG-GENTAMICIN-001

### Primary AKI guideline

Title:
KDIGO Clinical Practice Guideline
for Acute Kidney Injury

Publication:
Kidney International Supplements

Publication year:
2012

Volume:
2

Issue:
1

Relevant chapter:
3.8 Prevention of aminoglycoside-
and amphotericin-related AKI

Official URL:
https://kdigo.org/wp-content/uploads/2019/01/KDIGO-2012-AKI-Guideline-English.pdf

Expected registry source ID:
KDIGO-AKI-2012

The public-review AKI/AKD update draft
is excluded from this module.

### Institutional clinical reference

Organization:
University of California, San Francisco

Program:
Infectious Diseases Management Program

Title:
Gentamicin

Version:
Undated online clinical guidance

Access date:
2026-12-06

Official URL:
https://idmp.ucsf.edu/content/gentamicin

### Institutional monitoring reference

Organization:
San Francisco VA Medical Center

Title:
Antimicrobial Guidebook

Version:
2025

Relevant pages:
42-43

Official URL:
https://idmp.ucsf.edu/sites/g/files/tkssra4251/f/SFVA%20Antimicrobial%20Guidebook%202025_E%20Version_FINAL.pdf

Institutional protocols are not universal
international prescribing standards.

Verify existing registry identifiers
before activating retrieval.

Register additional sources separately
if their use is approved.
### Additional critical care TDM reference

Title:
Antimicrobial therapeutic drug monitoring
in critically ill adult patients:
a Position Paper

First author:
Mohd H Abdul-Aziz

Journal:
Intensive Care Medicine

Publication year:
2020

Volume:
46

Pages:
1127-1153

DOI:
10.1007/s00134-020-06050-1

PMID:
32383061

PMCID:
PMC7223855

Official full-text URL:
https://pmc.ncbi.nlm.nih.gov/articles/PMC7223855/

Relevant sections:

- Aminoglycosides
- Table 1
- Table 4

Proposed source ID:
ICU-ANTIMICROBIAL-TDM-2020

Source registration: PENDING
Permission review: PENDING
Retrieval eligible: false

### Source verification limitations

Hospira DailyMed label identity:
VERIFIED

KDIGO 2012 Chapter 3.8:
VERIFIED

UCSF Gentamicin webpage accessibility:
VERIFIED

SFVA 2025 Guidebook:
REVERIFICATION_PENDING

Do not activate unverified institutional
protocols for automated clinical retrieval.
---

## 2. Drug Identification

Knowledge ID: AG-IDENTITY-001
Content type: Project identification rule

Recognize:

- Gentamicin
- Gentamicin sulfate
- Aminoglycoside antibiotics

Related systemic agents include:

- Tobramycin
- Amikacin
- Streptomycin
- Netilmicin

Confirm the actual active ingredient.

Identify formulation, administration route,
dose, interval and treatment indication.

Do not automatically apply systemic
gentamicin dosing rules to topical,
ophthalmic or inhaled preparations.

Do not transfer gentamicin concentration
targets to another aminoglycoside.

---

## 3. Antimicrobial Indication

Knowledge ID: AG-INDICATION-001
Content type: Project implementation rule

Evaluate:

- Infection site.
- Infection severity.
- Suspected pathogen.
- Confirmed pathogen.
- Culture results.
- Susceptibility results.
- MIC value.
- MIC measurement method.
- Treatment duration.
- Clinical response.
- Source control.
- Concurrent antimicrobial treatment.

Distinguish empirical therapy from
pathogen-directed treatment.

Distinguish primary antibacterial therapy
from low-dose synergistic treatment.

Do not infer a confirmed pathogen
from gentamicin exposure alone.

---

## 4. Mechanism of Antibacterial Activity

Knowledge ID: AG-MECH-001
Content type: General pharmacology

Aminoglycosides interact with the
bacterial 30S ribosomal subunit.

They disrupt normal protein synthesis
and may cause translation errors.

Their antibacterial activity is
bactericidal against susceptible organisms.

The clinical effect depends on organism
susceptibility and achievable exposure.

Do not infer susceptibility solely
from the drug's mechanism of action.

---

## 5. Concentration-Dependent Killing

Knowledge ID: AG-PD-001
Content type: Clinical factual notes

Aminoglycoside antibacterial activity
is concentration dependent.

Post-antibiotic effects may persist
after concentrations decline.

These properties support consideration
of extended dosing intervals in
appropriately selected patients.

Source anchor:
KDIGO 2012, Chapter 3.8.

Project implementation rules:

Do not interpret higher concentrations
as universally beneficial.

Evaluate efficacy together with
renal and auditory toxicity risk.

---

## 6. Cmax and MIC

Knowledge ID: AG-CMAX-MIC-001
Content type: Project interpretation rule

Cmax represents the maximum drug
concentration within a defined interval.

MIC represents the minimum inhibitory
concentration for a specific organism.

Distinguish:

- Observed serum concentration.
- Measured post-infusion concentration.
- Extrapolated peak concentration.
- Model-estimated Cmax.
- Measured organism-specific MIC.

A measured concentration is not
automatically equivalent to Cmax.

Do not invent missing microbiology
or concentration measurements.

---

## 7. Cmax/MIC Calculation

Knowledge ID: AG-CMAX-MIC-CALC-001
Content type: Project calculation rule

cmax_mic_ratio = cmax / mic

Required inputs:

- Valid Cmax estimate.
- Organism-specific MIC.
- Compatible concentration units.
- Relevant assessment time.
- Documented estimation method.

Validation:

- Cmax must be greater than zero.
- MIC must be greater than zero.
- Both values must use compatible units.
- Both values must be finite.

The ratio is dimensionless.

Do not calculate a patient-specific
ratio from an invented MIC.

If only a timed concentration is
available, do not label its ratio
as Cmax/MIC without justification.

---

## 8. Cmax/MIC Reference Concept

Knowledge ID: AG-PD-TARGET-001
Content type: Clinical factual notes

KDIGO 2012 discusses a Cmax/MIC
reference ratio of approximately
10 or greater in the context of
extended-interval aminoglycoside therapy.

Source anchor:
KDIGO 2012, Chapter 3.8.

Project implementation rules:

This reference is not a universal
target for every indication.

Do not automatically apply it to
synergistic endocarditis treatment.

Do not increase drug exposure solely
to reach a numerical ratio.

Evaluate toxicity risk, organism
susceptibility and alternative therapy.
### Critical care PK/PD interpretation

Reference:
Abdul-Aziz et al., 2020,
Aminoglycosides section and Table 4.

A Cmax/MIC target of approximately
8-10 or greater is discussed for
aminoglycoside antibacterial efficacy
in the critical care setting.

Project implementation rules:

Distinguish measured post-infusion
concentration from model-estimated Cmax.

Use compatible concentration units
for Cmax and MIC.

Record the organism and MIC method
when available.

Do not fabricate an MIC value.

Do not apply this target automatically
to synergistic treatment.

Do not increase exposure solely to
achieve a numerical PK/PD target.

Consider AUC-based assessment when
supported by an appropriate external
pharmacokinetic method.
---

## 9. Pharmacokinetic Characteristics

Knowledge ID: AG-PK-001
Content type: Clinical factual notes

Systemic gentamicin is distributed
mainly in extracellular fluid.

Kidney function strongly influences
gentamicin elimination.

Renal impairment can prolong elimination
and increase accumulation risk.

Source anchor:
DailyMed, Clinical Pharmacology.

Project implementation rules:

Evaluate changes in both clearance
and volume of distribution.

Do not assume that critical illness
has a uniform effect on drug exposure.

---

## 10. Volume of Distribution

Knowledge ID: AG-VD-001
Content type: General pharmacokinetic rule

Factors potentially affecting gentamicin
distribution include:

- Body size.
- Fluid resuscitation.
- Edema.
- Extracellular fluid expansion.
- Ascites.
- Severe burns.
- Critical illness.

A larger apparent volume of distribution
may reduce the concentration achieved
by a given dose.

Do not estimate an individualized
volume of distribution without an
appropriate method and sufficient data.

Do not assume a low concentration
always indicates increased clearance.

---

## 11. Nephrotoxicity

Knowledge ID: AG-NEPHROTOX-001
Content type: Clinical factual notes

Aminoglycosides may accumulate within
renal tubular cells and contribute
to tubular injury.

Gentamicin-associated renal toxicity
is a recognized medication safety concern.

Source anchors:

- KDIGO 2012, Chapter 3.8
- DailyMed, Boxed Warning

Project implementation rules:

Distinguish potential medication-related
injury from confirmed drug-induced AKI.

Do not diagnose tubular injury solely
from a serum creatinine increase.

Do not exclude medication-related injury
because urine output is preserved.

---

## 12. Bidirectional Renal Risk

Knowledge ID: AG-BIDIRECTIONAL-001
Content type: Project reasoning rule

Direction A:

Gentamicin exposure
    may contribute to
Renal tubular injury

Direction B:

Reduced kidney function
    may reduce
Gentamicin clearance

Reduced gentamicin clearance
    may increase
Drug accumulation

Both pathways may coexist.

Evaluate their temporal relationships.

Do not infer causal direction from
a single concentration measurement.

---

## 13. Ototoxicity

Knowledge ID: AG-OTOTOX-001
Content type: Clinical factual notes

Gentamicin may cause cochlear and
vestibular toxicity.

Aminoglycoside-associated auditory
or vestibular injury can be permanent.

Potential symptoms include:

- Tinnitus.
- Hearing loss.
- Dizziness.
- Vertigo.
- Balance disturbance.

Source anchor:
DailyMed, Boxed Warning.

Project implementation rules:

Do not equate normal renal function
with absence of ototoxicity risk.

Do not exclude toxicity solely because
a concentration is within target.

Request prompt professional assessment
when relevant symptoms develop.

---

## 14. Additional Toxicity Concerns

Knowledge ID: AG-OTHER-TOX-001
Content type: Project screening rule

Screen for:

- Neuromuscular weakness.
- Respiratory compromise.
- Relevant neuromuscular disorders.
- Concurrent neuromuscular blocking agents.
- Drug hypersensitivity.
- Pregnancy-related safety concerns.

Retrieve applicable prescribing
information before assigning formal
contraindications or interaction severity.

This module does not provide an
exhaustive toxicity or contraindication list.

---

## 15. Renal and Auditory Risk Factors

Knowledge ID: AG-RISK-001
Content type: Project implementation rule

Evaluate:

- Baseline renal impairment.
- Current AKI.
- Increasing serum creatinine.
- Reduced urine output.
- High or prolonged drug exposure.
- Previous aminoglycoside exposure.
- Advanced age.
- Possible volume depletion.
- Critical illness.
- Concurrent nephrotoxic medications.
- Concurrent ototoxic medications.
- Pre-existing hearing impairment.
- Pre-existing vestibular disorders.

Distinguish documented risk factors
from suspected clinical conditions.

Missing information does not establish
absence of risk.

---

## 16. AKI Assessment

Knowledge ID: AG-AKI-001
Content type: Project implementation rule

Apply the AKI rules in:

01_aki_definition_staging.md

Evaluate:

- Baseline serum creatinine.
- Current serum creatinine.
- Absolute creatinine change.
- Relative creatinine change.
- Observation duration.
- Urine output criteria.
- Supported AKI stage.
- Renal function trajectory.

Do not infer AKI stage from a
gentamicin concentration.

Do not use future measurements
when evaluating an earlier time.

---

## 17. Conventional Dosing

Knowledge ID: AG-CONVENTIONAL-001
Content type: Project dosing concept

Conventional dosing generally uses
divided systemic doses.

Evaluate:

- Actual dose.
- Dosing interval.
- Infusion duration.
- Treatment indication.
- Renal function.
- Peak monitoring.
- Trough monitoring.
- Regimen stability.

Confirm that the selected concentration
target applies to conventional dosing.

Do not assume every divided-dose
regimen has the same therapeutic target.

Do not generate an individualized
conventional dosing regimen.

---

## 18. Extended-Interval Dosing

Knowledge ID: AG-EXTENDED-001
Content type: Project dosing concept

Extended-interval dosing generally
uses a larger individual dose and
a longer interval between doses.

Its suitability depends on:

- Specific drug.
- Infection indication.
- Renal function stability.
- Patient population.
- Monitoring availability.
- Applicable institutional protocol.

KDIGO 2012 discusses preference for
once-daily administration when kidney
function is normal and stable.

Source anchor:
KDIGO 2012, Recommendation 3.8.2.

Do not assume this strategy is suitable
for every critically ill patient.

---

## 19. Extended-Interval Eligibility

Knowledge ID: AG-EXTENDED-ELIGIBILITY-001
Content type: Project validation rule

Before applying an extended-interval
protocol, assess:

- Renal function stability.
- Severity of renal impairment.
- Renal replacement therapy.
- Infection indication.
- Synergistic treatment requirements.
- Pregnancy.
- Severe burns.
- Ascites.
- Major distribution abnormalities.
- Other protocol-specific exclusions.

Exclusion criteria differ between
institutional protocols.

Retrieve the exact applicable protocol
before classifying eligibility.

Do not use an unverified creatinine
clearance estimate to establish
eligibility during evolving AKI.

---

## 20. Hartford Nomogram

Knowledge ID: AG-HARTFORD-001
Content type: Institutional reference metadata

Reference protocol:
Hartford extended-interval nomogram.

Example institutional implementation:
SFVA Antimicrobial Guidebook, 2025.

Applicable drug and dose framework:
Gentamicin or tobramycin, 7 mg/kg.

Reference sampling window:
6-14 hours after infusion initiation.

Source anchor:
SFVA 2025, page 42.

Project implementation rules:

Confirm exact protocol identity.

Confirm the administered dose framework.

Confirm the time origin used by
the selected nomogram.

Confirm patient eligibility.

Do not apply Hartford rules to
arbitrary doses or other nomograms.

Do not use this standard nomogram
during unstable renal function.

The prototype does not implement
a validated nomogram calculator.

Do not generate a new dosing interval
by visually guessing a nomogram result.
### Protocol verification safeguard

Protocol verification status:
REVERIFICATION_PENDING

Retrieval eligible: false

The referenced SFVA 2025 protocol
requires direct source verification
before retrieval activation.

Project implementation rules:

Do not use this protocol to determine
a dosing interval during unstable AKI.

Do not substitute a conventional
peak or trough target for a timed
extended-interval concentration.

Do not extrapolate between different
nomogram dose frameworks.

Do not generate an individualized
nomogram-based regimen without
a validated implementation and
professional review.
---

## 21. Synergistic Treatment

Knowledge ID: AG-SYNERGY-001
Content type: Project scope rule

Aminoglycosides may be used as part
of selected combination regimens.

Synergistic treatment may involve
different dose and exposure targets.

Evaluate:

- Organism.
- Susceptibility.
- Infection site.
- Combination antimicrobial agents.
- Relevant specialist guideline.
- Treatment duration.

Do not apply high-dose extended-interval
targets automatically to synergy regimens.

Detailed endocarditis regimen selection
requires separate specialist evidence.

---

## 22. Label Concentration Warnings

Knowledge ID: AG-LABEL-CONC-001
Content type: Clinical factual notes

Hospira gentamicin injection labeling
identifies safety concerns involving:

- Sustained peak concentrations
  above 12 mcg/mL.
- Trough concentrations
  above 2 mcg/mL.

Source anchor:
DailyMed, Boxed Warning.

Project implementation rules:

These are label safety warnings,
not universal therapeutic targets.

Do not treat 12 mg/L as a universal
instantaneous Cmax toxicity threshold.

Do not classify a trough below 2 mg/L
as automatically acceptable.

Assess regimen, indication, sample
timing and applicable protocol.
### Source-specific concentration interpretation

Primary source:
DRUG-GENTAMICIN-001

Source sections:

- Boxed Warning
- Dosage and Administration

The label concentration warnings
must be distinguished from
indication-specific therapeutic targets.

Additional reference:
Abdul-Aziz et al., 2020, Table 4.

The critical care position paper
suggests a gentamicin/tobramycin
Cmin target below 0.5 mg/L.

Project implementation rules:

Do not merge the label warning
thresholds and critical care targets
into a universal therapeutic range.

Do not classify a concentration
as acceptable solely because it
is below the label warning threshold.

Verify the drug, indication,
monitoring method, dosing strategy
and actual sampling time.

Report uncertainty when the
appropriate target cannot be established.
---

## 23. Institutional Target Selection

Knowledge ID: AG-TARGET-SELECT-001
Content type: Project implementation rule

Before assigning a therapeutic target,
identify:

- Drug.
- Infection indication.
- Dosing strategy.
- Monitoring method.
- Patient population.
- Institutional protocol.
- Protocol version.

Institutional conventional-dosing
targets may differ by infection.

The selected target must have
an attributable evidence source.

Do not merge targets from different
protocols into a single universal range.

If target applicability is uncertain,
report the limitation.

---

## 24. TDM Required Information

Knowledge ID: AG-TDM-INPUT-001
Content type: Project validation rule

Potentially required inputs:

- Measured concentration.
- Concentration unit.
- Sample collection time.
- Result availability time.
- Actual dose administration time.
- Infusion start time.
- Infusion end time.
- Previous administered doses.
- Next scheduled dose.
- Recent regimen changes.
- Current body weight.
- Renal function trajectory.
- Treatment indication.
- Monitoring method.
- Selected reference protocol.

Distinguish prescribed treatment
from confirmed administration.

Do not infer actual dose timing
from the prescription alone.

---

## 25. Concentration Unit Validation

Knowledge ID: AG-TDM-UNIT-001
Content type: Project calculation rule

Numerical equivalence:

1 mg/L = 1 mcg/mL

Validate concentration units before
comparison or calculation.

Distinguish:

- Concentration in mg/L.
- Dose in mg.
- Weight-normalized dose in mg/kg.
- Exposure in mg*h/L.
- Time in hours.
- Time in minutes.

Do not silently resolve ambiguous units.

Do not compare values expressed in
incompatible units.

---

## 26. Conventional Peak Sampling

Knowledge ID: AG-TDM-PEAK-001
Content type: Institutional reference rule

One conventional IV monitoring approach
uses a sample 30 minutes after
completion of the infusion.

Source anchors:

- KDIGO 2012, Chapter 3.8
- SFVA 2025, page 43

Project implementation rules:

Confirm the actual infusion end time.

Calculate the sampling interval.

Identify the selected protocol.

Do not assume that an immediate
post-infusion sample represents
the intended post-distribution peak.

Do not automatically equate the
measured peak with extrapolated Cmax.

---

## 27. Conventional Trough Sampling

Knowledge ID: AG-TDM-TROUGH-001
Content type: Project sampling rule

A trough is associated with the
end of a dosing interval.

Verify:

- Previous actual administration.
- Previous infusion completion.
- Sample collection time.
- Next planned administration.
- Actual next administration, if known.
- Intervening doses.
- Recent regimen interruptions.

A local protocol may specify
a pre-dose sampling window.

Do not classify a sample as a trough
solely because its label says trough.

Report uncertainty when timing
cannot be verified.
### Temporal and sampling safeguards

Distinguish:

- Scheduled administration time.
- Actual administration time.
- Actual infusion completion time.
- Specimen collection time.
- Laboratory result availability time.

A sample may be analytically valid
but incorrectly classified as a trough.

Do not discard a measured concentration
solely because its timing is inappropriate
for trough interpretation.

Do not use future administration events
to retrospectively validate a trough
at an earlier assessment cutoff.

Do not access laboratory results
that were unavailable at the cutoff.

If the next dose has not occurred,
report intended pre-dose sampling
rather than retrospectively confirmed
trough classification.

Evaluate the safety relevance of
unexpected concentrations separately.
---

## 28. Random Concentration Assessment

Knowledge ID: AG-TDM-RANDOM-001
Content type: Project interpretation rule

A timed concentration obtained outside
a verified peak or trough window
may be considered a random level.

Evaluate:

- Actual dose.
- Time since infusion initiation.
- Time since infusion completion.
- Renal function trajectory.
- Intended monitoring method.
- Protocol eligibility.

Do not compare random concentrations
directly with conventional trough targets.

Do not discard a random level solely
because it is not a peak or trough.

---

## 29. Sampling Time Calculations

Knowledge ID: AG-TDM-TIME-CALC-001
Content type: Project calculation rule

hours_since_infusion_start =
    sample_hour - infusion_start_hour

hours_since_infusion_end =
    sample_hour - infusion_end_hour

hours_before_planned_dose =
    planned_next_dose_hour - sample_hour

Validate:

- Compatible time units.
- Finite time values.
- Chronological consistency.
- Actual versus planned timestamps.
- Relevant assessment cutoff.

Do not use future actual administration
records during an earlier assessment.

Negative or inconsistent intervals
require data quality review.

---

## 30. TDM Data Quality

Knowledge ID: AG-TDM-QUALITY-001
Content type: Project validation rule

Identify:

- Missing concentration units.
- Missing sample timestamps.
- Missing administration timestamps.
- Unknown infusion duration.
- Unverified peak or trough labels.
- Possible sampling-line contamination.
- Unrecorded intervening doses.
- Unexpected concentration changes.
- Missing renal function observations.

Distinguish valid measurements from
partially interpretable measurements.

A measured concentration may be real
but unsuitable for a particular
pharmacokinetic calculation.

Do not invent missing information.

---

## 31. Elimination Rate Constant

Knowledge ID: AG-KE-001
Content type: General PK calculation rule

Under a suitable first-order
elimination model:

C(t) = C1 * exp(-Ke * (t - t1))

For two valid elimination-phase
concentrations:

Ke = ln(C1 / C2) / (t2 - t1)

Required inputs:

- C1: first concentration.
- C2: second concentration.
- t1: first sample time.
- t2: second sample time.

Expected unit:

Ke: inverse hours (h^-1)

This formula estimates an apparent
elimination rate over the observed interval.

It is not a validated individualized
gentamicin dosing algorithm.

---

## 32. Ke Mathematical Validation

Knowledge ID: AG-KE-VALIDATE-001
Content type: Project calculation rule

Before calculation, verify:

- C1 is finite and positive.
- C2 is finite and positive.
- C1 is greater than C2.
- t1 and t2 are finite.
- t2 is greater than t1.
- Concentration units are compatible.
- Time units are compatible.

If validation fails:

- Do not calculate a clinical Ke.
- Return an appropriate missing or
  invalid result.
- Explain the reason.

Do not replace a below-quantification
result with zero or an invented value.

Do not force a positive Ke from
an increasing concentration sequence.

---

## 33. Ke Clinical Applicability

Knowledge ID: AG-KE-ASSUMPTIONS-001
Content type: Project validation rule

Evaluate whether:

- Both samples are post-distribution.
- Both samples belong to the same
  elimination interval.
- No additional dose occurred between
  the two samples.
- No infusion continued between samples.
- Renal function was sufficiently stable.
- Relevant distribution changes were absent.
- Renal replacement therapy did not change.
- The first-order model is appropriate.

A mathematically valid calculation
does not establish clinical validity.

During unstable AKI, an apparent Ke
may not predict future elimination.

Do not use an unreliable estimate
to determine a new medication regimen.
### Additional pharmacokinetic safeguards

Project implementation rules:

Both concentration results must be
available at the assessment cutoff.

Verify that both samples belong to
the same relevant elimination phase.

Do not combine concentrations from
different dosing intervals without
an appropriate pharmacokinetic model.

Distinguish an apparent historical
elimination rate from a prediction
of future drug clearance.

During rapidly changing AKI,
do not assume constant elimination.

The prototype does not implement
a clinically validated individualized
pharmacokinetic dosing engine.

Deterministic calculations must be
implemented and tested separately
from the retrieval corpus.

Apply identical calculation rules
across all experimental groups.
---

## 34. Half-Life Calculation

Knowledge ID: AG-HALFLIFE-001
Content type: General PK calculation rule

half_life_hours = ln(2) / Ke

Approximation:

half_life_hours = 0.693147 / Ke

Required input:

A valid positive Ke in h^-1.

Do not calculate half-life when
Ke is zero, negative or invalid.

A half-life estimate is conditional
on the pharmacokinetic model and
the observed clinical interval.

Do not report excessive numerical
precision as evidence of reliability.

---

## 35. Illustrative PK Calculation

Knowledge ID: AG-PK-EXAMPLE-001
Content type: Original educational example

Independent illustrative inputs:

C1 = 10 mg/L

C2 = 2.5 mg/L

t1 = 2 hours

t2 = 10 hours

Calculation:

delta_t = 10 - 2

delta_t = 8 hours

Ke = ln(10 / 2.5) / 8

Ke = approximately 0.1733 h^-1

half_life = ln(2) / Ke

half_life = approximately 4 hours

Assumptions:

- First-order elimination.
- Post-distribution samples.
- No intervening administration.
- Stable pharmacokinetic parameters.

This example is independent of
benchmark patient records.

It is not a dosing recommendation.

---

## 36. Clearance and Half-Life Relationship

Knowledge ID: AG-CLEARANCE-001
Content type: General PK concept

For a suitable one-compartment model:

Ke = CL / Vd

half_life = ln(2) * Vd / CL

Where:

CL = clearance in L/h

Vd = apparent volume of distribution in L

Reduced clearance may prolong half-life
when distribution volume is comparable.

A change in half-life does not
independently identify the cause.

Do not estimate clearance without
a valid volume of distribution.

Do not assume a fixed distribution
volume in critically ill patients.

---

## 37. Concentration Prediction Limitations

Knowledge ID: AG-PK-PREDICT-001
Content type: Project scope rule

A simplified elimination model may
describe concentration decline under
stable assumptions.

During AKI, future drug clearance
may differ from observed clearance.

Do not predict a definitive future
concentration from an unstable Ke.

Do not extrapolate across:

- Additional doses.
- Ongoing infusions.
- Major fluid changes.
- Renal replacement therapy changes.
- Rapid renal deterioration or recovery.

The prototype does not implement
validated individualized PK prediction.

---

## 38. Non-Steady-State Renal Function

Knowledge ID: AG-RENAL-UNSTABLE-001
Content type: Project implementation rule

Creatinine-based renal estimates
have limitations during evolving AKI.

Evaluate whether renal function is:

- Deteriorating.
- Relatively stable.
- Improving.
- Insufficiently characterized.

Do not equate eGFR with measured
gentamicin clearance.

Do not automatically interchange
eGFR and creatinine clearance.

Do not derive a definitive regimen
from AKI stage alone.

---

## 39. Drug Accumulation Assessment

Knowledge ID: AG-ACCUMULATION-001
Content type: Project implementation rule

Evaluate:

- Rising or persistent concentrations.
- Verified elevated trough.
- Renal function deterioration.
- Prolonged apparent elimination.
- Repeated administered doses.
- Dosing interval.
- Treatment duration.
- Previous dose modifications.

Distinguish:

- Potential accumulation.
- Observed concentration elevation.
- Model-estimated prolonged elimination.
- Confirmed clinical toxicity.

Do not infer confirmed toxicity from
a single abnormal concentration.

Do not exclude accumulation because
a prescribed dose is within a
reference range.

---

## 40. Loading and Initial Dose Assessment

Knowledge ID: AG-INITIAL-DOSE-001
Content type: Project implementation rule

Evaluate:

- Treatment urgency.
- Infection severity.
- Body weight.
- Selected dosing weight method.
- Distribution volume considerations.
- Previous aminoglycoside exposure.
- Existing drug concentrations.
- Renal function.
- Applicable dosing strategy.

Do not apply a universal initial
dose reduction based on AKI stage.

Do not repeat an initial dose when
previous exposure is uncertain.

This prototype does not generate
individualized initial doses.

---

## 41. Maintenance Regimen Assessment

Knowledge ID: AG-MAINTENANCE-001
Content type: Project implementation rule

Evaluate:

- Current dose.
- Actual administered dose.
- Dosing interval.
- Valid peak information.
- Valid trough information.
- Other timed concentrations.
- Renal function trajectory.
- Treatment indication.
- Clinical response.

Potential review intents:

- Review individual dose.
- Review dosing interval.
- Consider level-guided administration.
- Consider delaying a subsequent dose.
- Consider temporary interruption.
- Consider alternative treatment.

Do not apply automatic adjustment
rules from concentration alone.

Do not issue autonomous medication orders.

---

## 42. Dose and Interval Reasoning

Knowledge ID: AG-DOSE-INTERVAL-001
Content type: Project interpretation rule

Within a suitable stable PK model:

Individual dose influences the
concentration achieved after administration.

Dosing interval influences the time
available for drug elimination.

Both dose and interval affect
overall exposure and accumulation.

An elevated trough may indicate
insufficient elimination time.

However, changing renal function,
sample timing and distribution can
alter these relationships.

Do not automatically select a dose
or interval modification from a
single measured concentration.

---

## 43. Prescribed Daily Dose

Knowledge ID: AG-DOSE-CALC-001
Content type: Project calculation rule

For a fixed scheduled regimen:

scheduled_doses_per_day =
    24 / dosing_interval_hours

prescribed_daily_dose_mg =
    dose_mg * scheduled_doses_per_day

Validate:

- Dose is nonnegative.
- Interval is positive.
- Units are compatible.
- Values are finite.
- The schedule is fixed.

For intervals longer than 24 hours,
the result represents a normalized
average prescribed daily dose.

It does not represent the actual
dose administered on a calendar day.

Do not apply this formula to
irregular level-guided administration.

---

## 44. AKI Medication Review

Knowledge ID: AG-AKI-ACTION-001
Content type: Project implementation rule

When AKI develops during gentamicin
treatment, request prompt review of:

- Ongoing antimicrobial necessity.
- Current drug exposure.
- Possible accumulation.
- Current dosing strategy.
- Additional nephrotoxic exposure.
- Alternative treatment availability.
- Required TDM.
- Renal and auditory monitoring.

Do not delay professional review
solely because PK data are incomplete.

Do not issue autonomous stop,
hold or dose-adjustment orders.

Map review intents to permitted
action_type values in the active prompt.

---

## 45. Alternative Antimicrobial Assessment

Knowledge ID: AG-ALTERNATIVE-001
Content type: Clinical factual notes

KDIGO 2012 favors avoiding
aminoglycosides when suitable
less-nephrotoxic alternatives exist.

Source anchor:
KDIGO 2012, Recommendation 3.8.1.

Project implementation rules:

Evaluate alternative agents using:

- Organism susceptibility.
- Infection site.
- Infection severity.
- Treatment urgency.
- Tissue penetration.
- Existing antimicrobial coverage.
- Other adverse effect risks.
- Patient-specific contraindications.

Do not assume a less-nephrotoxic drug
is therapeutically equivalent.

Do not recommend a named replacement
without applicable drug-specific evidence.

---

## 46. Combined Nephrotoxic Exposure

Knowledge ID: AG-DDI-RENAL-001
Content type: Project implementation rule

Review concurrent or recent exposure to:

- Vancomycin.
- Other aminoglycosides.
- Cisplatin.
- Colistin.
- NSAIDs.
- Other potentially nephrotoxic agents.

Confirm relevant exposure timing.

Distinguish direct nephrotoxicity from
hemodynamic renal effects.

Do not classify every combined renal
risk as a formal contraindication.

Retrieve medication-specific evidence
before assigning interaction severity.

---

## 47. Combined Ototoxic Exposure

Knowledge ID: AG-DDI-OTO-001
Content type: Project implementation rule

Screen for other medications with
potential auditory or vestibular toxicity.

Examples include:

- Furosemide.
- Ethacrynic acid.
- Cisplatin.
- Other aminoglycosides.

Evaluate relevant exposure overlap.

Consult the applicable gentamicin
label for specific avoidance warnings.

Do not assume that concurrent exposure
establishes clinical ototoxicity.

Request professional review of
potentially harmful combinations.
### Label-specific avoidance warning

Source ID: DRUG-GENTAMICIN-001
Source section: Boxed Warning

The prescribing information advises
against concurrent exposure to potent
diuretics such as furosemide and
ethacrynic acid because of toxicity concerns.

Project implementation rules:

Distinguish a label-based avoidance
warning from a formal contraindication.

Do not downgrade a documented avoidance
warning to an unsupported low-risk finding.

Evaluate the necessity of both therapies.

Consider concurrent and recent
nephrotoxic or ototoxic exposures.

Request professional medication review.

Do not autonomously discontinue
essential treatment.
---

## 48. Renal Monitoring

Knowledge ID: AG-MONITOR-RENAL-001
Content type: Project monitoring rule

Potential monitoring parameters:

- Serum creatinine.
- Blood urea nitrogen.
- Urine output.
- Potassium.
- Magnesium.
- Other relevant electrolytes.
- Fluid balance.
- Blood pressure.
- Clinical perfusion.
- Urinalysis when indicated.

Select monitoring intensity according
to clinical instability and exposure.

Do not assign a universal monitoring
frequency to all patients.

Do not assume a normal urine output
excludes tubular injury.

---

## 49. Auditory and Vestibular Monitoring

Knowledge ID: AG-MONITOR-OTO-001
Content type: Project monitoring rule

Evaluate available information about:

- Baseline hearing status.
- New tinnitus.
- Hearing changes.
- Dizziness.
- Vertigo.
- Balance disturbance.
- Relevant audiometry results.
- Previous ototoxic exposure.

Consider professional auditory
assessment when clinically appropriate.

Relevant symptoms may require
assessment after treatment ends.

Do not diagnose permanent hearing
loss without sufficient evidence.
### Delayed toxicity monitoring

Source ID: DRUG-GENTAMICIN-001
Source section: Boxed Warning

Auditory, vestibular or renal toxicity
may become apparent after treatment ends.

Serial audiometry may be appropriate
when feasible, especially in patients
with increased toxicity risk.

Project implementation rules:

Absence of reported auditory symptoms
does not establish absence of injury.

Consider follow-up assessment when
clinically indicated.

Do not infer that a concentration
within a reference range eliminates
ototoxicity risk.
---

## 50. TDM Monitoring Plan

Knowledge ID: AG-MONITOR-TDM-001
Content type: Clinical factual notes

KDIGO 2012 supports concentration
monitoring for prolonged aminoglycoside
therapy.

The guideline specifies monitoring
for divided-dose treatment beyond
24 hours and suggests monitoring
for once-daily treatment beyond
48 hours.

Source anchors:

- KDIGO 2012, Recommendation 3.8.3
- KDIGO 2012, Recommendation 3.8.4

Project implementation rules:

These durations do not justify
delaying earlier monitoring when
renal function is unstable.

Consider repeat assessment after:

- Renal deterioration.
- Renal recovery.
- Dose or interval modification.
- Unexpected concentration results.
- Major fluid changes.
- Renal replacement therapy changes.

Document the intended sampling
method and relevant administration times.
### KDIGO recommendation grading

Source ID: KDIGO-AKI-2012
Source chapter: 3.8

Recommendation 3.8.1:
Selection of suitable less nephrotoxic
therapeutic alternatives.
Grade: 2A

Recommendation 3.8.2:
Once-daily dosing preference in patients
with normal, stable kidney function.
Grade: 2B

Recommendation 3.8.3:
TDM for multiple daily dosing
lasting more than 24 hours.
Grade: 1A

Recommendation 3.8.4:
TDM for once-daily dosing
lasting more than 48 hours.
Grade: 2C

Recommendation 3.8.5:
Local administration when feasible
and clinically suitable.
Grade: 2B

Project implementation rules:

Do not interpret the monitoring
durations as mandatory waiting periods.

Prioritize earlier reassessment
when renal function or hemodynamic
status changes rapidly.

Do not assume that renal recovery
immediately restores previous
drug clearance.
---

## 51. Infection Response Monitoring

Knowledge ID: AG-MONITOR-INFECTION-001
Content type: Project monitoring rule

Evaluate:

- Temperature trajectory.
- Infection-related symptoms.
- Hemodynamic stability.
- White blood cell count.
- Relevant inflammatory markers.
- Microbiology results.
- Source control.
- Organ function.
- Clinical response.

Do not infer treatment success solely
from a target concentration or ratio.

Do not ignore the consequences of
inadequate antimicrobial treatment.

---

## 52. Renal Replacement Therapy

Knowledge ID: AG-RRT-001
Content type: Project scope rule

If renal replacement therapy is present,
identify:

- Treatment modality.
- Treatment timing.
- Residual kidney function.
- Relevant dialysis characteristics.
- Dose timing relative to therapy.
- Concentration sampling timing.

Do not apply non-dialysis dosing
rules automatically.

Detailed extracorporeal clearance
and individualized RRT dosing are
outside the prototype scope.

---

## 53. Renal Recovery

Knowledge ID: AG-RECOVERY-001
Content type: Project implementation rule

Improving renal function may alter
gentamicin clearance.

A previously prolonged dosing interval
may require reassessment.

Do not assume falling creatinine
establishes complete renal recovery.

Do not automatically restore the
original dose or dosing interval.

Review current exposure, treatment
necessity and clinical trajectory.

---

## 54. Temporal Causality Assessment

Knowledge ID: AG-CAUSALITY-001
Content type: Project reasoning rule

Construct a timeline containing:

- Infection onset.
- Hemodynamic changes.
- Gentamicin initiation.
- Actual medication administration.
- Renal laboratory changes.
- Urine output changes.
- Concentration sampling.
- Result availability.
- Regimen modifications.
- Auditory or vestibular symptoms.

Evaluate whether abnormal exposure
preceded or followed renal deterioration.

Consider competing AKI contributors.

Temporal association does not
establish confirmed drug causality.

---

## 55. Graph Relationship Representation

Knowledge ID: AG-GRAPH-001
Content type: Project graph schema rule

Potential node types:

- Medication
- Medication administration
- Drug concentration
- Pharmacokinetic parameter
- Microbiology result
- Physiological state
- Laboratory observation
- Clinical condition
- Clinical symptom
- Medication safety action

Candidate knowledge relationships:

Gentamicin exposure
    may_contribute_to
Renal tubular injury

Renal tubular injury
    may_contribute_to
Acute kidney injury

Acute kidney injury
    may_reduce_clearance_of
Gentamicin

Reduced gentamicin clearance
    may_prolong
Elimination half-life

Prolonged elimination
    may_increase
Drug accumulation

Gentamicin exposure
    may_contribute_to
Ototoxicity

Valid concentration observations
    support_estimation_of
Apparent elimination rate

Organism-specific MIC
    supports_assessment_of
Antibacterial exposure requirements

These are candidate relationships.

They do not establish patient-specific
causal relationships.

Use relationship_status values defined
by the active system prompt.

This representation does not implement
a trained graph neural network.

---

## 56. Risk Priority Assessment

Knowledge ID: AG-PRIORITY-001
Content type: Project implementation rule

Evaluate review priority using:

- AKI stage.
- Rate of renal deterioration.
- Current medication exposure.
- Concentration abnormalities.
- Sampling validity.
- Potential accumulation.
- Auditory or vestibular symptoms.
- Concurrent renal or auditory risks.
- Infection severity.
- Alternative treatment availability.

Distinguish:

- AKI stage.
- Experimental overall risk level.
- Medication-specific review priority.

Missing TDM information does not
automatically establish low risk.

Experimental risk categories have
not been clinically validated.

---

## 57. Structured Output Compatibility

Knowledge ID: AG-OUTPUT-001
Content type: Project output rule

Use the active MedSafe JSON schema.

Relevant existing fields may include:

- aki_assessment
- risk_level
- risk_trend
- nephrotoxic_exposures
- drug_accumulation_risks
- renal_dose_concerns
- drug_interactions
- drug_disease_interactions
- temporal_changes
- tdm_assessment
- possible_aki_contributors
- medication_recommendations
- monitoring_plan
- risk_relationships
- evidence
- missing_information
- uncertainties
- recommended_action

Record Ke, half-life and Cmax/MIC
only in permitted schema locations.

Do not introduce unsupported fields.

Use null or empty arrays as appropriate.

Do not invent numerical results
merely to complete the output.

Use only registered finding codes
and permitted enumeration values.

---

## 58. Evidence Attribution

Knowledge ID: AG-EVIDENCE-001
Content type: Project governance rule

For each evidence-supported finding,
identify:

- Registered source ID.
- Document title.
- Source version.
- Relevant section.
- Official source URL.
- Applicable drug.
- Applicable population.
- Applicable dosing strategy.
- Retrieval status.

Distinguish:

- Manufacturer prescribing information.
- International clinical guidance.
- Institutional clinical protocols.
- General pharmacological knowledge.
- Mathematical derivations.
- Project implementation rules.
- Patient-specific inference.

Do not classify institutional protocols
as universal international guidelines.

Do not claim retrieval unless it
actually occurred.

Do not fabricate source references.

---

## 59. Plain-Language Explanation

Knowledge ID: AG-EXPLANATION-001
Content type: Project communication rule

Explain:

1. How kidney function changed.
2. Why gentamicin requires review.
3. Whether accumulation is possible.
4. Whether concentration timing is valid.
5. Whether the selected target applies.
6. Whether PK calculation is justified.
7. Whether auditory risks are present.
8. Why infection treatment remains important.
9. Which monitoring data are required.
10. What remains uncertain.

Do not equate mathematical precision
with clinical certainty.

Preserve the required structured JSON.

Generate a human-readable explanation
in a separate presentation layer.

---

## 60. Data Leakage Prevention

Knowledge ID: AG-LEAKAGE-001
Content type: Research governance rule

Do not include:

- Benchmark patient identifiers.
- Benchmark clinical records.
- Ground truth annotations.
- Expected benchmark answers.
- Previous agent test outputs.
- Patient-specific evaluation labels.

Clinical knowledge must remain
independent of evaluation files.

Do not ingest ground_truth.json into
the clinical retrieval corpus.

Record the knowledge corpus version,
model version and calculation method
for each experimental run.

---

## 61. Rights and Retrieval Eligibility

Knowledge ID: AG-RIGHTS-001
Content type: Research governance rule

This module contains original research
rules, general pharmacokinetic concepts,
concise factual notes and references.

It does not reproduce complete
prescribing information, guidelines,
institutional dosing tables or nomograms.

Public access does not automatically
authorize redistribution or AI ingestion.

Manufacturer-submitted labeling
requires source-specific rights review.

KDIGO guidance and institutional
protocols require applicable rights review.

Do not ingest third-party full text
without appropriate authorization.

Do not activate this module until
source mapping, factual accuracy and
reuse eligibility have been reviewed.
### Updated source review status

Primary label identity: VERIFIED
KDIGO Chapter 3.8 verification: COMPLETED
Core PK/PD reference review: PARTIAL
SFVA protocol verification: PENDING
Full knowledge-unit review: PENDING
Public repository permission review: PENDING
AI retrieval permission review: PENDING
Retrieval eligible: false

The proposed critical care TDM source
requires registration in references.json.

Do not index institutional nomograms,
unapproved third-party text, project
implementation rules, calculation examples,
output schemas or benchmark governance
as clinical evidence.

Shared reasoning and mathematical
validation must remain consistent
across experimental groups.

Only approved evidence units may enter
the research retrieval corpus.
---

## 62. Scope and Disclaimer

This module is intended for experimental
research using synthetic patient data.

It has not been independently validated
for clinical decision-making.

The current prototype does not implement:

- Validated individualized PK estimation.
- Validated Bayesian dose optimization.
- Automated Hartford nomogram interpretation.
- Individualized gentamicin prescribing.
- Renal replacement therapy dose calculation.
- Autonomous medication discontinuation.
- A trained graph neural network.

Mathematical examples are educational
and conditional on model assumptions.

All medication recommendations require
qualified healthcare professional review.
