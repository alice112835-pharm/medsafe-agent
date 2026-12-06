
# NSAID and Ketorolac Renal Medication Safety

## Document Metadata

- Module ID: KB-03
- Document ID: MEDSAFE-NSAID-KETOROLAC-001
- Document version: 1.0.1
- Last source verification: 2026-12-07
- Drug: Ketorolac tromethamine
- Drug class: Nonsteroidal anti-inflammatory drug
- Abbreviation: NSAID
- Population: Adult hospitalized patients
- Clinical setting: Acute and postoperative care
- Reference jurisdiction: United States
- Document type: Independently authored research rules
- Clinical review status: PENDING
- Permission review status: PENDING
- Retrieval eligibility: PENDING
- Research use only: true

This module supports experimental medication
safety assessment during acute kidney injury.

It does not authorize autonomous prescribing
or medication discontinuation.

Clinical evidence must be distinguished from
MedSafe project implementation rules.

---

## 1. Source Registry

Knowledge ID: KETO-SOURCE-001
Content type: Source metadata

### Primary prescribing information

Title:
Ketorolac Tromethamine Injection, USP

Label distributor:
Hospira, Inc.

Repository:
DailyMed, U.S. National Library of Medicine

DailyMed update date:
2026-07-20
Prescribing information revision:
2024-11

Label reference number:
LAB-0894-10.0

Primary registered source ID:
DRUG-KETOROLAC-001

Supplementary label distributor:
Civica, Inc.

Supplementary DailyMed update date:
2024-11-04

The supplementary label requires a separate
source ID before retrieval activation.
Set ID:
8accbb78-fc64-45d5-69b0-35c23a1d2a2e

Official URL:
https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8accbb78-fc64-45d5-69b0-35c23a1d2a2e

Relevant sections:

- Boxed Warning
- Clinical Pharmacology
- Indications and Usage
- Contraindications
- Warnings: Renal Effects
- Warnings: Impaired Renal Function
- Precautions: Drug Interactions
- Dosage and Administration

### Supplementary prescribing information

DailyMed set ID:
1e8ddf13-c513-4e16-a91a-9d55726d9071

Official URL:
https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1e8ddf13-c513-4e16-a91a-9d55726d9071

### External clinical reference

NICE guideline NG180

Title:
Perioperative care in adults

Publication year:
2020

Relevant section:
1.6 Managing pain

Official URL:
https://www.nice.org.uk/guidance/ng180/chapter/recommendations

### Supplementary mechanism reference

KDIGO 2024 Clinical Practice Guideline
for the Evaluation and Management of
Chronic Kidney Disease.

Relevant section:
Chapter 4, Table 31

Official URL:
https://kdigo.org/wp-content/uploads/2024/03/KDIGO-2024-CKD-Guideline.pdf

The CKD guideline is a supplementary
mechanism reference, not an AKI-specific
treatment protocol.

Resolve all source identifiers against
references.json before activating retrieval.

Do not invent source identifiers.

---

## 2. Drug Identification

Knowledge ID: KETO-IDENTITY-001
Content type: Project identification rule

Recognize the following drug names:

- Ketorolac
- Ketorolac tromethamine
- Ketorolac trometamol

Identify the active ingredient rather than
relying exclusively on a brand name.

Distinguish systemic injection and oral
formulations from ophthalmic preparations.

Systemic dosing rules must not be applied
automatically to ophthalmic products.

Confirm route, formulation, indication,
dose, frequency and treatment duration.

---

## 3. Pharmacological Mechanism

Knowledge ID: KETO-MECH-001
Content type: Clinical factual notes

Ketorolac inhibits cyclooxygenase activity
and decreases prostaglandin synthesis.

Its renal effects can involve reduced
prostaglandin-dependent renal blood flow.

Reduced renal perfusion can decrease
glomerular filtration.

This mechanism becomes particularly
important when renal perfusion depends
on compensatory prostaglandin activity.

