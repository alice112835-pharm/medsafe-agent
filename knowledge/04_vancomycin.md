
# Vancomycin Renal Safety and Therapeutic Drug Monitoring

## Document Metadata

- Module ID: KB-04
- Document ID: MEDSAFE-VANCOMYCIN-001
- Document version: 1.0.1
- Last source verification: 2026-12-07
- Drug: Vancomycin hydrochloride
- Drug class: Glycopeptide antibiotic
- Population: Adult hospitalized patients
- Clinical setting: Acute and critical care
- Primary route: Intravenous
- Reference jurisdiction: United States
- Consensus guideline version: 2020
- Guideline publication status: FINAL
- Document type: Independently authored research rules
- Clinical review status: PENDING
- Permission review status: PENDING
- Retrieval eligibility: PENDING
- Research use only: true

This module supports experimental assessment
of vancomycin safety during acute kidney injury.

It integrates medication exposure, renal function
trajectory, therapeutic drug monitoring and
antimicrobial treatment considerations.

It does not implement a validated pharmacokinetic
model or authorize autonomous prescribing.

---

## 1. Source Registry

Knowledge ID: VAN-SOURCE-001
Content type: Source metadata

### Primary consensus guideline

Authors:
Rybak MJ, Le J, Lodise TP, et al.

Title:
Therapeutic monitoring of vancomycin for
serious methicillin-resistant Staphylococcus
aureus infections: A revised consensus
guideline and review.

Organizations:

- American Society of Health-System Pharmacists
- Infectious Diseases Society of America
- Pediatric Infectious Diseases Society
- Society of Infectious Diseases Pharmacists

Publication year:
2020

Journal:
American Journal of Health-System Pharmacy

Volume and issue:
77(11)

Pages:
835-864

DOI:
10.1093/ajhp/zxaa036

Official guideline URL:
https://www.idsociety.org/practice-guideline/vancomycin/

Full publication:
https://doi.org/10.1093/ajhp/zxaa036

Relevant sections:

- Primary recommendations
- Therapeutic monitoring
- Adult dosing and monitoring
- Loading doses
- Renal replacement therapy

### FDA prescribing information

Title:
Vancomycin Injection

Jurisdiction:
United States

Label year:
2025

FDA application:
NDA 050671

Official URL:
https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/050671s036lbl.pdf

Relevant sections:

- Dosage and Administration
- Warnings and Precautions
- Nephrotoxicity
- Drug Interactions
- Renal Impairment
- Clinical Pharmacology

### DailyMed prescribing information

Title:
Vancomycin Hydrochloride for Injection

Label year:
2025

Set ID:
0543b2b5-b1c7-4ad6-b38c-3be0086f0e06

Official URL:
https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0543b2b5-b1c7-4ad6-b38c-3be0086f0e06

Relevant sections:

- Dosage and Administration
- 5.1 Infusion Reactions
- 5.2 Nephrotoxicity
- 7.2 Piperacillin-Tazobactam
- Renal Impairment
- Clinical Pharmacology

Resolve all source identifiers against
references.json before activating retrieval.

Do not invent registered source identifiers.
### Source identity and version reconciliation

Existing registered source:
DRUG-VANCOMYCIN-001

Manufacturer:
Baxter Healthcare Corporation

Formulation:
Premixed intravenous solution

Prescribing information revision:
2025-05

DailyMed Set ID:
99e523d8-9bde-43cb-8434-497015e5dcbd

Official URL:
https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=99e523d8-9bde-43cb-8434-497015e5dcbd

Additional DailyMed source:

Manufacturer:
Glenmark Pharmaceuticals

Formulation:
Lyophilized powder for injection

Prescribing information revision:
2025-08

DailyMed Set ID:
0543b2b5-b1c7-4ad6-b38c-3be0086f0e06

Proposed source ID:
DRUG-VANCOMYCIN-002

FDA 2025 label:

Application:
NDA 050671

Proposed source ID:
DRUG-VANCOMYCIN-003

The proposed source IDs remain pending
formal registration in references.json.

Do not merge formulation-specific
instructions or assume identical versions
across different label records.

Consensus guideline source ID:
VANCOMYCIN-TDM-2020
---

## 2. Drug Identification

Knowledge ID: VAN-IDENTITY-001
Content type: Project identification rule

Recognize:

- Vancomycin
- Vancomycin hydrochloride

Confirm:

- Active ingredient.
- Formulation.
- Administration route.
- Treatment indication.
- Prescribed dose.
- Administration interval.
- Infusion duration.
- Treatment start and stop times.

Distinguish intravenous treatment from
oral vancomycin therapy.

Do not automatically apply systemic
intravenous exposure targets to oral therapy.

This module primarily addresses
intermittent intravenous administration.

Continuous infusion and oral therapy
require separate assessment rules.

---

