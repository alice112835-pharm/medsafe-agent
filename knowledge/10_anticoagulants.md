# Anticoagulants:
# Dynamic Medication Safety in Acute Kidney Injury

## Document Metadata

- Module ID: KB-10
- Document ID: MEDSAFE-ANTICOAGULANT-001
- Document version: 1.0.0
- Source verification date: 2026-12-07
- Language: English
- Clinical review status: PENDING
- Permission review status: PENDING
- Retrieval eligibility: false
- Research use only: true

### Clinical scope

Adult hospitalized and critically ill
patients with acute kidney injury,
evolving renal dysfunction or
renal recovery.

Covered medication:

- Enoxaparin sodium

Primary clinical topics:

- Anticoagulant pharmacology
- Renal dose assessment
- Drug accumulation
- Anti-Factor Xa monitoring
- Hemorrhagic complications
- Platelet monitoring
- Heparin-induced thrombocytopenia
- Protamine reversal
- Hemodialysis
- Dynamic medication reassessment

This document supports a research
prototype.

It is not a validated clinical decision
support system, anticoagulation
prescribing engine or emergency
treatment protocol.

---

# 1. Evidence Sources

## 1.1 Source registration

Knowledge ID: AC-SOURCE-001

Evidence type: source_metadata

### Enoxaparin prescribing information

Proposed source ID:
DRUG-ENOXAPARIN-001

Product:
Lovenox (enoxaparin sodium injection)

Source type:
U.S. prescribing information

Official repository:
DailyMed, U.S. National Library
of Medicine

Set ID:
3d263380-4f44-4fd8-aa2a-e69702ab258f

Displayed SPL section effective date:
2025-05-31

URL:
https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=3d263380-4f44-4fd8-aa2a-e69702ab258f

Relevant sections:

- Boxed Warning
- 1 Indications and Usage
- 2.2 Adult Dosage
- 2.3 Severe Renal Impairment
- Table 1
- 2.4 Geriatric STEMI
- 2.5 Administration
- 2.6 Monitoring for Safety
- 4 Contraindications
- 5.1 Spinal/Epidural Hematoma
- 5.2 Increased Risk of Hemorrhage
- 5.3 Concomitant Medical Conditions
- 5.4 HIT and HIT with Thrombosis
- 5.5 Thrombocytopenia
- 5.6 Interchangeability
- 7 Drug Interactions
- 8.7 Renal Impairment
- 8.8 Low-Weight Patients
- 8.9 Obese Patients
- 10 Overdosage
- 12 Clinical Pharmacology

Source accessibility: VERIFIED
Selected renal dosing content: VERIFIED
Selected pharmacokinetic content: VERIFIED
Selected platelet warnings: VERIFIED
Selected reversal content: VERIFIED
Exact SPL version number: PENDING
Full content review: PENDING

### ASH anticoagulation guidelines

Proposed source ID:
ASH-ANTICOAGULATION-2018

Title:
American Society of Hematology
2018 guidelines for management
of venous thromboembolism:
optimal management of
anticoagulation therapy.

Publication:
Blood Advances, 2018.

DOI:
10.1182/bloodadvances.2018024893

PMCID:
PMC6258922

URL:
https://pmc.ncbi.nlm.nih.gov/articles/PMC6258922/

Relevant recommendations:

- Recommendation 1:
  Weight-based LMWH dosing.
- Recommendation 7:
  Anti-Xa monitoring in renal dysfunction.
- Recommendation 8:
  Anti-Xa monitoring in obesity.
- Recommendation 20:
  Protamine in life-threatening bleeding.

Source identity: VERIFIED
Selected recommendations: VERIFIED
Full guideline review: PENDING

### ASH HIT guidelines

Proposed source ID:
ASH-HIT-2018

Title:
American Society of Hematology
2018 guidelines for management
of venous thromboembolism:
heparin-induced thrombocytopenia.

Publication:
Blood Advances, 2018.

DOI:
10.1182/bloodadvances.2018024489

PMCID:
PMC6258919

URL:
https://pmc.ncbi.nlm.nih.gov/articles/PMC6258919/

Relevant topics:

- Platelet monitoring.
- 4Ts score.
- HIT immunoassays.
- Functional assays.
- Suspected HIT.
- Acute HIT management.
- Renal replacement therapy.

Source identity: VERIFIED
Selected management recommendations:
VERIFIED

Full platelet monitoring schedule
and scoring table verification:
PENDING

Full guideline review: PENDING

### Queensland Health anticoagulant guideline

Proposed source ID:
QH-ANTICOAGULATION-2026

Title:
Anticoagulant Guideline for
Hospitalised Adult Patients.

Issuing organization:
Queensland Health, Australia.

Displayed minor update:
June 2026.

URL:
https://www.health.qld.gov.au/?a=1152213

Relevant topics:

- Renal impairment.
- Unstable kidney function.
- Therapeutic LMWH.
- Hemodialysis.
- Anti-Xa monitoring.

Selected renal guidance:
VERIFIED

Exact archived version:
PENDING

Full guideline review:
PENDING

This is a jurisdiction-specific
hospital anticoagulation guideline.

Do not treat it as a universal
FDA regulatory requirement.

### Shared renal references

- KDIGO-AKI-2012
- KDIGO-CKD-2024
- FDA-RENAL-PK-2024
- NIDDK-RENAL-DOSING-001
- CJASN-AKI-MEDICATION-2023

Refer to KB-01, KB-02 and KB-06.

Shared renal sources were not fully
reverified in this module.

All proposed source IDs require
formal registry reconciliation.

All source permission statuses:
PENDING

Retrieval eligible: false

---

# 2. Anticoagulant Pharmacology

## 2.1 Drug classification