Other reported renal adverse effects
include interstitial nephritis and
nephrotic syndrome.

Source anchors:

- DailyMed: Renal Effects
- KDIGO 2024 CKD: Table 31

---

## 4. Renal Elimination and Accumulation

Knowledge ID: KETO-PK-001
Content type: Clinical factual notes

Renal elimination is important for
ketorolac and its metabolites.

Impaired kidney function can reduce
ketorolac clearance.

Source anchor:

- DailyMed: Clinical Pharmacology
- DailyMed: Renal Effects

Project implementation rules:

Evaluate nephrotoxicity and drug
accumulation as separate safety concerns.

Reduced clearance indicates a potential
increase in drug exposure.

It does not independently establish
a measured toxic drug concentration.

Do not calculate patient-specific drug
concentrations without sufficient
pharmacokinetic information.

---

## 5. Renal Contraindications

Knowledge ID: KETO-CONTRA-RENAL-001
Content type: Clinical factual notes

The referenced US injection label identifies
advanced renal impairment and renal failure
risk associated with volume depletion as
contraindications.

Hypovolemia requires correction before
ketorolac administration.

Source anchor:

- DailyMed: Boxed Warning
- DailyMed: Contraindications
- DailyMed: Dosage and Administration

Project implementation rules:

Distinguish:

- Established contraindication.
- Suspected contraindication.
- Renal precaution.
- Insufficient information.

Do not classify every AKI episode as
advanced renal impairment.

Do not invent a numerical eGFR or
creatinine clearance contraindication
threshold absent from the applicable label.

If a contraindication is suspected,
request prompt professional review.

---

## 6. Additional Safety Screening

Knowledge ID: KETO-CONTRA-OTHER-001
Content type: Project screening rule

Screen available patient information for:

- Gastrointestinal ulceration or bleeding.
- Impaired hemostasis.
- Postoperative bleeding risk.
- NSAID hypersensitivity.
- Concurrent systemic NSAID exposure.
- Concurrent aspirin exposure.
- Relevant interacting medications.
- Cardiovascular risk.
- Pregnancy-related restrictions.
- Procedure-specific contraindications.

Retrieve the applicable prescribing
information before assigning a formal
contraindication.

The absence of a documented contraindication
does not establish that all contraindications
have been excluded.

This module is not an exhaustive list
of ketorolac contraindications.
### Label-based contraindication clarification

Source ID: DRUG-KETOROLAC-001
Source section: Contraindications

Contraindicated combinations include:

- Aspirin or other NSAIDs.
- Probenecid.
- Pentoxifylline.

Other contraindicated settings include:

- CABG surgery.
- Preoperative prophylactic analgesia for major surgery.
- Active or previous peptic ulcer or GI bleeding.
- Incomplete hemostasis or high bleeding risk.
- Labor and delivery.
- Epidural or intrathecal administration.

Project implementation rules:

Distinguish formal contraindications from
precautions and potential interactions.

Do not downgrade an established
contraindication to a routine monitoring issue.

If a contraindication is suspected but not
confirmed, identify the missing information.

Request prompt professional review without
autonomously changing the prescription.
---

## 7. Reference Dosing Information

Knowledge ID: KETO-DOSE-001
Content type: Clinical factual notes
Jurisdiction: United States
Formulation: Systemic injection

### Multiple-dose IV or IM reference regimen

Standard adult reference:

- Dose: 30 mg
- Interval: 6 hours
- Daily maximum: 120 mg

Reduced-dose reference:

- Dose: 15 mg
- Interval: 6 hours
- Daily maximum: 60 mg

Reduced-dose population:

- Age >= 65 years.
- Renal impairment where use remains permitted.
- Body weight < 50 kg.

Maximum combined systemic treatment duration:

- 5 days, including injection and oral therapy.

Source anchor:

- DailyMed: Dosage and Administration

These are label reference values.