## 3. Antimicrobial Treatment Assessment

Knowledge ID: VAN-INDICATION-001
Content type: Project implementation rule

Evaluate available information about:

- Infection site.
- Infection severity.
- Suspected pathogen.
- Confirmed pathogen.
- Culture results.
- Susceptibility results.
- MIC value.
- MIC measurement method.
- Clinical response.
- Treatment duration.
- Source control.

Distinguish empirical treatment from
pathogen-directed treatment.

Do not assume that vancomycin exposure
establishes a confirmed MRSA infection.

Do not invent microbiology results.

Do not classify a negative or missing
culture as proof that infection is absent.

---

## 4. Pharmacokinetic Characteristics

Knowledge ID: VAN-PK-001
Content type: Project pharmacokinetic rule

Vancomycin exposure depends on:

- Administered dose.
- Dosing interval.
- Infusion duration.
- Volume of distribution.
- Drug clearance.
- Residual kidney function.
- Renal replacement therapy.

Renal elimination is clinically important
for systemic vancomycin therapy.

Reduced clearance may increase drug
exposure and prolong elimination.

Critical illness may alter both drug
distribution and clearance.

Do not assume that pharmacokinetic
parameters remain constant throughout
an AKI episode.

---

## 5. Nephrotoxicity

Knowledge ID: VAN-NEPHROTOX-001
Content type: Clinical factual notes

Vancomycin-associated AKI may involve
tubular or interstitial injury.

Renal safety concerns increase with
excessive exposure, longer treatment,
concurrent renal risk medications and
patient susceptibility.

Source anchor:

- FDA Vancomycin Injection label:
  Section 5.2
- DailyMed:
  Section 5.2 Nephrotoxicity

Project implementation rules:

Distinguish a recognized medication
safety concern from confirmed causality.

Do not diagnose vancomycin-induced AKI
from serum creatinine elevation alone.

---

## 6. Bidirectional Renal Risk

Knowledge ID: VAN-BIDIRECTIONAL-001
Content type: Project reasoning rule

Evaluate two possible directions.

Direction A:

Increased vancomycin exposure
    may increase
Renal injury risk

Direction B:

Reduced kidney function
    may reduce
Vancomycin clearance

Reduced vancomycin clearance
    may increase
Drug exposure

Both pathways may coexist.

Determine which observations occurred
before or after the renal deterioration.

Do not infer causal direction from
a single concentration measurement.

Report unresolved causal uncertainty.

---

## 7. Patient Susceptibility Assessment

Knowledge ID: VAN-RISK-001
Content type: Project implementation rule

Evaluate:

- Baseline kidney dysfunction.
- Current AKI status.
- Creatinine trajectory.
- Urine output.
- Critical illness.
- Infection and sepsis.
- Hemodynamic instability.
- Possible volume depletion.
- Duration of vancomycin therapy.
- Concurrent nephrotoxic medications.
- Previous drug exposure.
- Relevant comorbidities.

Distinguish documented risk factors
from suspected conditions.

Missing information must not be
interpreted as absence of risk.

---

## 8. AKI Assessment

Knowledge ID: VAN-AKI-001
Content type: Project implementation rule

Apply the AKI assessment rules in:

01_aki_definition_staging.md

Evaluate:

- Baseline serum creatinine.
- Current serum creatinine.
- Absolute creatinine change.
- Relative creatinine change.
- Observation duration.
- Urine output criteria.
- Available AKI stage.
- Renal function trajectory.

A creatinine result within a laboratory
reference interval does not exclude AKI.

Do not use future observations when
evaluating an earlier assessment time.

Do not infer AKI stage from a
vancomycin concentration.

---

## 9. Unstable Renal Function

Knowledge ID: VAN-RENAL-UNSTABLE-001
Content type: Project pharmacokinetic rule

Creatinine-based renal function estimates
have limitations during rapidly changing
kidney function.

Evaluate whether serum creatinine
is increasing, decreasing or stable.

Do not assume that current eGFR or
creatinine clearance accurately represents
instantaneous drug clearance during AKI.

Do not automatically interchange eGFR
and creatinine clearance.

Do not derive a definitive maintenance
regimen from AKI stage alone.

When kidney function is unstable,
request individualized pharmacokinetic
and professional assessment.

---

## 10. AUC Definition

Knowledge ID: VAN-AUC-001
Content type: Project calculation concept

AUC represents integrated drug
concentration over time.

AUC24 represents exposure across
a defined 24-hour period.

Unit:

mg*h/L

Distinguish:

- AUC over a dosing interval.
- AUC over 24 hours.
- Observed exposure.
- Model-estimated exposure.
- Predicted future exposure.
- Steady-state exposure.

These quantities are not automatically
interchangeable.

Do not infer AUC24 from a single
concentration without a suitable model.

---

## 11. MIC Definition