Knowledge ID: AC-ENOX-CLASS-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source sections:
11 and 12

Enoxaparin is a low molecular
weight heparin (LMWH).

Its anticoagulant properties
differ from those of unfractionated
heparin (UFH) and direct oral
anticoagulants.

Different anticoagulants have
different pharmacokinetic,
monitoring and reversal properties.

---

## 2.2 Mechanism of action

Knowledge ID: AC-ENOX-MOA-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
12 Clinical Pharmacology

Enoxaparin enhances antithrombin-
mediated inhibition of activated
coagulation factors.

Its activity against Factor Xa
is relatively greater than its
activity against Factor IIa.

Factor IIa is also known
as thrombin.

Enoxaparin does not directly
dissolve an existing thrombus.

Detailed molecular mechanism
source mapping: PENDING

---

## 2.3 Anticoagulant activity distinction

Knowledge ID: AC-ENOX-PD-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
12.2 Pharmacodynamics

Enoxaparin exhibits both
anti-Factor Xa and anti-Factor IIa
activities.

Its relative anti-Xa activity
is greater than that of
unfractionated heparin when
compared using the anti-Xa
to anti-IIa activity ratio.

This ratio does not independently
establish clinical efficacy
or individual bleeding risk.

---

## 2.4 Interchangeability

Knowledge ID: AC-ENOX-INTERCHANGE-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
5.6

Enoxaparin is not interchangeable
unit for unit with unfractionated
heparin or other LMWH products.

Manufacturing processes,
molecular weight distributions,
biological activities and
dosing instructions differ.

---

## 2.5 Product and dose identification

Knowledge ID: AC-ENOX-PRODUCT-001

Evidence type: project_rule

Verify:

- Active ingredient.
- Product formulation.
- Product concentration.
- Dose unit.
- Administration route.
- Actual administered dose.
- Treatment indication.

Distinguish:

- Milligrams of enoxaparin.
- Milliliters of injection solution.
- Anti-Xa international units.
- Laboratory Anti-Xa activity.

Do not confuse administered
drug mass with measured
plasma anticoagulant activity.

Do not perform unit-for-unit
conversion between different
heparin products.

---

# 3. Pharmacokinetics and AKI

## 3.1 Renal elimination

Knowledge ID: AC-ENOX-PK-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
12.3 Pharmacokinetics

Enoxaparin undergoes metabolism
to lower molecular weight species.

Renal elimination contributes
to the removal of active and
inactive fragments.

Impaired renal function can
reduce clearance of anti-Xa
activity and increase exposure.

Do not describe enoxaparin
as being exclusively eliminated
unchanged by the kidneys.

---

## 3.2 Anti-Xa activity half-life

Knowledge ID: AC-ENOX-HALFLIFE-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
12.3 Elimination

The referenced label reports
an anti-Xa activity half-life
of approximately:

- 4.5 hours after a single
  subcutaneous administration.
- 7 hours after repeated
  administration.

These observations describe
anti-Xa activity kinetics.

They are not universal
patient-specific elimination
half-lives during AKI.

---

## 3.3 Renal impairment exposure

Knowledge ID: AC-ENOX-RENAL-PK-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source sections:
8.7 and 12.3

Renal dysfunction increases
enoxaparin exposure.

In the referenced study,
repeated 40 mg once-daily
subcutaneous administration
produced approximately 65 percent
greater steady-state anti-Xa AUC
in severe renal impairment.

Severe renal impairment was
defined as CrCl below 30 mL/min.

This is a population-level
pharmacokinetic observation.

It is not an individual
bleeding probability or
a universal dose reduction factor.

---

## 3.4 Repeated administration

Knowledge ID: AC-ENOX-REPEAT-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
12.3 Absorption

Repeated enoxaparin administration
can produce greater exposure
than a single administration.

The time required to approach
steady state varies with
the regimen and elimination
characteristics.

Stable-population pharmacokinetic
observations cannot establish
steady state during evolving AKI.

---

## 3.5 AKI accumulation assessment

Knowledge ID: AC-ENOX-AKI-001

Evidence type: project_rule

Evaluate:

- Serial serum creatinine.
- Renal function trajectory.
- Actual medication administrations.
- Dose and dosing interval.
- Duration of exposure.
- Previous regimen modifications.
- Available Anti-Xa results.
- Bleeding observations.
- Kidney replacement therapy.

Do not infer an exact
enoxaparin concentration
from CrCl alone.

Do not assume that a previously
tolerated regimen remains safe
after renal deterioration.

Apply KB-06 renal estimation
and temporal safeguards.

---

## 3.6 Accumulation versus nephrotoxicity

Knowledge ID: AC-ENOX-ACCUM-DISTINCT-001

Evidence type: project_rule

Distinguish:

- Reduced renal elimination.
- Increased anticoagulant exposure.
- Suspected drug accumulation.
- Observed bleeding.
- Confirmed adverse drug reaction.
- Direct renal tissue injury.

Renal accumulation does not
independently establish
direct nephrotoxicity.

Do not classify enoxaparin
as a direct nephrotoxin solely
because renal impairment
increases its exposure.

---

# 4. Indication and Renal Dose Assessment

## 4.1 Anticoagulation indication

Knowledge ID: AC-ENOX-INDICATION-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source sections:
1 and 2.2

Enoxaparin has indication-specific
regimens for venous thrombosis
prevention, venous thrombosis
treatment and selected acute
coronary syndromes.

The appropriate regimen depends
on treatment purpose and
clinical context.

---

## 4.2 Prophylaxis versus treatment

Knowledge ID: AC-ENOX-INTENSITY-001

Evidence type: project_rule

Distinguish:

- Prophylactic anticoagulation.
- Therapeutic anticoagulation.
- Acute coronary syndrome treatment.
- Extracorporeal circuit anticoagulation.
- Unknown anticoagulation indication.

Do not infer the indication
solely from the administered dose.

Do not compare a prophylactic
regimen against a therapeutic
dose table.

Do not classify a prophylactic
dose as undertreatment without
establishing the indication.

---

## 4.3 Severe renal impairment threshold

Knowledge ID: AC-ENOX-RENAL-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source sections:
2.3 and 8.7

The referenced U.S. label
requires reduced regimens
for severe renal impairment.

The threshold is:

CrCl below 30 mL/min.

The renal metric is absolute
creatinine clearance in mL/min.

The threshold applies to
both prophylactic and
therapeutic regimens.

---

## 4.4 Adult renal dosing reference

Knowledge ID: AC-ENOX-DOSE-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source location:
Sections 2.2 and 2.3, Table 1

Selected adult U.S. label regimens:

| Indication | Usual reference regimen | CrCl below 30 mL/min |
|---|---|---|
| Acute medical illness VTE prevention | 40 mg SC daily | 30 mg SC daily |
| Abdominal surgery VTE prevention | 40 mg SC daily | 30 mg SC daily |
| Hip or knee replacement VTE prevention | 30 mg SC every 12 hours | 30 mg SC daily |
| Inpatient acute DVT with or without PE | 1 mg/kg SC every 12 hours or 1.5 mg/kg SC daily | 1 mg/kg SC daily |
| Outpatient acute DVT without PE | 1 mg/kg SC every 12 hours | 1 mg/kg SC daily |

The table summarizes selected
dose and interval references.

It does not reproduce the complete
label treatment protocol.

The referenced DVT regimens
include indication-specific
concurrent warfarin treatment.

Surgical timing, treatment duration,
transition requirements and
alternative hip replacement
regimens require separate review.

This table is not an individualized
prescription.

---

## 4.5 Mild and moderate renal impairment

Knowledge ID: AC-ENOX-RENAL-MODERATE-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source sections:
2.3 and 8.7

The referenced label does not
require routine renal dose
reduction for CrCl from
30 to 80 mL/min.

However, patients with renal
impairment require observation
for hemorrhagic complications.

Absence of a mandatory
dose reduction does not
establish absence of risk.

---

## 4.6 Acute coronary syndrome safeguards

Knowledge ID: AC-ENOX-ACS-001

Evidence type: project_rule

Acute coronary syndrome regimens
have separate requirements.

Relevant variables include:

- Acute coronary syndrome subtype.
- Patient age.
- Renal function.
- Concurrent antiplatelet treatment.
- Intravenous bolus requirements.
- Percutaneous coronary intervention.
- Actual administration timing.

Do not apply DVT or routine
prophylaxis dosing tables
to acute coronary syndrome.

Complete ACS dosing reference
verification: PENDING

Retrieval eligible: false

---

## 4.7 Renal table applicability

Knowledge ID: AC-ENOX-DOSE-VALIDATE-001

Evidence type: project_rule

Before comparing a regimen
with the label reference,
establish:

- Treatment indication.
- Anticoagulation intensity.
- Patient weight.
- Dose unit.
- Administration route.
- Actual dosing interval.
- Renal estimation method.
- Renal function stability.
- Dialysis status.

Use the unrounded renal estimate
when evaluating the threshold.

Do not silently substitute
indexed eGFR for CrCl.

CrCl equal to 30 mL/min is
not below the label threshold.

Do not automatically classify
a patient with non-steady-state
AKI as having stable renal
function.

Do not generate an autonomous
replacement prescription.

---

## 4.8 Unstable kidney function

Knowledge ID: AC-ENOX-UNSTABLE-001

Evidence type: clinical_evidence_candidate

Source ID:
QH-ANTICOAGULATION-2026

Source location:
Renal function monitoring guidance

The referenced hospital guideline
takes a conservative approach
to therapeutic LMWH during
unstable kidney function and
dialysis dependence.

It favors consideration of
unfractionated heparin in
these settings.

Exceptional LMWH use may
require specialist supervision.

This is jurisdiction-specific
clinical guidance, not a
universal regulatory prohibition.

---

## 4.9 Alternative anticoagulant assessment

Knowledge ID: AC-ENOX-ALTERNATIVE-001

Evidence type: project_rule

Consider whether professional
review of anticoagulant selection
is required when renal function
changes substantially.

Do not assume that switching
to unfractionated heparin is
appropriate for every patient.

Evaluate:

- Anticoagulation indication.
- Current bleeding risk.
- Current thrombosis risk.
- HIT history.
- Suspected HIT.
- Renal function.
- Monitoring availability.

Do not recommend heparin
as an automatic alternative
when immune-mediated HIT
is suspected.

Do not independently select
or prescribe a replacement
anticoagulant.

---

# 5. Body Weight and Dose Assessment

## 5.1 Low body weight

Knowledge ID: AC-ENOX-LOWWEIGHT-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
8.8

Fixed prophylactic dosing
may produce greater exposure
in low-body-weight patients.

The referenced label identifies:

- Women weighing below 45 kg.
- Men weighing below 57 kg.

These patients require
attention to bleeding risk.

These thresholds do not
establish a universal
alternative prophylactic dose.

---

## 5.2 Obesity and prophylaxis

Knowledge ID: AC-ENOX-OBESITY-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
8.9

Obesity can increase
thromboembolic risk.

The referenced label identifies
uncertainty regarding optimal
prophylactic dosing in obesity.

Do not assume that a single
fixed-dose adjustment applies
to all obese patients.

---

## 5.3 Weight-based VTE treatment

Knowledge ID: AC-ENOX-WEIGHT-001

Evidence type: clinical_evidence_candidate

