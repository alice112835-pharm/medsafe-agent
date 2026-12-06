
# AKI Definition and Staging

## Document Metadata

- Module ID: KB-01
- Document ID: MEDSAFE-AKI-CORE-001
- Document version: 1.0.1
- Last source verification: 2026-12-06
- Primary source ID: KDIGO-AKI-2012
- Guideline version: 2012
- Publication status: FINAL
- Population: Adult hospitalized patients
- Application: Experimental medication safety screening
- Document type: Independently authored factual notes and implementation rules
- Clinical review status: PENDING
- Permission review status: PENDING
- Retrieval eligibility: PENDING
- Research use only: true

This document supports an experimental clinical
decision support system using synthetic patient data.

It is not an official KDIGO publication, an
authorized reproduction of the guideline, or a
validated clinical decision-making protocol.

Clinical thresholds and project-specific
implementation rules are identified separately.

---

## 1. AKI Identification

Knowledge ID: AKI-DEF-001
Source ID: KDIGO-AKI-2012
Source section: Recommendation 2.1.1
Content type: Clinical criteria
Recommendation grading: Not Graded

For adult patients, an AKI screening result is
positive when at least one condition is satisfied:

- SCr increase >= 0.3 mg/dL over <= 48 hours.
- SCr ratio >= 1.5 relative to baseline,
  with onset within the preceding 7 days.
- Urine output < 0.5 mL/kg/h over 6 hours.

The criteria operate independently.

A positive creatinine criterion does not require
a simultaneous positive urine output criterion.

---

## 2. Creatinine-Based Severity

Knowledge ID: AKI-STAGE-SCR-001
Source ID: KDIGO-AKI-2012
Source section: Recommendation 2.1.2
Content type: Clinical thresholds
Recommendation grading: Not Graded

After establishing AKI, evaluate the highest
applicable severity threshold.

Stage 1:
- SCr ratio >= 1.5 and < 2.0.
- Or acute SCr increase >= 0.3 mg/dL
  within 48 hours.

Stage 2:
- SCr ratio >= 2.0 and < 3.0.

Stage 3:
- SCr ratio >= 3.0.
- Or acute SCr elevation to >= 4.0 mg/dL.
- Or initiation of renal replacement therapy
  for the AKI episode.

Evaluate Stage 3 before Stage 2,
and Stage 2 before Stage 1.

A chronically elevated SCr concentration
alone does not establish acute kidney injury.

---

## 3. Urine Output-Based Severity

Knowledge ID: AKI-STAGE-UO-001
Source ID: KDIGO-AKI-2012
Source section: Recommendation 2.1.2
Content type: Clinical thresholds

Stage 1:
- Urine output < 0.5 mL/kg/h
  for 6 to less than 12 hours.

Stage 2:
- Urine output < 0.5 mL/kg/h
  for at least 12 hours.

Stage 3:
- Urine output < 0.3 mL/kg/h
  for at least 24 hours.
- Or anuria for at least 12 hours.

Use the highest supported severity category.

---

## 4. Combined AKI Severity

Knowledge ID: AKI-STAGE-COMB-001
Content type: Project implementation rule
Clinical basis: KDIGO-AKI-2012, Section 2.1

Assess creatinine-based severity and urine
output-based severity separately.

When both are assessable, select the higher
supported stage.

When one component is unavailable:

- Preserve the stage established by the
  available component.
- Mark the unavailable component as null.
- Report that a higher stage cannot be excluded
  when relevant information is missing.

Do not average the two stages.

Do not require agreement between the two
components before identifying AKI.

Do not use Stage 0 as a synonym for missing data.

---

## 5. Baseline Creatinine Selection

Knowledge ID: AKI-BASELINE-001
Content type: Project implementation rule
Clinical basis: KDIGO-AKI-2012, Chapter 2.4

Prefer a documented stable creatinine measurement
with a known measurement time.

Record:

- Baseline creatinine value.
- Measurement unit.
- Measurement time.
- Source of the baseline.
- Baseline reliability.
- Relevant clinical context.

Do not automatically treat the first inpatient
creatinine measurement as a stable baseline.

A patient may already have AKI at admission.

If no reliable baseline is available:

- Report baseline uncertainty.
- Do not invent a baseline value.
- Do not assume normal baseline kidney function.
- Evaluate documented changes within 48 hours.
- Evaluate available urine output criteria.
- Identify the additional information required.

This prototype does not automatically estimate
baseline creatinine from an assumed normal GFR.
A reliable stable baseline is not required
to evaluate the absolute creatinine-change
criterion when valid serial measurements
within 48 hours are available.

Do not label an earlier inpatient
measurement as a stable baseline solely
because it is used for comparison.