Knowledge ID: VAN-MIC-001
Content type: Project interpretation rule

MIC means minimum inhibitory concentration.

Typical reporting unit:

mg/L

Identify:

- Organism.
- Antimicrobial agent.
- MIC result.
- Measurement method.
- Susceptibility interpretation.
- Result availability time.

Do not invent an MIC value.

A guideline reference assumption must
not be recorded as a measured patient MIC.

Distinguish measured MIC from an
explicit empirical MIC assumption.

---

## 12. AUC/MIC Reference Target

Knowledge ID: VAN-AUC-TARGET-001
Content type: Clinical factual notes

Reference population:
Serious suspected or confirmed MRSA infection.

Reference MIC:
1 mg/L by broth microdilution.

Reference AUC24:
400-600 mg*h/L.

Preferred initial target assessment:
Within the first 24-48 hours of treatment.

Source anchor:

- 2020 joint vancomycin consensus guideline
- Primary recommendations 1-3

Project implementation rules:

Confirm whether the infection context
matches the reference population.

Do not automatically apply this range
to every vancomycin indication.

Do not describe an assumed MIC as
a confirmed microbiology result.

If the clinical indication is missing,
report target applicability as uncertain.
### MIC-dependent interpretation safeguards

Source ID: VANCOMYCIN-TDM-2020

The reference AUC range assumes a
broth microdilution MIC of 1 mg/L
in serious MRSA infections.

When MIC exceeds this assumption,
do not automatically escalate exposure
to achieve a numerical ratio.

A lower reported MIC does not independently
justify reducing the AUC target.

Project implementation rules:

- Record whether MIC is measured or assumed.
- Record the MIC measurement method.
- Evaluate AUC exposure separately from
  the calculated AUC/MIC ratio.
- Do not infer treatment success from
  target attainment alone.
- Do not diagnose nephrotoxicity solely
  from an elevated AUC.
- Request professional review when efficacy
  and safety objectives appear incompatible.
---

## 13. Exposure Interpretation

Knowledge ID: VAN-AUC-INTERPRET-001
Content type: Project interpretation rule

When a valid AUC24 estimate is available
and the reference target is applicable:

AUC24 below 400 mg*h/L:

Flag possible inadequate exposure.

AUC24 from 400 to 600 mg*h/L:

Flag exposure within the reference range.

AUC24 above 600 mg*h/L:

Flag excessive exposure concern.

These classifications do not independently
establish treatment failure, treatment
success or confirmed drug toxicity.

Evaluate clinical response, renal function,
measurement quality and estimation method.

Do not classify an invalid or unsupported
AUC estimate as a reliable result.

---

## 14. AUC/MIC Calculation

Knowledge ID: VAN-AUC-MIC-CALC-001
Content type: Project calculation rule

When valid AUC24 and MIC are available:

auc_mic_ratio = auc24 / mic

Required inputs:

- AUC24 in mg*h/L.
- MIC in mg/L.
- MIC measurement method.
- Applicable organism.
- Valid assessment time.

Validation requirements:

- AUC24 must be nonnegative.
- MIC must be greater than zero.
- Units must be compatible.
- AUC estimation method must be documented.

The resulting dimensional unit is hours.

When MIC is 1 mg/L, the numerical
AUC24 and AUC/MIC values are equal.

Do not calculate the ratio when
required inputs are missing.

Do not increase exposure automatically
to overcome an elevated MIC.

Request specialist review when efficacy
targets may conflict with renal safety.

---

## 15. TDM Data Requirements

Knowledge ID: VAN-TDM-INPUT-001
Content type: Project validation rule

Required information may include:

- Measured drug concentration.
- Concentration unit.
- Sample collection time.
- Laboratory result availability time.
- Actual dose administration time.
- Infusion start time.
- Infusion end time.
- Next scheduled dose time.
- Next actual dose time, if already known.
- Recent dose changes.
- Previous administered doses.
- Current renal function trajectory.
- Body weight.
- Treatment indication.
- Monitoring method.

Distinguish prescription records from
confirmed medication administration.

Do not assume scheduled administration
occurred exactly as prescribed.

---

## 16. Concentration Unit Validation

Knowledge ID: VAN-TDM-UNIT-001
Content type: Project calculation rule

Common concentration units:

- mg/L
- mcg/mL

Numerical equivalence:

1 mg/L = 1 mcg/mL

Do not confuse:

- mg/L with mg/dL.
- Drug concentration with administered dose.
- Drug concentration with AUC.
- AUC24 with AUC/MIC.

Validate units before comparing
concentrations or exposure estimates.

Do not silently correct an ambiguous unit.

Report unresolved unit inconsistencies.

---

## 17. Trough Sample Assessment

Knowledge ID: VAN-TDM-TROUGH-001
Content type: Project sampling rule