Source ID:
ASH-ANTICOAGULATION-2018

Recommendation:
1

For weight-based LMWH treatment
of acute VTE in patients
with obesity, ASH favors
actual body weight rather
than an arbitrary maximum
dose cap.

Recommendation strength:
Conditional

Certainty of evidence:
Very low

This recommendation concerns
therapeutic VTE dosing.

It does not define an obesity
prophylaxis regimen.

---

## 5.4 Weight-based calculation

Knowledge ID: AC-ENOX-DOSE-CALC-001

Evidence type: calculation_definition

For a verified weight-based
dose reference:

reference_dose_mg =
dose_mg_per_kg * weight_kg

For a regular scheduled regimen:

scheduled_daily_dose_mg =
dose_per_administration_mg *
scheduled_administrations_per_day

These calculations describe
reference or scheduled doses.

Actual administered daily dose
must be calculated from
administration records.

The body weight used for
drug dosing is not necessarily
the same weight descriptor
used for renal estimation.

Do not generate a dose
without an applicable
clinical reference.

---

# 6. Anti-Factor Xa Monitoring

## 6.1 Anti-Xa activity

Knowledge ID: AC-ENOX-ANTIXA-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source sections:
2.6 and 12.3

Anti-Xa testing can provide
information about enoxaparin-
associated anticoagulant activity.

Anti-Xa activity is not
equivalent to an individual
probability of bleeding.

---

## 6.2 PT and aPTT limitations

Knowledge ID: AC-ENOX-PT-APTT-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
2.6 Monitoring for Safety

Routine PT and aPTT are
inadequate measures of
enoxaparin anticoagulant activity.

Normal PT or aPTT does not
exclude clinically relevant
enoxaparin exposure.

---

## 6.3 Peak activity timing

Knowledge ID: AC-ENOX-ANTIXA-PEAK-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
12.3 Absorption

Peak anti-Xa activity generally
occurs approximately 3 to 5 hours
after subcutaneous administration
in the referenced studies.

This pharmacokinetic observation
does not establish a universal
sampling protocol for every
clinical indication.

---

## 6.4 Anti-Xa use in renal impairment

Knowledge ID: AC-ENOX-ANTIXA-LABEL-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
2.6

The prescribing information
permits consideration of
Anti-Xa testing in renal
impairment and selected
bleeding or coagulation
assessment situations.

This is not a requirement
for routine Anti-Xa-guided
dose adjustment in all patients.

---

## 6.5 ASH renal monitoring recommendation

Knowledge ID: AC-ENOX-ANTIXA-ASH-001

Evidence type: clinical_evidence_candidate

Source ID:
ASH-ANTICOAGULATION-2018

Recommendation:
7

For LMWH treatment of VTE
in patients with CrCl below
30 mL/min, ASH suggests
against routine Anti-Xa-guided
dose adjustment.

Label-based renal dose
adjustment or an appropriate
alternative anticoagulant
may be considered instead.

Recommendation strength:
Conditional

Certainty of evidence:
Very low

The recommendation concerns
dose adjustment during VTE
treatment, not every possible
diagnostic use of Anti-Xa testing.

---

## 6.6 Anti-Xa monitoring in obesity

Knowledge ID: AC-ENOX-ANTIXA-OBESITY-001

Evidence type: clinical_evidence_candidate

Source ID:
ASH-ANTICOAGULATION-2018

Recommendation:
8

ASH suggests against routine
Anti-Xa-guided LMWH dose
adjustment for VTE treatment
in patients with obesity.

Recommendation strength:
Conditional

Certainty of evidence:
Very low

This recommendation does not
establish a universal approach
to prophylaxis monitoring.

---

## 6.7 Monitoring recommendation reconciliation

Knowledge ID: AC-ENOX-ANTIXA-SCOPE-001

Evidence type: project_rule

Distinguish:

- Measurement of anticoagulant activity.
- Assessment of suspected accumulation.
- Investigation of bleeding.
- Routine therapeutic dose adjustment.
- Prophylactic target monitoring.

Preserve each source's
population, indication,
recommendation strength and
clinical purpose.

Do not classify different
recommendations as conflicting
without assessing their scope.

Do not resolve a genuine
evidence conflict by selecting
an arbitrary preferred source.

---

## 6.8 Anti-Xa target evidence gap

Knowledge ID: AC-ENOX-ANTIXA-TARGET-001

Evidence type: evidence_gap

A universally applicable
Anti-Xa target range has
not been established for
this module.

Additional review is required
for:

- Prophylactic peak targets.
- Therapeutic once-daily targets.
- Therapeutic twice-daily targets.
- Trough accumulation assessment.
- Assay-specific interpretation.
- Dialysis-specific interpretation.
- Clinical outcome validation.

Review status: PENDING

Retrieval eligible: false

Do not invent target ranges.

Do not interpret a study mean
as a validated therapeutic target.

---

## 6.9 Anti-Xa sampling validation

Knowledge ID: AC-ENOX-ANTIXA-VALIDATE-001

Evidence type: project_rule

Record:

- Anticoagulant identity.
- Assay calibration.
- Anti-Xa result and unit.
- Actual administration time.
- Specimen collection time.
- Result availability time.
- Dosing interval.
- Treatment indication.
- Renal function context.

Distinguish:

- Intended peak.
- Confirmed post-dose sample.
- Intended trough.
- Confirmed pre-dose sample.
- Random sample.
- Unknown sampling context.

Do not use future results.

Do not infer steady state
from a fixed number of doses
during evolving AKI.

An incorrectly timed sample
is not necessarily analytically
invalid, but its clinical
interpretation may be limited.

---

## 6.10 Assay interference

Knowledge ID: AC-ENOX-ANTIXA-ASSAY-001