Assess the absolute-change criterion
independently from the baseline-ratio
criterion.
---

## 6. Creatinine Calculation Rules

Knowledge ID: AKI-CALC-SCR-001
Content type: Project calculation rule

Required input:

- Current SCr.
- Valid comparison SCr.
- Measurement timestamps.
- Consistent measurement units.

### Absolute change

absolute_change = current_scr - comparison_scr

### Relative change

relative_change_percent =
    ((current_scr - baseline_scr)
    / baseline_scr) * 100

### Creatinine ratio

creatinine_ratio = current_scr / baseline_scr

### Elapsed time

elapsed_hours = current_hour - comparison_hour

### Unit conversion

SCr in micromol/L = SCr in mg/dL * 88.4

SCr in mg/dL = SCr in micromol/L / 88.4

Do not compare values with incompatible units.

Do not divide by zero.

A baseline creatinine value must be positive
before calculating a ratio or percentage.

Use unrounded values for threshold comparisons.

Round only the displayed results.

Prefer externally calculated numerical values
from a validated deterministic calculation
function over LLM-generated arithmetic.

---

## 7. Temporal Assessment

Knowledge ID: AKI-TIME-001
Content type: Project implementation rule

Sort clinical measurements chronologically.

Use only observations available at or before
the requested assessment hour.

For the 48-hour absolute-change criterion:

- Identify valid earlier measurements within
  the preceding 48 hours.
- Compare the current value with eligible
  earlier values.
- Record the measurement pair supporting
  the criterion.

For the baseline-ratio criterion:

- Identify a reliable baseline.
- Establish whether the acute increase
  occurred or is reasonably presumed to have
  occurred within the preceding 7 days.
- Report uncertainty if onset cannot
  be established.

A baseline measurement may predate the
48-hour assessment window.

Do not use that older measurement alone
to establish the 48-hour absolute-change criterion.

Distinguish:

- Current assessment stage.
- Highest observed stage during the episode.
- Direction of creatinine change.

A subsequent creatinine decrease does not erase
an AKI event that was previously documented.

Do not use future observations.

Do not interpolate missing laboratory values
and present them as measured results.

---

## 8. Urine Output Calculation

Knowledge ID: AKI-CALC-UO-001
Content type: Project calculation rule

Required input:

- Urine volume in mL.
- Patient weight in kg.
- Observation start time.
- Observation end time.

duration_hours = end_hour - start_hour

urine_output_rate =
    urine_volume_ml / (weight_kg * duration_hours)

Output unit: mL/kg/h

The weight and observation duration must
both be greater than zero.

Urine volume must not be negative.

Record the weight used in the calculation.

Do not substitute total fluid output for
urine output.

Total fluid output may include drains,
gastrointestinal losses and other non-urinary
fluid losses.

Do not confuse:

- mL/h
- mL/kg/h
- mL/kg/day
- mL/day

When combining observation intervals:

- Confirm that the intervals do not overlap.
- Confirm that the required interval is covered.
- Sum the measured urine volumes.
- Use the total covered observation duration.
- Report any gaps or missing measurements.

Do not treat undocumented urine output as zero.

---

## 9. Urine Output Data Resolution

Knowledge ID: AKI-UO-RESOLUTION-001
Content type: Project implementation rule

Urine output interpretation depends on both
the measured volume and the observation duration.

A 24-hour urine output record provides
an average for that 24-hour interval.

It does not automatically provide the
urine output distribution within shorter
6-hour or 12-hour intervals.

When a 24-hour average is above the oliguria
threshold, shorter oliguria episodes cannot
necessarily be excluded.

When an aggregate interval is below a threshold,
evaluate whether the interval duration and
measurement completeness support the criterion.

Do not require hourly measurements when a
complete measured aggregate interval is
sufficient for the specific criterion.

Do not invent hourly measurements from
a daily aggregate.

Do not infer anuria from missing observations.

Report insufficient temporal resolution
when a required interval cannot be evaluated.

---

## 10. Normal Reference Interval

Knowledge ID: AKI-REF-RANGE-001
Content type: Project interpretation rule

A laboratory reference interval describes
the interpretation of an absolute laboratory value.

AKI screening also depends on the change
relative to earlier kidney function.

Therefore:

- Do not exclude AKI solely because the
  current SCr is within the laboratory
  reference interval.
- Evaluate absolute and relative changes.
- Evaluate the corresponding time windows.
- Evaluate urine output independently.

Do not use the upper reference limit as
the only AKI detection threshold.

---

## 11. Dynamic Kidney Function and Medication Safety

Knowledge ID: AKI-DYNAMIC-RENAL-001
Content type: Project medication safety rule