A trough sample is associated with
the end of a dosing interval.

Evaluate:

- Previous actual administration.
- Previous infusion end time.
- Sample collection time.
- Timing relative to the next dose.
- Recent dose interruptions.
- Recent regimen changes.

Do not classify a sample as a trough
solely because it is labeled as one.

Do not classify a sample as a trough
solely because its concentration is low.

If timing cannot be verified,
report an unverified trough designation.
### Temporal sampling validation

Project implementation rules:

Distinguish:

- Scheduled administration time.
- Actual administration time.
- Actual infusion completion time.
- Specimen collection time.
- Laboratory result availability time.

Validate trough classification using
the relevant actual dosing history.

If the next dose has not yet occurred,
distinguish the intended sampling time
from a retrospectively confirmed trough.

Do not access administration events
occurring after the assessment cutoff.

Do not use a laboratory result that
was unavailable at the assessment cutoff.

An incorrectly timed concentration
must not be interpreted as a valid trough.

However, retain the observed concentration
and assess its potential safety relevance.

Do not automatically classify an incorrectly
timed sample as analytically invalid.
---

## 18. Post-Distribution Sample Assessment

Knowledge ID: VAN-TDM-PEAK-001
Content type: Clinical factual notes

For the referenced intermittent-infusion
two-sample monitoring approach, the
post-distribution sample is obtained
1-2 hours after infusion completion.

Source anchor:

- 2020 joint consensus guideline
- Adult recommendation 8

Project implementation rules:

Calculate elapsed time using the
actual infusion end time.

Do not calculate this interval from
infusion start time.

Do not treat an immediate post-infusion
concentration as an equivalent sample.

Evaluate possible distribution-phase
sampling and sample contamination.

---

## 19. Sampling Time Calculation

Knowledge ID: VAN-TDM-TIME-CALC-001
Content type: Project calculation rule

post_infusion_hours =
    sample_hour - infusion_end_hour

hours_before_next_dose =
    next_dose_hour - sample_hour

Validate the chronological order.

Do not use a future actual administration
record when evaluating an earlier time.

A known future prescription schedule
may be used only as a planned schedule.

Distinguish planned timing from
observed administration timing.

Report negative or inconsistent intervals
for data quality review.

---

## 20. First-Order Pharmacokinetic Method

Knowledge ID: VAN-PK-FIRSTORDER-001
Content type: Clinical factual notes

The consensus describes a two-sample
first-order PK approach using concentrations
obtained near steady state.

Source anchor:

- 2020 joint consensus guideline
- Adult recommendation 8

Project implementation rules:

Before using this approach, assess:

- Sample timing validity.
- Distribution-phase limitations.
- Regimen stability.
- Renal function stability.
- Intervening medication administrations.
- Applicability of the pharmacokinetic model.

Do not assume steady state from a
fixed number of doses alone.

Do not use a stationary clearance
assumption without evaluating its validity.

The current prototype does not implement
a validated first-order AUC estimator.

---

## 21. Bayesian AUC Estimation

Knowledge ID: VAN-PK-BAYESIAN-001
Content type: Clinical factual notes

The consensus favors Bayesian AUC
estimation when suitable software
and population models are available.

Two samples are preferred, although
some validated models may use one.

Bayesian estimation may support
assessment before steady state.

Source anchor:

- 2020 joint consensus guideline
- Adult recommendation 8

Project implementation rules:

A Bayesian estimate requires:

- A suitable population PK model.
- Patient covariates.
- Medication administration history.
- Valid concentration observations.
- An implemented estimation algorithm.

A language model alone is not a
validated Bayesian PK estimator.

Do not describe an LLM-generated
numerical guess as Bayesian AUC.

Unstable renal function requires
additional model suitability assessment.
### Model validity and uncertainty

Source ID: VANCOMYCIN-TDM-2020

Project implementation rules:

Bayesian estimation before steady state
does not guarantee accuracy during
rapidly changing renal function.

Verify the suitability of the population
model, sampling history and patient context.

Do not assume that a single concentration
is sufficient for every clinical population.

Distinguish externally calculated AUC
from an estimate generated by the LLM.

This project does not implement a
validated Bayesian pharmacokinetic engine.

If no suitable external estimate exists,
report AUC as unavailable rather than
fabricating a numerical result.

Reassess previously estimated exposure
when renal function or dosing changes.
---

## 22. Trough-Only Monitoring Limitations

Knowledge ID: VAN-TDM-TROUGH-LIMIT-001
Content type: Clinical factual notes

For serious MRSA infection, the
2020 consensus moved away from using
15-20 mg/L trough-only targeting.

Source anchor:

- 2020 joint consensus guideline
- Primary recommendation 3

Project implementation rules:

Do not classify a trough value within
15-20 mg/L as proof of adequate AUC.