Evidence type: project_rule

Determine whether the assay
is appropriate for the
anticoagulant being evaluated.

Consider:

- Recent unfractionated heparin.
- Other LMWH products.
- Direct Factor Xa inhibitors.
- Laboratory-specific calibration.
- Possible specimen contamination.

Do not attribute all measured
Anti-Xa activity exclusively
to enoxaparin when other
contributors may be present.

Do not treat UFH-calibrated,
LMWH-calibrated and DOAC-specific
assays as automatically equivalent.

---

# 7. Bleeding Risk

## 7.1 Hemorrhagic complications

Knowledge ID: AC-ENOX-BLEED-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source sections:
4, 5.2 and 5.3

Enoxaparin can cause serious
hemorrhagic complications.

Renal dysfunction and
concurrent conditions affecting
hemostasis may increase concern.

Active major bleeding is
a formal contraindication
in the referenced label.

---

## 7.2 Bleeding assessment

Knowledge ID: AC-ENOX-BLEED-ASSESS-001

Evidence type: project_rule

Evaluate available:

- Hemoglobin trajectory.
- Hematocrit trajectory.
- Platelet count.
- Visible bleeding.
- Hematuria.
- Gastrointestinal bleeding findings.
- Surgical or procedural bleeding.
- Hemodynamic status.
- Transfusion history.

Distinguish observed bleeding
from potential bleeding risk.

A falling hemoglobin value
does not independently prove
anticoagulant-related hemorrhage.

Consider hemodilution,
phlebotomy, surgery and
other causes of anemia.

---

## 7.3 Urgent hemorrhage recognition

Knowledge ID: AC-ENOX-BLEED-URGENT-001

Evidence type: project_rule

Potential urgent findings include:

- Hemodynamic instability with
  suspected hemorrhage.
- Rapid unexplained hemoglobin decline.
- Major ongoing bleeding.
- Suspected intracranial bleeding.
- New severe neurological findings.
- Suspected retroperitoneal bleeding.

Escalate serious suspected
hemorrhage immediately.

Do not delay urgent review
while awaiting Anti-Xa results
or complete renal calculations.

The prototype does not
execute emergency orders.

---

## 7.4 Concurrent hemostasis-altering drugs

Knowledge ID: AC-ENOX-DDI-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source sections:
5 and 7

Concurrent medications affecting
hemostasis can increase
hemorrhagic risk.

Relevant categories include:

- Other anticoagulants.
- Antiplatelet agents.
- NSAIDs.
- Other verified medications
  affecting hemostasis.

Some combinations may be
clinically indicated.

Such combinations require
appropriate benefit-risk
assessment and monitoring.

---

## 7.5 Combined exposure safeguards

Knowledge ID: AC-ENOX-DDI-ASSESS-001

Evidence type: project_rule

Evaluate actual overlapping
medication exposure.

Distinguish:

- Intentional combination therapy.
- Planned anticoagulant transition.
- Unintended duplicate anticoagulation.
- Uncertain administration history.

Do not classify every
anticoagulant combination
as formally contraindicated.

Do not invent additive
or multiplicative bleeding
risk probabilities.

Do not recommend automatic
withdrawal of an indicated
antiplatelet regimen.

---

## 7.6 Neuraxial hematoma warning

Knowledge ID: AC-ENOX-NEURAXIAL-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source locations:
Boxed Warning and Section 5.1

Neuraxial anesthesia and
spinal procedures during
anticoagulant exposure can
be associated with spinal
or epidural hematoma.

Neurological injury may be severe.

Relevant risk factors include
indwelling epidural catheters,
other hemostasis-altering drugs
and traumatic or repeated
spinal procedures.

---

## 7.7 Procedural timing safeguards

Knowledge ID: AC-ENOX-PROCEDURE-001

Evidence type: project_rule

Evaluate:

- Planned procedure.
- Actual procedure time.
- Anticoagulation intensity.
- Last administered dose.
- Renal function.
- Neuraxial catheter status.
- Concurrent antithrombotic therapy.

Do not apply a universal
pre-procedure interruption
interval.

Do not infer that elapsed
time alone establishes
procedural safety.

Exact neuraxial timing
protocol review: PENDING

Request professional review
using the applicable label
and procedural guideline.

---

## 7.8 Hyperkalemia

Knowledge ID: AC-ENOX-K-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source sections:
6.2 and 8.7

Hyperkalemia has been reported
during enoxaparin treatment,
including in patients with
renal failure.

Potassium abnormalities
require assessment of other
contributing conditions
and medications.

Do not attribute hyperkalemia
to enoxaparin without
supporting clinical evidence.

---

# 8. Platelet Monitoring and HIT

## 8.1 Hematological monitoring

Knowledge ID: AC-ENOX-CBC-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
2.6 Monitoring for Safety

Hematological surveillance
during enoxaparin treatment
includes blood counts and
platelet assessment.

Clinical bleeding assessment
and occult blood evaluation
are also relevant.

Monitoring frequency depends
on clinical circumstances
and applicable protocols.

---

## 8.2 Platelet discontinuation warning

Knowledge ID: AC-ENOX-PLT-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
5.5 Thrombocytopenia

The referenced label directs
discontinuation when platelet
count falls below 100,000/mm3.

This is equivalent to
100 x 10^9/L.

This regulatory warning
is not a diagnostic definition
of immune-mediated HIT.

---

## 8.3 HIT mechanism

Knowledge ID: AC-HIT-MOA-001

Evidence type: clinical_evidence_candidate

Source ID:
ASH-HIT-2018

Immune-mediated HIT involves
pathogenic antibodies associated
with platelet factor 4 and
heparin complexes.