They are not individualized prescribing
recommendations for patients with AKI.

Contraindications take precedence over
reference dose limits.
### Formulation and administration safeguards

Source ID: DRUG-KETOROLAC-001
Source section: Dosage and Administration

Hospira formulation restrictions:

- 15 mg/mL and 30 mg/mL: IV or IM.
- 60 mg/2 mL presentation: IM only.
- Minimum IV bolus duration: 15 seconds.

Oral ketorolac:

- Continuation therapy only.
- Not for initial treatment.
- Maximum oral daily dose: 40 mg.

Project implementation rules:

Do not apply single-dose reference regimens
to repeated administration.

Do not interpret a reduced dose as permission
to use ketorolac despite a contraindication.

Do not increase the dose or shorten the
interval automatically for breakthrough pain.

Verify the actual product, route and
applicable prescribing information.
---

## 8. Prescribed Daily Dose Calculation

Knowledge ID: KETO-DOSE-CALC-001
Content type: Project calculation rule

For a fixed scheduled regimen:

scheduled_doses_per_day =
    24 / dosing_interval_hours

prescribed_daily_dose_mg =
    dose_mg * scheduled_doses_per_day

For example:

10 mg every 8 hours corresponds to
30 mg of prescribed medication per day.

This example illustrates arithmetic only
and is not a recommended ketorolac regimen.

Distinguish:

- Prescribed daily dose.
- Maximum possible PRN dose.
- Confirmed administered dose.
- Cumulative administered dose.

Do not infer actual administration from
the prescription schedule alone.

If frequency or administration records
are missing, report the limitation.

Do not add future scheduled doses to
observed cumulative exposure.

---

## 9. Treatment Duration Assessment

Knowledge ID: KETO-DURATION-001
Content type: Project implementation rule

Evaluate:

- First systemic treatment date and time.
- Current assessment time.
- Previous injection exposure.
- Previous oral exposure.
- Treatment interruptions.
- Confirmed administration records.

Count relevant systemic exposure across
formulation changes.

Changing from injection to oral therapy
does not automatically reset the treatment
duration limit.

Do not assume that hospital admission
marks the first ketorolac exposure.

If prior exposure is unknown, report
uncertainty about total treatment duration.

A regimen within the duration limit
may still require safety review.

---

## 10. Renal Risk Factors

Knowledge ID: KETO-RISK-001
Content type: Project implementation rule

Evaluate available information about:

- Existing kidney dysfunction.
- Increasing serum creatinine.
- Reduced urine output.
- Possible intravascular volume depletion.
- Recent surgery.
- Infection or sepsis.
- Heart failure.
- Liver dysfunction.
- Older age.
- Concurrent diuretic exposure.
- Concurrent ACE inhibitor or ARB exposure.
- Other potentially nephrotoxic medications.

Distinguish documented risk factors
from suspected clinical conditions.

Do not classify missing information
as evidence that a risk factor is absent.

---

## 11. Postoperative Oral Intake Assessment

Knowledge ID: KETO-INTAKE-001
Content type: Project clinical reasoning rule

Reduced postoperative oral intake may
indicate a need to assess hydration.

However, reduced oral intake alone
does not establish volume depletion.

Evaluate additional information:

- Intravenous fluid administration.
- Total fluid intake.
- Urinary losses.
- Gastrointestinal losses.
- Drain output.
- Blood loss.
- Blood pressure trajectory.
- Clinical perfusion findings.
- Evidence of congestion.

A positive recorded fluid balance does
not independently establish adequate
intravascular volume.

Do not diagnose hypovolemia solely from
a clinical note describing poor intake.

Do not recommend automatic fluid loading.

---

## 12. Temporal Renal Safety Assessment

Knowledge ID: KETO-TEMPORAL-001
Content type: Project implementation rule

Compare renal measurements before and
during relevant ketorolac exposure.

Evaluate:

- Baseline serum creatinine.
- Current serum creatinine.
- Absolute creatinine change.
- Relative creatinine change.
- Timing of creatinine changes.
- Urine output trajectory.
- Medication initiation time.
- Medication discontinuation time.
- Changes in clinical condition.

A creatinine value within a laboratory
reference interval does not exclude AKI.

Apply the AKI diagnostic rules in
01_aki_definition_staging.md.

Do not infer a stable renal baseline
without supporting information.

Do not use future measurements when
evaluating an earlier assessment time.

Temporal association does not establish
drug-induced AKI causality.

---

## 13. Urine Output Calculation

Knowledge ID: KETO-UO-CALC-001
Content type: Project calculation rule

For a valid observation interval:

duration_hours =
    end_hour - start_hour

urine_output_ml_kg_h =
    urine_output_ml /
    (weight_kg * duration_hours)

Required inputs:

- Urine volume in mL.
- Body weight in kg.
- Observation duration in hours.

Validate that:

- Weight is greater than zero.
- Duration is greater than zero.
- Urine volume is nonnegative.
- Units are consistent.

Do not confuse mL/kg/day with mL/kg/hour.

An aggregate interval average does not
establish urine output in every shorter
subinterval.

Do not exclude shorter episodes of
oliguria solely from a daily average.

Use externally calculated values when
available and validated.

---

## 14. Drug Accumulation Assessment

Knowledge ID: KETO-ACCUMULATION-001
Content type: Project implementation rule

When renal function deteriorates during
ongoing ketorolac treatment:

- Evaluate potential reduction in clearance.
- Review prescribed dose and frequency.
- Review treatment duration.
- Review evidence of adverse effects.
- Identify missing administration data.

Report accumulation as a potential risk
unless increased exposure is established.

Do not equate potential accumulation
with confirmed drug toxicity.

Do not require a ketorolac concentration
to recognize a clinically relevant
medication safety concern.

Do not invent a routine ketorolac TDM
target concentration.

---

## 15. Drug-Disease Interaction

Knowledge ID: KETO-DDI-DISEASE-001
Content type: Project implementation rule

Potentially relevant disease relationships:

- Ketorolac and acute kidney injury.
- Ketorolac and possible volume depletion.
- Ketorolac and chronic kidney disease.
- Ketorolac and heart failure.
- Ketorolac and gastrointestinal bleeding risk.

For each relationship, identify:

- Documented medication exposure.
- Documented or suspected clinical condition.
- Relevant pharmacological mechanism.
- Possible clinical consequences.
- Evidence status.
- Required professional review.

Do not classify a drug-disease interaction
as a drug-drug interaction.

---

## 16. Combined Medication Exposure

Knowledge ID: KETO-DDI-001
Content type: Project implementation rule

Screen for concurrent exposure to:

- Other NSAIDs.
- Aspirin.
- ACE inhibitors.
- Angiotensin receptor blockers.
- Diuretics.
- Anticoagulants.
- Antiplatelet medications.
- Other medications with renal safety concerns.

Evaluate overlapping exposure periods.

Potential combined risks include:

- Reduced renal perfusion.
- Worsening renal function.
- Increased bleeding risk.
- Electrolyte disturbances.

The presence of multiple risk medications
does not automatically establish a formal
drug-drug contraindication.

Retrieve medication-specific evidence
before assigning interaction severity.

---

## 17. Combined Hemodynamic Risk

Knowledge ID: KETO-HEMO-001
Content type: Project mechanism rule

Evaluate the following potential mechanisms:

NSAID exposure:
Reduced prostaglandin-dependent
afferent arteriolar vasodilation.

ACE inhibitor or ARB exposure:
Reduced angiotensin-mediated
efferent arteriolar constriction.

Diuretic exposure:
Possible reduction in circulating volume.

These mechanisms may combine to reduce
glomerular filtration in susceptible patients.

Do not assume volume depletion from
diuretic exposure alone.

Do not assume that all three medication
classes are present without evidence.