Do not classify a trough value below
15 mg/L as automatic treatment failure.

Do not classify a trough value above
20 mg/L as confirmed nephrotoxicity.

A high or increasing concentration
may still justify prompt safety review.

---

## 23. Random Concentration Assessment

Knowledge ID: VAN-TDM-RANDOM-001
Content type: Project interpretation rule

A concentration obtained outside a
verified peak or trough sampling window
may be classified as a timed or
random concentration.

Evaluate:

- Time since last actual dose.
- Time since infusion completion.
- Recent dosing changes.
- Renal function trajectory.
- Clinical monitoring purpose.

A random concentration may be useful
when interpreted with a suitable model
and reliable administration history.

Do not automatically discard it.

Do not compare it directly with a
trough target without justification.

---

## 24. TDM Data Quality Assessment

Knowledge ID: VAN-TDM-QUALITY-001
Content type: Project validation rule

Identify:

- Missing sample collection time.
- Missing administration time.
- Missing infusion end time.
- Unverified sample designation.
- Inconsistent concentration units.
- Possible sampling-line contamination.
- Unexpected concentration changes.
- Unrecorded regimen changes.
- Missing renal function measurements.

Distinguish:

- Valid and interpretable measurement.
- Partially interpretable measurement.
- Unverified measurement.
- Insufficient information.

Map these descriptions to the active
system prompt when applicable.

Do not invent a missing measurement.

---

## 25. External AUC Result Validation

Knowledge ID: VAN-AUC-VALIDATE-001
Content type: Project implementation rule

When an external AUC estimate is provided,
identify:

- AUC value.
- AUC unit.
- Exposure interval.
- Estimation method.
- Model name and version, if available.
- Input concentrations.
- Administration history.
- Estimation time.
- Applicable renal function state.
- Reported uncertainty.

Distinguish supplied estimates from
estimates independently calculated
by the prototype.

Do not treat an unsupported AUC value
as independently validated.

If no valid AUC estimate is available,
report AUC as unavailable.

---

## 26. Loading Dose Assessment

Knowledge ID: VAN-LOADING-001
Content type: Project pharmacokinetic rule

Loading dose assessment addresses
initial drug exposure.

Evaluate:

- Infection severity.
- Actual body weight.
- Relevant distribution changes.
- Previous vancomycin exposure.
- Existing serum concentrations.
- Treatment urgency.
- Fluid status.
- Renal replacement therapy.

Do not automatically reduce a loading
dose in proportion to AKI stage.

Do not automatically repeat a loading
dose when prior exposure is uncertain.

Retrieve applicable reference dosing
information when eligible.

The prototype does not generate an
individualized loading dose.

---

## 27. Maintenance Dose Assessment

Knowledge ID: VAN-MAINTENANCE-001
Content type: Project pharmacokinetic rule

Maintenance regimen assessment addresses
ongoing drug exposure.

Evaluate:

- Current prescribed dose.
- Actual administered dose.
- Administration interval.
- Renal function trajectory.
- Valid TDM measurements.
- Valid AUC estimates.
- Treatment indication.
- Clinical response.
- Previous dose changes.

Reduced clearance may require review
of dose, interval or subsequent dosing.

Do not apply a universal percentage
dose reduction.

Do not infer a definitive regimen
from a single serum creatinine value.

Do not generate an individualized
maintenance dose without a validated
calculation and professional review.

---

## 28. Prescribed Daily Dose Calculation

Knowledge ID: VAN-DOSE-CALC-001
Content type: Project calculation rule

For a fixed scheduled regimen:

scheduled_doses_per_day =
    24 / dosing_interval_hours

prescribed_daily_dose_mg =
    dose_mg * scheduled_doses_per_day

Validate:

- Dose is nonnegative.
- Dosing interval is greater than zero.
- Dose units are compatible.
- The regimen is fixed and scheduled.

Do not apply this calculation to
irregular level-guided dosing without
appropriate modification.

Prescribed daily dose does not establish
actual daily exposure or AUC24.

---

## 29. AKI Medication Review

Knowledge ID: VAN-AKI-ACTION-001
Content type: Project implementation rule

When AKI develops during treatment,
request review of continued exposure.

Potential review intents:

- Review maintenance dose.
- Review dosing interval.
- Consider delaying a subsequent dose.
- Consider temporary interruption.
- Consider an appropriate alternative.
- Obtain additional TDM information.
- Increase renal monitoring.
- Request urgent professional assessment.

Clinical basis:

- FDA and DailyMed nephrotoxicity warnings.

Select the review intent using available
renal, exposure and infection information.

Do not issue autonomous medication orders.

Map the selected intent to the action_type
enumeration in the active system prompt.

---

## 30. Antimicrobial Treatment Necessity

Knowledge ID: VAN-NECESSITY-001
Content type: Project implementation rule