Platelet activation and
procoagulant responses may
produce thrombocytopenia
and thrombosis.

HIT is a prothrombotic
adverse drug reaction.

Detailed molecular source
mapping: PENDING

---

## 8.4 HIT history contraindication

Knowledge ID: AC-HIT-HISTORY-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source sections:
4 and 5.4

The referenced label
contraindicates enoxaparin
in patients with immune-mediated
HIT within the preceding
100 days or with circulating
HIT antibodies.

A more remote HIT history
does not automatically establish
safe re-exposure.

Alternative treatment options
and benefit-risk assessment
remain important.

---

## 8.5 Relative platelet decline

Knowledge ID: AC-HIT-PLT-DECLINE-001

Evidence type: calculation_definition

For a valid platelet reference
and subsequent observation:

platelet_decline_percent =
100 * (reference_platelet -
current_platelet) /
reference_platelet

Requirements:

- Compatible platelet units.
- Positive reference value.
- Clinically appropriate
  reference platelet count.
- Valid temporal ordering.

Do not assume the admission
platelet count is always the
correct reference for HIT.

Do not use a future platelet
peak or nadir.

A platelet decline percentage
alone does not diagnose HIT.

---

## 8.6 HIT temporal assessment

Knowledge ID: AC-HIT-TIMING-001

Evidence type: project_rule

Reconstruct relevant heparin
exposure history.

Include when available:

- Enoxaparin administrations.
- Unfractionated heparin.
- Heparin-containing flushes.
- Procedural heparin exposure.
- Dialysis-associated heparin.
- Previous hospitalization exposure.
- Platelet trajectory.
- New thrombosis.

Do not assume that the first
recorded inpatient enoxaparin
dose is the patient's first
heparin exposure.

Do not infer absent prior
exposure from missing records.

---

## 8.7 4Ts clinical assessment

Knowledge ID: AC-HIT-4TS-001

Evidence type: clinical_evidence_candidate

Source ID:
ASH-HIT-2018

Source location:
HIT diagnosis recommendations

The 4Ts framework assesses:

- Thrombocytopenia.
- Timing of platelet decline.
- Thrombosis or related findings.
- Other causes of thrombocytopenia.

The framework estimates
clinical pretest probability.

It is not a confirmatory
laboratory diagnosis.

Exact scoring-table review:
PENDING

---

## 8.8 4Ts scoring safeguards

Knowledge ID: AC-HIT-4TS-VALIDATE-001

Evidence type: project_rule

Do not fabricate missing
4Ts components.

Do not automatically assign
zero points when a required
clinical observation is absent.

Preserve uncertainty when
heparin exposure history,
platelet trajectory or
alternative causes are unclear.

Do not generate a definitive
score without a verified
scoring implementation.

A validated deterministic
4Ts implementation has not
been established in this module.

Use the same scoring logic
across experimental groups
if implemented later.

---

## 8.9 Alternative thrombocytopenia causes

Knowledge ID: AC-HIT-DIFFERENTIAL-001

Evidence type: project_rule

Consider:

- Sepsis.
- Disseminated intravascular coagulation.
- Major surgery.
- Hemodilution.
- Other medication reactions.
- Bone marrow suppression.
- Extracorporeal circuit effects.
- Laboratory artifacts.

Do not classify every
platelet decline as HIT.

Do not exclude HIT solely
because another possible
cause exists.

---

## 8.10 HIT laboratory testing

Knowledge ID: AC-HIT-TEST-001

Evidence type: clinical_evidence_candidate

Source ID:
ASH-HIT-2018

Source location:
Diagnosis of HIT

HIT diagnostic evaluation
may include immunoassays
and functional assays.

Interpretation depends on
clinical pretest probability,
assay characteristics and
the available laboratory findings.

A positive immunoassay
does not independently
establish clinical HIT
in every patient.

Detailed testing algorithm
verification: PENDING

---

## 8.11 Suspected HIT management

Knowledge ID: AC-HIT-MANAGEMENT-001

Evidence type: clinical_evidence_candidate

Source ID:
ASH-HIT-2018

Relevant recommendations:
2.5, 2.6 and 3.1

High-probability suspected HIT
requires prompt heparin
avoidance and consideration
of non-heparin anticoagulation.

Intermediate-probability
management depends on
bleeding risk and the
existing anticoagulation
indication.

Confirmed acute HIT requires
a specific management approach
because of its thrombotic risk.

The referenced guideline
recommends non-heparin
anticoagulation for acute HIT.

---

## 8.12 HIT escalation safeguards

Knowledge ID: AC-HIT-ESCALATE-001

Evidence type: project_rule

Distinguish:

- Isolated thrombocytopenia.
- Possible HIT.
- Suspected HIT.
- Laboratory-supported HIT.
- Confirmed HIT.
- HIT with thrombosis.

Do not diagnose HIT from
platelet count alone.

Do not automatically substitute
unfractionated heparin for
enoxaparin when HIT is suspected.

Escalate clinically concerning
findings promptly.

Do not independently prescribe
a non-heparin anticoagulant.

---

## 8.13 Platelet monitoring schedule gap

Knowledge ID: AC-HIT-MONITOR-GAP-001

Evidence type: evidence_gap

Source ID:
ASH-HIT-2018

A complete risk-stratified
platelet monitoring schedule
has not been verified
for this module.

Additional review is required
for:

- Low-risk exposure.
- Intermediate-risk exposure.
- High-risk exposure.
- Recent previous heparin exposure.
- Postoperative populations.
- Dialysis populations.

Review status: PENDING

Retrieval eligible: false

Do not invent a universal
platelet monitoring interval.

---

# 9. Protamine and Reversal

## 9.1 Protamine reversal

Knowledge ID: AC-ENOX-PROTAMINE-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
10 Overdosage