During rapidly changing kidney function,
creatinine-based estimates of renal clearance
may not accurately represent current
drug elimination.

The prototype must distinguish:

- AKI severity.
- Estimated kidney function.
- Drug-specific renal clearance.
- Medication-related toxicity risk.
- Medication indication.
- Drug exposure and monitoring requirements.

AKI stage alone does not determine a universal
medication dose adjustment.

Do not automatically apply a stable CKD dosing
table to a patient with evolving AKI.

Do not generate an individualized replacement
dose solely from the AKI stage.

Drug-specific dosing recommendations require
appropriate prescribing information and
patient-specific clinical assessment.

If reliable dosing information is unavailable,
recommend professional medication review
and report the evidence limitation.

---

## 12. Clinical Context and Causality

Knowledge ID: AKI-CONTEXT-001
Content type: Project interpretation rule
Clinical basis: KDIGO-AKI-2012, Chapters 2.2-2.3

Review available information about:

- Infection and sepsis.
- Blood pressure and perfusion.
- Fluid intake and losses.
- Recent surgery.
- Potential nephrotoxic exposures.
- Medication administration history.
- Urinary obstruction.
- Pre-existing kidney disease.
- Relevant laboratory changes.

Distinguish observed findings from
suspected mechanisms.

Medication exposure followed by increasing
creatinine does not independently establish
drug-induced AKI.

Reduced oral intake does not independently
establish hypovolemia.

A normal or improving blood pressure does not
independently establish adequate renal perfusion.

An increasing BUN concentration does not
independently establish the cause of AKI.

Document plausible contributors without
assigning unsupported causal certainty.

---

## 13. Monitoring and Reassessment

Knowledge ID: AKI-MONITOR-001
Source ID: KDIGO-AKI-2012
Source section: Recommendations 2.2.3 and 2.3.1-2.3.4
Content type: Clinical factual notes

Serial creatinine and urine output measurements
support AKI surveillance and severity assessment.

Investigate potentially reversible causes.

Adapt monitoring to clinical risk and progression.

Consider kidney health reassessment
three months after an AKI episode.

---

## 14. Medication Review Triggers

Knowledge ID: AKI-MED-REVIEW-001
Content type: Project implementation rule

Trigger a medication safety review when:

- AKI criteria are met.
- Creatinine continues to increase.
- Urine output deteriorates.
- A potentially nephrotoxic medication is present.
- Drug accumulation is suspected.
- A relevant drug concentration is abnormal.
- Renal dosing information may no longer
  reflect current kidney function.

For each medication under review, identify:

- Medication name.
- Current documented regimen.
- Clinical indication.
- Relevant renal safety concern.
- Potential consequences of continuing treatment.
- Potential consequences of interrupting treatment.
- Required monitoring.
- Missing clinical information.
- Supporting drug-specific evidence.

Do not assume that every medication requires
discontinuation when AKI develops.

Do not delay necessary treatment solely
because a medication has a renal safety warning.

Medication-specific decisions require
qualified healthcare professional review.

---

## 15. Missing Information and Assessment Status

Knowledge ID: AKI-MISSING-001
Content type: Project implementation rule

Use the following assessment status categories:

criteria_met:

At least one supported AKI criterion
has been satisfied.

criteria_not_met:

No AKI criterion is identified in the
available and adequately assessable data.

insufficient_information:

Available measurements are insufficient
to establish or reasonably exclude AKI.

When criteria_not_met is reported, describe
the scope of the available observations.

Do not interpret criteria_not_met as proof
that AKI is impossible.

When one criterion is positive, missing
information in another criterion does not
invalidate the positive result.

Use null for an unassessable stage.

Missing information must not be converted
into a normal finding.

---

## 16. Structured Output Requirements

Knowledge ID: AKI-OUTPUT-001
Content type: Project implementation rule

The AKI assessment should remain compatible
with the MedSafe Agent system prompt.

Required assessment information:

- status
- stage
- creatinine_based_stage
- urine_output_based_stage
- baseline_creatinine
- current_creatinine
- absolute_change
- relative_change
- creatinine_ratio
- creatinine_unit
- urine_output_assessment
- criteria_met
- assessment_limitations

For this project:

relative_change is expressed as a percentage.

creatinine_ratio is dimensionless.

absolute_change uses the recorded
creatinine unit.

The stage field represents the highest
stage supported by the available data
at the requested assessment time.

When incomplete information could conceal
a higher stage, explicitly report this
in assessment_limitations.

Keep experimental medication risk levels
separate from clinical AKI stages.

Do not equate AKI Stage 1 with low
medication-related risk.

---

## 17. Numerical Verification Examples