Before proposing a medication change,
evaluate the consequences of:

- Continuing the current regimen.
- Reducing drug exposure.
- Interrupting treatment.
- Replacing the antimicrobial agent.

Consider:

- Infection severity.
- Clinical stability.
- Microbiology results.
- Infection site.
- Source control.
- Available effective alternatives.
- Existing antimicrobial coverage.

Do not recommend interruption without
considering the need for continued
effective infection treatment.

Do not assume that renal safety always
takes precedence over infection control.

Request multidisciplinary assessment
when treatment efficacy and safety conflict.

---

## 31. Piperacillin-Tazobactam Exposure

Knowledge ID: VAN-PTZ-001
Content type: Clinical factual notes

The referenced US prescribing information
identifies increased AKI risk with
concurrent piperacillin-tazobactam exposure.

Source anchor:

- FDA Vancomycin Injection label
- DailyMed Section 7.2

Project implementation rules:

Confirm overlapping treatment periods.

Evaluate other renal risk factors.

Distinguish a documented association
from confirmed structural kidney injury.

Do not automatically classify the
combination as contraindicated.

Do not assume that either medication
is the sole cause of AKI.
### Interaction mechanism clarification

Source ID: DRUG-VANCOMYCIN-001
Source section: 7.2

The prescribing information reports
a higher observed AKI incidence with
concomitant piperacillin-tazobactam.

The label does not identify an established
pharmacokinetic interaction between
these two antibiotics.

Project implementation rules:

Classify this combination as a potential
combined renal safety concern.

Do not automatically infer reduced
vancomycin clearance caused by
piperacillin-tazobactam.

Do not classify the combination as an
absolute contraindication.

Do not infer that every creatinine increase
represents confirmed structural kidney injury.

Assess antimicrobial necessity,
renal trends and monitoring requirements.
---

## 32. Other Concurrent Renal Risks

Knowledge ID: VAN-COMBINED-RISK-001
Content type: Project implementation rule

Review concurrent exposure to:

- Aminoglycosides.
- NSAIDs.
- Other potentially nephrotoxic drugs.
- Relevant contrast media.
- Medications affecting renal perfusion.
- Medications contributing to volume loss.

Identify the relevant mechanism for
each medication or exposure.

Do not classify all renal elimination
as direct nephrotoxicity.

Do not classify all combined renal risks
as established drug-drug interactions.

Confirm temporal overlap before assigning
combined exposure concerns.

---

## 33. Alternative Antimicrobial Assessment

Knowledge ID: VAN-ALTERNATIVE-001
Content type: Project implementation rule

Potential alternative agents must be
evaluated against:

- Organism.
- Susceptibility results.
- Infection site.
- Infection severity.
- Tissue penetration.
- Patient-specific contraindications.
- Renal elimination.
- Other toxicity concerns.

Do not assume all anti-MRSA agents
are interchangeable.

Do not select an alternative solely
because it has lower renal risk.

For example, an agent suitable for
bloodstream infection may not be
suitable for pulmonary infection.

Retrieve drug-specific evidence before
recommending a named alternative.

Do not generate an unsupported
replacement antibiotic regimen.

---

## 34. Renal Monitoring

Knowledge ID: VAN-MONITOR-RENAL-001
Content type: Project monitoring rule

Potential monitoring parameters:

- Serum creatinine.
- Urine output.
- Blood urea nitrogen.
- Electrolytes.
- Blood pressure.
- Fluid balance.
- Clinical perfusion.
- Renal replacement therapy status.

Monitoring intensity should reflect:

- Renal function trajectory.
- Clinical instability.
- Drug exposure.
- Concurrent nephrotoxic medications.
- Severity of potential harm.

The referenced prescribing information
supports closer monitoring when renal
function is changing.

Do not assign a universal monitoring
schedule to every patient.

---

## 35. Therapeutic Drug Monitoring Plan

Knowledge ID: VAN-MONITOR-TDM-001
Content type: Project monitoring rule

Consider repeat TDM when:

- Renal function changes.
- Dose or interval changes.
- A concentration is unexpectedly high.
- Exposure estimation is unreliable.
- Clinical instability develops.
- Renal replacement therapy changes.
- Additional nephrotoxic exposure occurs.

For each proposed measurement, explain:

- Monitoring purpose.
- Intended sampling time.
- Required administration records.
- Applicable interpretation method.
- Relevant reassessment conditions.

Do not delay necessary review solely
because steady state has not been reached.

Do not invent a future concentration.
### Risk-based monitoring safeguards

Reference source:
VANCOMYCIN-TDM-2020

Project implementation rules:

Prioritize monitoring review when:

- Renal function is deteriorating.
- Renal function is recovering rapidly.
- Hemodynamic instability is present.
- Other nephrotoxic drugs are administered.
- Drug exposure may be excessive.
- Treatment is prolonged.
- The dose or dosing interval has changed.
- Previous sampling was incorrectly timed.