Protamine sulfate can
partially reverse enoxaparin-
associated anticoagulant effects.

The extent of reversal
depends on the anticoagulant
activity being assessed.

Reversal of anti-Xa activity
is incomplete.

---

## 9.2 Incomplete Anti-Xa neutralization

Knowledge ID: AC-ENOX-PROTAMINE-LIMIT-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
10 Overdosage

The referenced label reports
maximum anti-Xa neutralization
of approximately 60 percent
with protamine.

Residual anticoagulant activity
may remain after reversal.

This value is not a universal
clinical hemostasis success rate.

---

## 9.3 Time-dependent reversal assessment

Knowledge ID: AC-ENOX-PROTAMINE-TIME-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
10 Overdosage

Protamine requirements depend
partly on the administered
enoxaparin dose and elapsed
time since administration.

The label distinguishes
different elapsed-time
categories for reversal.

Renal impairment and repeated
exposure may complicate
assessment of residual activity.

Do not assume that a fixed
elapsed time excludes
persistent anticoagulant effects.

---

## 9.4 Protamine adverse effects

Knowledge ID: AC-ENOX-PROTAMINE-ADR-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
10 Overdosage

Protamine can cause serious
hypotension and severe
hypersensitivity reactions.

Its administration requires
an appropriate clinical
environment and emergency
support capability.

---

## 9.5 ASH life-threatening bleeding guidance

Knowledge ID: AC-ENOX-PROTAMINE-ASH-001

Evidence type: clinical_evidence_candidate

Source ID:
ASH-ANTICOAGULATION-2018

Recommendation:
20

For life-threatening bleeding
during LMWH or UFH treatment
of VTE, ASH supports
consideration of protamine
in addition to anticoagulant
cessation.

Recommendation strength:
Conditional

Certainty of evidence:
Very low

This recommendation does not
apply to every minor or
non-life-threatening bleeding event.

---

## 9.6 Reversal safeguards

Knowledge ID: AC-ENOX-PROTAMINE-VALIDATE-001

Evidence type: project_rule

Evaluate:

- Bleeding severity.
- Actual enoxaparin exposure.
- Last administration time.
- Repeated administration history.
- Renal function.
- Previous reversal treatment.
- Current clinical response.

Do not calculate or issue
an autonomous protamine
administration order.

Do not infer complete
neutralization from a
normal aPTT.

Do not assume reversal
eliminates the need for
continued monitoring.

The prototype identifies
the need for emergency
professional assessment.

---

# 10. Hemodialysis and Kidney Replacement Therapy

## 10.1 Hemodialysis pharmacokinetics

Knowledge ID: AC-ENOX-HD-PK-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-ENOXAPARIN-001

Source section:
12.3 Hemodialysis

The referenced label describes
a small hemodialysis study
in which anti-Xa exposure
was approximately twice
that of a control population
after a single intravenous dose.

This is a study-specific
pharmacokinetic observation.

It does not establish
a universal dialysis
dose adjustment factor.

---

## 10.2 Systemic versus circuit anticoagulation

Knowledge ID: AC-ENOX-HD-INDICATION-001

Evidence type: project_rule

Distinguish:

- Systemic VTE prophylaxis.
- Systemic VTE treatment.
- Acute coronary syndrome treatment.
- Extracorporeal circuit anticoagulation.

Dialysis circuit anticoagulation
has a different clinical purpose
from systemic maintenance
anticoagulation.

Do not apply circuit
anticoagulation regimens
to systemic VTE treatment.

---

## 10.3 Dialysis removal limitations

Knowledge ID: AC-ENOX-HD-REMOVE-001

Evidence type: project_rule

Do not assume that conventional
hemodialysis reliably removes
clinically significant
enoxaparin exposure.

Do not interpret dialysis
completion as proof of
anticoagulant reversal.

The referenced pharmacokinetic
study does not establish
a validated extracorporeal
removal protocol.

---

## 10.4 Kidney replacement therapy safeguards

Knowledge ID: AC-ENOX-KRT-VALIDATE-001

Evidence type: project_rule

Distinguish:

- Intermittent hemodialysis.
- Peritoneal dialysis.
- Continuous kidney replacement therapy.
- Prolonged intermittent therapy.

Record:

- Treatment modality.
- Session timing.
- Treatment interruptions.
- Residual renal function.
- Circuit anticoagulation.
- Systemic anticoagulation.

Do not assume identical
anticoagulant clearance
across treatment modalities.

Do not infer an exact
extracorporeal clearance
without adequate evidence.

---

## 10.5 Dialysis dosing evidence gap

Knowledge ID: AC-ENOX-HD-GAP-001

Evidence type: evidence_gap

A complete modality-specific
enoxaparin dosing and
monitoring protocol has not
been verified for this module.

Additional review is required
for:

- Systemic prophylaxis in dialysis.
- Systemic therapeutic anticoagulation.
- Dialysis circuit anticoagulation.
- Continuous kidney replacement therapy.
- Residual renal function.
- Anti-Xa interpretation.

Review status: PENDING

Retrieval eligible: false

Do not invent postdialysis
supplemental doses.

---

# 11. Dynamic Medication Monitoring

## 11.1 Temporal exposure reconstruction

Knowledge ID: AC-TEMPORAL-001

Evidence type: project_rule

Distinguish:

- Prescription time.
- Scheduled administration time.
- Actual administration time.
- Medication interruption time.
- Specimen collection time.
- Laboratory result availability time.
- Bleeding observation time.
- Thrombosis observation time.
- Assessment cutoff.

Use only information available
at the assessment cutoff.

Do not equate an active
prescription with confirmed
drug administration.

Do not assume drug effects
end immediately after the
last administration.

---