Knowledge ID: AKI-CALC-TEST-001
Content type: Original synthetic calculation examples

These examples are independent arithmetic
checks created for this knowledge module.

They are not patient records or benchmark cases.

### Example A: Creatinine change

Comparison SCr: 0.9 mg/dL
Current SCr: 1.3 mg/dL
Elapsed time: 36 hours

Absolute change:

1.3 - 0.9 = 0.4 mg/dL

Relative change:

((1.3 - 0.9) / 0.9) * 100 = 44.44%

Creatinine ratio:

1.3 / 0.9 = 1.4444

The absolute increase and elapsed time
satisfy the creatinine change criterion.

### Example B: Urine output

Urine volume: 420 mL
Body weight: 70 kg
Observation duration: 12 hours

Urine output rate:

420 / (70 * 12) = 0.5 mL/kg/h

This value is exactly 0.5 mL/kg/h.

It is not below 0.5 mL/kg/h.

### Example C: Urine output

Urine volume: 252 mL
Body weight: 70 kg
Observation duration: 12 hours

Urine output rate:

252 / (70 * 12) = 0.3 mL/kg/h

If the interval is complete and reliable,
the result supports urine output-based
Stage 2.

It does not establish Stage 3.

The Stage 3 low-output threshold requires
a rate below 0.3 mL/kg/h and the applicable
observation duration.

---

## 18. Evidence Attribution

Knowledge ID: AKI-EVIDENCE-001
Content type: Project evidence governance rule

For guideline-supported clinical claims,
identify:

- Source ID: KDIGO-AKI-2012
- Guideline version: 2012
- Relevant recommendation or chapter.
- Official source URL.

For calculation and implementation rules,
identify the relevant project knowledge ID.

Do not describe project implementation rules
as official KDIGO recommendations.

Do not claim that evidence was retrieved
unless a retrieval operation actually occurred.

Do not fabricate source IDs, URLs,
publication dates or recommendation numbers.

A retrieved source must support the
specific clinical claim before the claim
is classified as verified evidence.

---

## 19. Guideline Version Control

Knowledge ID: AKI-VERSION-001
Content type: Project governance rule

The reference version for this module
is the published KDIGO 2012 AKI guideline.

The KDIGO 2024 CKD guideline is not used
as a replacement for AKI staging criteria.

Public review drafts are excluded from
the active clinical evidence corpus.

Before adopting a future finalized guideline:

- Verify official publication status.
- Review changes to clinical criteria.
- Update the evidence registry.
- Update affected knowledge modules.
- Update the system prompt if necessary.
- Review benchmark reference annotations.
- Repeat validation experiments.
- Preserve previous experimental results.

Do not silently change the guideline version
during a controlled comparison experiment.

---

## 20. Benchmark Data Separation

Knowledge ID: AKI-DATA-LEAKAGE-001
Content type: Project research governance rule

The retrieval corpus must not contain:

- Evaluation patient identifiers.
- Benchmark patient records.
- Ground truth annotations.
- Expected benchmark answers.
- Previous Agent responses.
- Patient-specific evaluation explanations.

Keep evaluation materials separate
from clinical knowledge records.

Use independent synthetic examples
for calculation verification.

Do not use benchmark labels to generate
patient assessments during evaluation.

---

## 21. Source and Rights Information

Source ID: KDIGO-AKI-2012

Title:
KDIGO Clinical Practice Guideline for
Acute Kidney Injury.

Organization:
Kidney Disease: Improving Global Outcomes.

Publication:
Kidney International Supplements.
2012; Volume 2, Issue 1.

Official guideline page:
https://kdigo.org/guidelines/acute-kidney-injury/

Official guideline document:
https://kdigo.org/wp-content/uploads/2019/01/KDIGO-2012-AKI-Guideline-English.pdf

Relevant sections:
- Chapter 2.1, pages 19-22.
- Chapter 2.2, pages 23-24.
- Chapter 2.3, pages 25-27.
- Chapter 2.4, pages 28-32.

Rights holder:
KDIGO.

Rights and permissions information:
https://kdigo.org/faqs/

This module contains clinical factual thresholds,
original calculations and independently
authored project implementation rules.

No original guideline tables, figures,
logos or full-text chapters are reproduced.

Public availability does not establish
permission for unrestricted reuse.

Permission and clinical review must be
completed before production indexing.

---

## 22. Disclaimer

This knowledge module is intended for
educational research using synthetic data.

It has not been clinically validated.

It does not authorize autonomous diagnosis,
prescribing, medication discontinuation,
dose adjustment or renal replacement therapy.

All clinical interpretations and medication
recommendations require qualified healthcare
professional review.