Monitoring frequency must reflect
clinical stability and treatment context.

Do not impose a fixed monitoring interval
on every patient.

Do not delay clinically necessary monitoring
solely to wait for steady state.

Request professional reassessment of
the next sampling plan.
---

## 36. Infection Response Monitoring

Knowledge ID: VAN-MONITOR-INFECTION-001
Content type: Project monitoring rule

Evaluate available information about:

- Body temperature.
- Clinical symptoms.
- Hemodynamic stability.
- White blood cell count.
- Relevant inflammatory markers.
- Culture results.
- Infection source control.
- Organ function.
- Clinical response over time.

Do not infer microbiological clearance
from a single inflammatory marker.

Do not infer adequate infection treatment
solely from an AUC within target.

Medication safety assessment must include
the consequences of inadequate therapy.

---

## 37. Infusion Safety

Knowledge ID: VAN-INFUSION-001
Content type: Clinical factual notes

The selected injection label specifies
an infusion duration of at least 60 minutes.

Source anchor:

- DailyMed infusion-related warnings

Project implementation rules:

Review:

- Formulation.
- Administered dose.
- Infusion duration.
- Infusion rate.
- Infusion concentration.
- Documented infusion reactions.

Retrieve formulation-specific instructions
before evaluating an exact infusion rate.

Do not confuse infusion reactions
with nephrotoxicity.

Do not infer infusion duration from
the dosing interval.
### Formulation-specific administration

Reference:
Glenmark prescribing information,
sections 2.1, 2.5 and 5.1.

The lyophilized product requires
reconstitution and subsequent dilution.

Project implementation rules:

Verify the specific product before
evaluating preparation requirements.

Assess infusion duration and concentration
using the applicable formulation label.

Do not assume that meeting the minimum
infusion duration eliminates reaction risk.

Distinguish infusion-related hypotension
from other causes of hemodynamic instability.

Do not infer infusion-related toxicity
without supporting administration data.

Do not generate preparation instructions
when the formulation is unknown.
---

## 38. Renal Replacement Therapy

Knowledge ID: VAN-RRT-001
Content type: Project scope rule

If renal replacement therapy is present,
identify:

- Treatment modality.
- Intermittent or continuous therapy.
- Treatment start and stop times.
- Relevant dialysis characteristics.
- Residual renal function.
- Dose timing relative to treatment.
- TDM timing relative to treatment.

Distinguish:

- Intermittent hemodialysis.
- Continuous renal replacement therapy.
- Other extracorporeal therapies.

Do not apply non-dialysis dosing rules
automatically to these patients.

Detailed RRT dosing and clearance
calculations are outside the scope
of the current prototype.

---

## 39. Renal Recovery Assessment

Knowledge ID: VAN-RECOVERY-001
Content type: Project implementation rule

Evaluate whether renal function is:

- Deteriorating.
- Relatively stable.
- Improving.
- Insufficiently characterized.

Improving renal function may increase
drug clearance relative to an earlier
period of kidney dysfunction.

A previously modified maintenance
regimen may require reassessment.

Do not assume that a falling creatinine
establishes complete renal recovery.

Do not automatically restore the
original regimen without review.

---

## 40. Temporal Causality Assessment

Knowledge ID: VAN-CAUSALITY-001
Content type: Project reasoning rule

Construct a timeline containing:

- Infection onset.
- Hemodynamic changes.
- Medication initiation.
- Actual drug administration.
- Creatinine changes.
- Urine output changes.
- TDM sample collection.
- TDM result availability.
- Regimen modifications.
- Subsequent clinical observations.

Evaluate whether increased drug exposure
preceded or followed renal deterioration.

Consider competing explanations:

- Sepsis.
- Shock.
- Possible volume depletion.
- Other medication exposures.
- Underlying kidney disease.
- Urinary obstruction.

Temporal association does not establish
confirmed medication-induced AKI.

---

## 41. Graph Relationship Representation

Knowledge ID: VAN-GRAPH-001
Content type: Project graph schema rule

Potential node types:

- Medication
- Medication administration
- Laboratory observation
- Drug concentration
- Exposure estimate
- Physiological state
- Clinical condition
- Microbiology result
- Medication safety action

Candidate knowledge relationships:

Vancomycin exposure
    may_contribute_to
Renal injury

Acute kidney injury
    may_reduce_clearance_of
Vancomycin

Reduced vancomycin clearance
    may_increase
Drug exposure

Drug exposure
    may_increase
Nephrotoxicity risk

Valid concentration measurement
    supports_assessment_of
Drug exposure

Renal function deterioration
    triggers
Medication safety review

Confirmed susceptible pathogen
    supports_assessment_of
Antimicrobial treatment necessity