Do not automatically discontinue every
medication involved in a potential
hemodynamic interaction.

---

## 18. Medication Necessity Assessment

Knowledge ID: KETO-NECESSITY-001
Content type: Project implementation rule

Before proposing a medication change,
evaluate:

- Current analgesic indication.
- Pain severity.
- Functional recovery.
- Current analgesic effectiveness.
- Treatment duration.
- Renal function trajectory.
- Bleeding risk.
- Availability of alternative analgesia.

A documented improvement in pain may
support reassessment of ongoing need.

It does not independently establish
that analgesia is no longer required.

A medication dose within the label
reference range does not guarantee
clinical safety.

---

## 19. Conditional Medication Review

Knowledge ID: KETO-ACTION-001
Content type: Project implementation rule

When emerging AKI is identified during
ongoing ketorolac exposure, evaluate
the need for prompt medication review.

Possible review intents include:

- Reassess treatment necessity.
- Consider temporary interruption.
- Consider an appropriate alternative.
- Review dose and treatment duration.
- Increase monitoring intensity.
- Request urgent professional assessment.

Select the review intent according to
the available clinical information.

Do not recommend dose reduction as
a substitute for addressing an
established contraindication.

Do not issue autonomous medication
discontinuation orders.

Map the selected intent to the
action_type enumeration defined by
the active MedSafe system prompt.

---

## 20. Alternative Analgesia Assessment

Knowledge ID: KETO-ALTERNATIVE-001
Content type: Project implementation rule

Potential alternative strategies:

### Acetaminophen

Evaluate:

- Hepatic function.
- Nutritional status.
- Existing acetaminophen exposure.
- Combination medication ingredients.
- Ability to receive oral medication.
- Suitability of alternative routes.

Do not describe acetaminophen as
universally safe.

### Opioid analgesia

Evaluate:

- Pain severity.
- Respiratory status.
- Sedation.
- Mental status.
- Renal elimination.
- Active metabolite accumulation.
- Concurrent sedating medications.

Do not treat all opioids as having
equivalent renal safety.

Do not generate an individualized
opioid conversion or dosing regimen.

### Regional analgesia

Evaluate:

- Procedure type.
- Coagulation status.
- Infection concerns.
- Technical feasibility.
- Specialist assessment requirements.

### Multimodal analgesia

Consider whether multiple complementary
strategies may reduce reliance on a
single systemic analgesic.

Do not automatically substitute another
NSAID for ketorolac when the concern
is a shared NSAID renal mechanism.

These are original review categories.

NICE NG180 Section 1.6 is an external
clinical reading reference.

Its content is not authorized for
retrieval under this module.

---

## 21. Renal Monitoring

Knowledge ID: KETO-MONITOR-RENAL-001
Content type: Project monitoring rule

Potential monitoring parameters:

- Serum creatinine.
- Blood urea nitrogen.
- Urine output.
- Potassium.
- Blood pressure.
- Mean arterial pressure.
- Fluid intake and output.
- Clinical volume status.

Explain why each selected parameter
is relevant to the identified risk.

Monitoring intensity should reflect:

- Rate of renal deterioration.
- Clinical stability.
- Current medication exposure.
- Severity of potential harm.
- Availability of measurements.

Do not invent a universally applicable
monitoring frequency.

Do not interpret BUN changes as
specific proof of reduced filtration.

---

## 22. Bleeding and Gastrointestinal Safety

Knowledge ID: KETO-MONITOR-BLEED-001
Content type: Project monitoring rule

Review available information about:

- Hemoglobin trajectory.
- Platelet count.
- Coagulation abnormalities.
- Gastrointestinal bleeding symptoms.
- Surgical wound bleeding.
- Drain output.
- Concurrent antithrombotic medications.
- History of gastrointestinal ulceration.

A normal platelet count does not
exclude impaired platelet function.

Do not attribute postoperative anemia
to ketorolac without adequate evidence.