## 11.2 Event-triggered reassessment

Knowledge ID: AC-MONITOR-001

Evidence type: project_rule

Potential reassessment triggers:

- New or worsening AKI.
- Renal recovery.
- New oliguria.
- Dialysis initiation.
- Dialysis modality change.
- Enoxaparin initiation.
- Dose or interval modification.
- Change in anticoagulation indication.
- New Anti-Xa result.
- Falling hemoglobin.
- Falling platelet count.
- New bleeding findings.
- New thrombosis.
- New interacting medication.
- Planned invasive procedure.
- Reversal treatment.

Reassess medication safety
when relevant new information
becomes available.

Do not infer clinical stability
from absent follow-up data.

---

## 11.3 Renal recovery

Knowledge ID: AC-RECOVERY-001

Evidence type: project_rule

Reassess previously reduced
anticoagulant regimens during
renal recovery.

Evaluate:

- Serial renal function.
- Actual administered doses.
- Current anticoagulation indication.
- Bleeding risk.
- Thrombotic risk.
- Platelet trajectory.
- Hemoglobin trajectory.
- Available Anti-Xa findings.
- Kidney replacement therapy.

Do not automatically restore
the pre-AKI regimen.

Do not assume declining
creatinine immediately removes
previously accumulated
anticoagulant activity.

Consider both excessive
and insufficient anticoagulation.

---

## 11.4 Bleeding and thrombosis balance

Knowledge ID: AC-RISK-BALANCE-001

Evidence type: project_rule

Evaluate both:

- Excessive anticoagulation
  and bleeding risk.
- Insufficient anticoagulation
  and thrombotic risk.

Do not recommend automatic
anticoagulant interruption
solely because AKI is present.

Do not allow thrombosis
prevention considerations
to delay emergency assessment
of life-threatening bleeding.

Do not infer a universal
net clinical benefit score.

---

## 11.5 Medication risk classification

Knowledge ID: AC-RISK-001

Evidence type: project_rule

Distinguish:

- Potential accumulation.
- Suspected excessive exposure.
- Increased bleeding risk.
- Observed bleeding.
- Suspected anticoagulant-related
  adverse reaction.
- Suspected HIT.
- Confirmed adverse drug reaction.

These findings represent
different clinical states.

Do not assign confirmed
causality from temporal
association alone.

Do not create new numerical
risk weights or severity
thresholds within this module.

Apply the shared project
risk classification rubric.

---

# 12. Graph Representation and Governance

## 12.1 Candidate graph nodes

Knowledge ID: AC-GRAPH-NODES-001

Evidence type: project_rule

Candidate node types:

- Medication
- Medication administration
- Anticoagulation indication
- Anticoagulation intensity
- Renal function state
- Body weight observation
- Anti-Xa observation
- Platelet observation
- Hemoglobin observation
- Bleeding observation
- Thrombosis observation
- Heparin exposure history
- Kidney replacement therapy
- Invasive procedure
- Reversal medication
- Assessment time

Do not create patient-specific
observation nodes without
supporting data.

---

## 12.2 Candidate graph relationships

Knowledge ID: AC-GRAPH-EDGES-001

Evidence type: project_rule

Candidate relationship types:

- HAS_ANTICOAGULANT_ACTIVITY
- INHIBITS_FACTOR_XA_VIA_ANTITHROMBIN
- INHIBITS_FACTOR_IIA_VIA_ANTITHROMBIN
- HAS_RENAL_CLEARANCE_COMPONENT
- MAY_ACCUMULATE_DURING
- MAY_INCREASE_BLEEDING_RISK
- MAY_INCREASE_HIT_RISK
- MAY_INCREASE_THROMBOSIS_RISK
- REQUIRES_RENAL_DOSE_REVIEW
- REQUIRES_PLATELET_MONITORING
- MAY_REQUIRE_ANTIXA_ASSESSMENT
- PARTIALLY_REVERSED_BY
- REQUIRES_DYNAMIC_REASSESSMENT

General pharmacological
relationships are not
confirmed patient-specific
causal relationships.

Record provenance and
temporal context.

Do not assign numerical
edge weights without a
validated method.

The current prototype
does not execute a trained
graph neural network.

---

## 12.3 Evidence and retrieval governance

Knowledge ID: AC-RIGHTS-001

Evidence type: project_governance

Source identity review:
PARTIAL

Selected clinical content review:
PARTIAL

Selected adult renal dosing
table review:
COMPLETED

Exact SPL version review:
PENDING

Anti-Xa target range review:
PENDING

Complete 4Ts scoring review:
PENDING

Risk-stratified platelet
monitoring schedule review:
PENDING

Complete dialysis protocol review:
PENDING

Independent clinical review:
PENDING

Public repository permission review:
PENDING

AI retrieval permission review:
PENDING

Retrieval eligible: false

Separate candidate clinical
evidence from shared project
implementation rules.

Exclude from the clinical corpus:

- Project implementation rules.
- Mathematical definitions.
- Graph schemas.
- Benchmark governance.
- Synthetic patient records.
- Ground truth.
- Previous experimental outputs.
- Unverified clinical claims.
- Content without approved permissions.

Only individually reviewed
and permission-approved
clinical evidence units
may enter the active
retrieval corpus.

Apply identical shared
temporal, calculation and
validation logic across
experimental groups.

Do not give the RAG group
exclusive access to deterministic
calculation capabilities.

Do not label a claim as
VERIFIED_RETRIEVED unless
an approved retrieved source
supports that specific claim.

Preserve source jurisdiction,
product identity, version,
clinical scope and recommendation
strength.

Do not interpret source
accessibility as permission
for redistribution or
automated retrieval.

This document is intended
for research and educational use.

---

# End of Document