These relationships are candidate
knowledge representations.

They do not establish patient-specific
causal relationships.

Use the relationship_status values
defined by the active system prompt.

This module does not implement a
trained graph neural network.

---

## 42. Risk Priority Assessment

Knowledge ID: VAN-PRIORITY-001
Content type: Project implementation rule

Evaluate review priority using:

- AKI severity.
- Rate of renal deterioration.
- Current medication exposure.
- Valid TDM findings.
- Valid AUC estimates.
- Concurrent renal risks.
- Infection severity.
- Hemodynamic stability.
- Availability of alternatives.
- Completeness of information.

Distinguish:

- AKI stage.
- Experimental overall risk level.
- Medication-specific review priority.

Missing AUC information does not
automatically establish low risk.

A valid AUC within the reference range
does not exclude medication safety concerns.

Experimental risk categories have not
been clinically validated.

---

## 43. Structured Output Compatibility

Knowledge ID: VAN-OUTPUT-001
Content type: Project output rule

Use the active MedSafe JSON schema.

Relevant existing fields include:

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

Record TDM findings using the existing
schema rather than introducing
unsupported top-level fields.

Use null or empty arrays when appropriate.

Do not invent numerical AUC estimates
to complete the output.

Use only registered finding codes
and permitted enumeration values.

---

## 44. Evidence Attribution

Knowledge ID: VAN-EVIDENCE-001
Content type: Project governance rule

For evidence-supported findings, identify:

- Registered source ID.
- Document title.
- Source version.
- Relevant section.
- Official URL.
- Applicable population.
- Applicable formulation.
- Retrieval status.

Distinguish:

- Prescribing information.
- Professional consensus guidance.
- General pharmacokinetic knowledge.
- Project implementation rules.
- Patient-specific inference.

Do not classify a project rule as
an official guideline recommendation.

Do not claim that retrieval occurred
unless it actually occurred.

Do not fabricate evidence references.

---

## 45. Plain-Language Explanation

Knowledge ID: VAN-EXPLANATION-001
Content type: Project communication rule

Explain:

1. How kidney function changed.
2. Why vancomycin requires review.
3. Whether accumulation is possible.
4. Whether the TDM sample is interpretable.
5. Whether a valid AUC estimate exists.
6. Why infection treatment remains important.
7. Which monitoring information is needed.
8. What remains uncertain.

Distinguish measured concentrations
from estimated exposure.

Do not imply that a high concentration
proves vancomycin-induced kidney injury.

Preserve the required structured JSON.

Generate a human-readable explanation
in a separate presentation layer.

---

## 46. Data Leakage Prevention

Knowledge ID: VAN-LEAKAGE-001
Content type: Research governance rule

Do not include:

- Benchmark patient identifiers.
- Benchmark clinical records.
- Ground truth annotations.
- Expected benchmark answers.
- Previous agent test results.
- Patient-specific evaluation labels.

Keep clinical knowledge independent
of benchmark evaluation files.

Do not ingest ground_truth.json into
the clinical retrieval corpus.

Record the corpus version and model
version for every experimental run.

---

## 47. Rights and Retrieval Eligibility

Knowledge ID: VAN-RIGHTS-001
Content type: Research governance rule

This module contains original research
rules, concise factual notes and
bibliographic references.

It does not reproduce complete
prescribing information, guideline
chapters, figures or tables.

Public access does not automatically
authorize redistribution or AI ingestion.

The consensus publication and its
publisher terms require rights review.

Manufacturer-submitted drug labeling
requires source-specific rights assessment.

Do not ingest third-party full text
without appropriate authorization.

Do not activate this module until
source mapping, factual accuracy and
reuse eligibility have been reviewed.
### Source review and retrieval governance

Official source URL verification: COMPLETED
Label identity verification: COMPLETED
Full knowledge-unit review: PENDING
Full guideline recommendation review: PENDING
Public repository permission review: PENDING
AI retrieval permission review: PENDING
Retrieval eligible: false

Proposed source IDs must be reconciled
with references.json before indexing.

Separate clinical evidence from:

- Project implementation rules.
- Mathematical calculations.
- Pharmacokinetic model assumptions.
- Output schemas.
- Graph relationship definitions.
- Benchmark governance.

Shared calculation and reasoning rules
must remain consistent across all
experimental groups.

Only approved evidence units may enter
the research retrieval corpus.
---

## 48. Scope and Disclaimer

This module is intended for experimental
research using synthetic patient data.

It has not been independently validated
for clinical decision-making.

The current prototype does not implement:

- Validated Bayesian PK estimation.
- Validated first-order AUC estimation.
- Individualized vancomycin dose optimization.
- Renal replacement therapy dose calculation.
- Autonomous medication prescribing.
- A trained graph neural network.

All medication recommendations require
qualified healthcare professional review.