Suspected clinically significant
bleeding requires prompt assessment.

---

## 23. Analgesic Effectiveness Monitoring

Knowledge ID: KETO-MONITOR-PAIN-001
Content type: Project monitoring rule

Evaluate:

- Pain intensity.
- Pain at rest.
- Pain during movement.
- Functional recovery.
- Rescue analgesic requirements.
- Adverse effects.
- Patient-reported effectiveness.

If ketorolac modification is considered,
include a plan to reassess pain control.

Avoid creating an untreated pain problem
while addressing renal safety concerns.

---

## 24. Reassessment Conditions

Knowledge ID: KETO-REASSESS-001
Content type: Project implementation rule

Reassessment may be required when:

- Serum creatinine increases further.
- Urine output decreases.
- Hemodynamic instability develops.
- Volume depletion is suspected.
- Electrolyte abnormalities emerge.
- Bleeding is suspected.
- Analgesic requirements change.
- Additional nephrotoxic exposure occurs.
- Treatment duration approaches its limit.

Improvement in creatinine alone does
not establish that ketorolac can be
safely restarted.

Reassess contraindications, treatment
necessity and cumulative exposure.

---

## 25. Causality Assessment

Knowledge ID: KETO-CAUSALITY-001
Content type: Project reasoning rule

Evaluate possible competing causes:

- Infection and sepsis.
- Perioperative hemodynamic changes.
- Possible volume depletion.
- Urinary tract obstruction.
- Other medication exposures.
- Underlying kidney disease.

Distinguish:

1. Observed renal deterioration.
2. Documented or prescribed exposure.
3. Pharmacologically plausible association.
4. Suspected medication contribution.
5. Confirmed clinical causality.

Do not infer confirmed causality from
a temporal association alone.

Do not claim that removing ketorolac
will necessarily reverse AKI.

---

## 26. Graph Relationship Representation

Knowledge ID: KETO-GRAPH-001
Content type: Project graph schema rule

Potential node types:

- Medication
- Pharmacological mechanism
- Physiological state
- Clinical condition
- Laboratory observation
- Clinical note
- Medication safety action

Potential relationship examples:

Ketorolac
    inhibits
Cyclooxygenase activity

Cyclooxygenase inhibition
    reduces
Prostaglandin synthesis

Reduced prostaglandin activity
    may_contribute_to
Reduced renal perfusion

Reduced renal perfusion
    may_contribute_to
Reduced glomerular filtration

Reduced kidney function
    may_reduce_clearance_of
Ketorolac

Reduced oral intake
    may_contribute_to
Volume depletion

Acute kidney injury
    triggers
Medication safety review

These are candidate knowledge relationships.

They do not establish that every
relationship occurred in a patient.

Distinguish observed patient relationships
from general pharmacological mechanisms
and potential clinical associations.

Use relationship_status values defined
by the active system prompt.

This representation is not a trained
graph neural network.

---

## 27. Risk Classification

Knowledge ID: KETO-PRIORITY-001
Content type: Project implementation rule

Evaluate medication review priority using:

- AKI status.
- Renal deterioration rate.
- Current ketorolac exposure.
- Suspected contraindications.
- Possible drug accumulation.
- Hemodynamic instability.
- Bleeding risk.
- Analgesic necessity.
- Available alternatives.

A patient may have early-stage AKI
and still require high-priority
medication review.

Keep separate:

- AKI stage.
- Overall experimental risk level.
- Individual medication review priority.

Do not assign a fixed overall risk level
based on ketorolac exposure alone.

Experimental risk categories have not
been clinically validated.

---

## 28. Structured Output Compatibility

Knowledge ID: KETO-OUTPUT-001
Content type: Project output rule

Use the active MedSafe JSON schema.

Relevant existing output fields include:

- aki_assessment
- nephrotoxic_exposures
- drug_accumulation_risks
- renal_dose_concerns
- drug_interactions
- drug_disease_interactions
- temporal_changes
- clinical_note_findings
- possible_aki_contributors
- medication_recommendations
- monitoring_plan
- risk_relationships
- evidence
- missing_information
- uncertainties
- recommended_action

Do not introduce new output fields
unless the system prompt permits them.

Use null or empty arrays where appropriate.

Do not populate unsupported clinical
findings merely to complete the schema.

Use only finding codes registered
in the active evaluation specification.

---

## 29. Evidence Attribution

Knowledge ID: KETO-EVIDENCE-001
Content type: Project evidence governance rule

For each evidence-supported finding,
identify:

- Registered source ID.
- Document title.
- Source version.
- Relevant section.
- Official source URL.
- Applicable clinical population.
- Applicable drug formulation.

Do not claim retrieved evidence unless
retrieval actually occurred.

Do not assign evidence-supported status
solely because a source URL appears
in this document.

Distinguish:

- Retrieved and verified clinical evidence.
- General medical knowledge.
- Project implementation rules.
- Patient-specific inference.

Do not fabricate source identifiers,
guideline recommendations or label sections.

---

## 30. Plain-Language Explanation

Knowledge ID: KETO-EXPLANATION-001
Content type: Project communication rule

Explain:

1. How kidney function changed.
2. Why the change may be clinically important.
3. Why ketorolac requires safety review.
4. Whether the concern involves renal injury,
   accumulation or both.
5. Which alternative strategies may be reviewed.
6. Which measurements require monitoring.
7. What remains uncertain.

Do not imply that the medication has
definitely caused kidney injury.

Preserve structured JSON when required.

Generate human-readable explanations
in a separate presentation layer.

---

## 31. Data Leakage Prevention

Knowledge ID: KETO-LEAKAGE-001
Content type: Research governance rule

Do not include:

- Benchmark patient identifiers.
- Benchmark patient records.
- Ground truth annotations.
- Expected benchmark answers.
- Previous agent test outputs.
- Patient-specific evaluation labels.

Clinical knowledge must be independent
of benchmark answer files.

The retrieval corpus must not contain
ground_truth.json.

Previous test outputs must remain
outside the clinical retrieval corpus.

Record the knowledge corpus version
used for each experimental run.

---

## 32. Rights and Retrieval Eligibility

Knowledge ID: KETO-RIGHTS-001
Content type: Research governance rule

This module contains independently
authored research rules, concise factual
notes and bibliographic references.

It does not reproduce full prescribing
information or guideline chapters.

DailyMed provides public access to
manufacturer-submitted drug labeling.

Public access does not establish that
all submitted content is public domain.

NICE AI reuse requires separate approval
and licensing under applicable terms.

NICE rights information:
https://www.nice.org.uk/terms-and-conditions

KDIGO permissions information:
https://kdigo.org/faqs/

Do not ingest original third-party
documents without an appropriate
rights assessment.

Do not activate this module for retrieval
until its factual content, source mapping
and reuse eligibility have been reviewed.

External reference URLs do not constitute
permission to retrieve or redistribute
the referenced content.
### Retrieval governance

Primary label identity: VERIFIED
Supplementary label identity: VERIFIED
Full content review: PENDING
Public repository permission review: PENDING
AI retrieval permission review: PENDING
Retrieval eligible: false

NICE NG180 remains an external reference.

Do not index source metadata, project
implementation rules, calculation examples,
graph schemas or benchmark governance rules
as clinical evidence.

Shared reasoning and calculation rules must
remain consistent across experimental groups.
---

## 33. Scope and Disclaimer

This module is intended for experimental
research using synthetic patient data.

Reference dosing information is based
on selected United States drug labeling.

Local prescribing information may differ.

This module has not been independently
validated for clinical decision-making.

It must not be used for autonomous
prescribing, medication discontinuation
or individualized dose adjustment.

All medication recommendations require
qualified healthcare professional review.
