# Neurological Medications:
# Dynamic Medication Safety in Acute Kidney Injury

## Document Metadata

- Module ID: KB-09
- Document ID: MEDSAFE-NEUROLOGICAL-001
- Document version: 1.0.0
- Source verification date: 2026-12-07
- Language: English
- Clinical review status: PENDING
- Permission review status: PENDING
- Retrieval eligibility: PENDING
- Research use only: true

### Clinical scope

Adult hospitalized and critically ill
patients with acute kidney injury,
evolving renal dysfunction or
renal recovery.

Covered medications:

- Gabapentin
- Morphine

Primary clinical topics:

- Renal medication safety
- Parent drug accumulation
- Metabolite accumulation
- Central nervous system toxicity
- Respiratory depression
- Renal dose assessment
- Hemodialysis
- Drug-drug interactions
- Dynamic medication reassessment

This document supports a research
prototype.

It is not a validated clinical decision
support system, individualized dosing
engine or emergency treatment protocol.

---

# 1. Evidence Sources

## 1.1 Source registration

Knowledge ID: NEU-SOURCE-001

Evidence type: source_metadata

### Gabapentin prescribing information

Proposed source ID:
DRUG-GABAPENTIN-001

Source type:
U.S. prescribing information

Product:
Gabapentin capsules

Formulation:
Immediate-release oral capsules

Packager:
Amici Pharma, Inc.

Marketing status:
ANDA

Label revision:
2026-05

DailyMed update date:
2026-05-19

Set ID:
1ea83c18-7107-41f4-8305-62725c1c45c8

URL:
https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1ea83c18-7107-41f4-8305-62725c1c45c8

Relevant sections:

- 1 Indications and Usage
- 2.3 Renal Impairment
- Table 1
- 2.4 Dosage in Elderly
- 2.5 Administration Information
- 5.4 Somnolence and Dizziness
- 5.6 Abrupt or Rapid Discontinuation
- 5.8 Respiratory Depression
- 6 Adverse Reactions
- 7.1 Opioids
- 8.6 Renal Impairment
- 10 Overdosage
- 12.1 Mechanism of Action
- 12.3 Pharmacokinetics

Source accessibility: VERIFIED
Label revision identity: VERIFIED
Selected renal dosing content: VERIFIED
Exact SPL version number: PENDING
Full content review: PENDING

### Morphine prescribing information

Proposed source ID:
DRUG-MORPHINE-001

Source type:
FDA prescribing information

Product:
Morphine Sulfate Injection

Route:
Intravenous or intramuscular,
according to the applicable
product-specific label.

NDA:
204223

Supplement:
028

FDA label file year:
2026

Displayed label revision:
2025-12

FDA Reference ID:
5716008

URL:
https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/204223s028lbl.pdf

Relevant sections:

- Boxed Warning
- 2 Dosage and Administration
- 4 Contraindications
- 5 Warnings and Precautions
- 7 Drug Interactions
- 8.6 Hepatic Impairment
- 8.7 Renal Impairment
- 10 Overdosage
- 12 Clinical Pharmacology

Source accessibility: VERIFIED
Selected renal impairment content: VERIFIED
Selected metabolite content: VERIFIED
Exact product-specific label mapping: PENDING
Full content review: PENDING

Do not assume the injection label
applies to oral, extended-release
or neuraxial morphine products.

### FDA gabapentinoid safety communication

Proposed source ID:
FDA-GABAPENTINOID-RESP-2019

Source type:
Regulatory drug safety communication

Publication date:
2019-12-19

Title:
Gabapentinoid serious breathing
problems safety communication.

URL:
https://www.fda.gov/safety/medical-product-safety-information/neurontin-gralise-horizant-gabapentin-and-lyrica-lyrica-cr-pregabalin-drug-safety-communication

Relevant topics:

- Respiratory depression
- Opioid coadministration
- CNS depressants
- Respiratory impairment
- Older adults

Source identity: VERIFIED
Selected safety content: VERIFIED

### Advanced kidney failure pain review

Proposed source ID:
CKD-PAIN-PHARM-2019

Title:
Clinical Pharmacology Considerations
in Pain Management in Patients
with Advanced Kidney Failure.

Publication year:
2019

Source type:
Peer-reviewed clinical review

PMCID:
PMC6556722

URL:
https://pmc.ncbi.nlm.nih.gov/articles/PMC6556722/

Relevant topics:

- Morphine metabolism
- M3G
- M6G
- Neuroexcitatory effects
- Metabolite accumulation
- Hemodialysis limitations

Source identity: VERIFIED
Selected metabolite content: VERIFIED
Full bibliographic reconciliation: PENDING

This source primarily concerns
advanced chronic kidney disease.

Do not treat every CKD-specific
recommendation as a validated
acute kidney injury protocol.

### Gabapentin-associated myoclonus

Proposed source ID:
GABAPENTIN-MYOCLONUS-2023

Title:
Gabapentin-Induced Myoclonus in a
Patient With Chronic Kidney Disease.

Publication year:
2023

Source type:
Case report

PMCID:
PMC10657337

URL:
https://pmc.ncbi.nlm.nih.gov/articles/PMC10657337/

Source identity: VERIFIED
Selected case report content: VERIFIED

Case reports support recognition
of possible adverse events.

They do not establish population
incidence or individual risk
probabilities.

### EXTRIP gabapentinoid recommendations

Proposed source ID:
EXTRIP-GABAPENTINOID-2022

Title:
Extracorporeal Treatment for Gabapentin
and Pregabalin Poisoning:
Systematic Review and Recommendations
From the EXTRIP Workgroup.

Source type:
Systematic review and expert
clinical recommendations

PMID:
34799138

Publication:
Online 2021; journal issue 2022.

URL:
https://pubmed.ncbi.nlm.nih.gov/34799138/

Official recommendation page:
https://www.extrip-workgroup.org/gabapentin-pregabalin

Source identity: VERIFIED
Selected recommendation review: COMPLETED
Full publication review: PENDING

The recommendations address poisoning
and severe toxicity rather than
routine renal maintenance dosing.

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

# 2. Shared Pharmacological Concepts

## 2.1 Drug classification

Knowledge ID: NEU-CLASS-001

Evidence type: clinical_evidence_candidate

Source IDs:

- DRUG-GABAPENTIN-001
- DRUG-MORPHINE-001

Gabapentin is a gabapentinoid
with anticonvulsant and analgesic
applications.

Morphine is an opioid agonist
used for pain management.

The two medications differ in
their pharmacological targets,
metabolism and elimination.

Both may contribute to central
nervous system depression.

---

## 2.2 Parent drug and metabolite distinction

Knowledge ID: NEU-PARENT-METAB-001

Evidence type: clinical_evidence_candidate

Source IDs:

- DRUG-GABAPENTIN-001
- DRUG-MORPHINE-001
- CKD-PAIN-PHARM-2019

Gabapentin exposure primarily
reflects the parent compound.

Morphine undergoes metabolism
to glucuronide metabolites,
including M3G and M6G.

Renal dysfunction may affect
parent drug exposure, metabolite
exposure or both.

---

## 2.3 Accumulation versus nephrotoxicity

Knowledge ID: NEU-ACCUM-DISTINCT-001

Evidence type: project_rule

Distinguish:

- Reduced drug elimination.
- Parent drug accumulation.
- Metabolite accumulation.
- Direct renal tissue injury.
- Hemodynamic renal effects.
- Suspected clinical toxicity.

A medication that accumulates
during AKI is not necessarily
directly nephrotoxic.

Do not infer that a medication
caused AKI solely because its
clearance depends on kidney function.

Do not count accumulation and
direct nephrotoxicity as identical
risk mechanisms.

---

# 3. Gabapentin

## 3.1 Indications

Knowledge ID: NEU-GAB-INDICATION-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-GABAPENTIN-001

Source section:
1 Indications and Usage

The referenced oral capsule label
includes adult postherpetic neuralgia
and adjunctive treatment of partial
onset seizures.

Other clinical applications may
be off-label.

Treatment indication influences
dose assessment and the consequences
of treatment interruption.

---

## 3.2 Mechanism of action

Knowledge ID: NEU-GAB-MOA-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-GABAPENTIN-001

Source section:
12.1

Gabapentin interacts with the
alpha-2-delta subunit of
voltage-activated calcium channels.

Its complete therapeutic mechanism
has not been established.

Structural similarity to GABA does
not establish direct GABA receptor
agonism.

---

## 3.3 Renal elimination

Knowledge ID: NEU-GAB-PK-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-GABAPENTIN-001

Source section:
12.3

Gabapentin undergoes negligible
human metabolism.

Renal excretion removes the
unchanged parent compound.

Reduced renal function decreases
gabapentin clearance.

The referenced pharmacokinetic
data support renal regimen review.

---

## 3.4 Oral bioavailability

Knowledge ID: NEU-GAB-BIOAVAIL-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-GABAPENTIN-001

Source section:
12.3 Oral Bioavailability

Gabapentin oral bioavailability
decreases as dose increases.

Systemic exposure is not
strictly proportional to the
administered oral dose.

---

## 3.5 Elimination half-life

Knowledge ID: NEU-GAB-HALFLIFE-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-GABAPENTIN-001

Source section:
12.3

General elimination half-life:
approximately 5-7 hours.

In the referenced single-dose
renal impairment study:

- CrCl above 60 mL/min:
  mean half-life approximately
  6.5 hours.

- CrCl below 30 mL/min:
  mean half-life approximately
  52 hours.

These are study-specific
pharmacokinetic observations.

---

## 3.6 Renal dosing reference

Knowledge ID: NEU-GAB-RENAL-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-GABAPENTIN-001

Source location:
Section 2.3, Table 1

The referenced immediate-release
oral capsule label provides
the following renal dosing ranges.

| CrCl (mL/min) | Total daily dose (mg) | Frequency |
|---|---|---|
| >=60 | 900-3600 | TID |
| >30 to 59 | 400-1400 | BID |
| >15 to 29 | 200-700 | QD |
| 15 | 100-300 | QD |

For CrCl below 15 mL/min,
the label describes proportional
reduction relative to the
15 mL/min regimen.

These are label reference ranges,
not patient-specific prescriptions.

Indication-specific requirements
and clinical tolerability remain
relevant.

---

## 3.7 Renal table applicability

Knowledge ID: NEU-GAB-RENAL-VALIDATE-001

Evidence type: project_rule

Before evaluating a regimen,
establish:

- Medication identity.
- Formulation.
- Treatment indication.
- Actual administered dose.
- Administration frequency.
- Total daily dose.
- Renal estimation method.
- Renal stability.
- Dialysis status.

Use CrCl in mL/min when comparing
against the referenced label table.

Do not silently substitute indexed
eGFR for CrCl.

Preserve the label's displayed
renal category boundaries.

The displayed categories do not
unambiguously cover every possible
fractional CrCl value or the
exact value of 30 mL/min.

Do not silently round or repair
these boundaries.

Request professional interpretation
when boundary uncertainty affects
the assessment.

Do not classify a regimen below
the reference range as inappropriate
without considering titration,
indication and tolerability.

---

## 3.8 Formulation safeguards

Knowledge ID: NEU-GAB-FORMULATION-001

Evidence type: project_rule

Distinguish:

- Immediate-release gabapentin.
- Extended-release gabapentin.
- Gabapentin enacarbil.

Do not transfer renal dosing
tables between formulations
or prodrug products without
an applicable source.

Do not assume equal milligram
doses establish equivalent
systemic exposure.

Do not recommend automatic
formulation substitution.

---

## 3.9 Gabapentin accumulation during AKI

Knowledge ID: NEU-GAB-AKI-001

Evidence type: project_rule

Evaluate the relationship between:

- Serial renal function.
- Actual gabapentin exposure.
- Duration of therapy.
- Changes in dose or interval.
- New neurological findings.
- Kidney replacement therapy.

A mathematically valid CrCl
estimate may be clinically
unreliable during evolving AKI.

Do not infer an exact gabapentin
concentration from CrCl alone.

Do not assume that previously
tolerated doses remain safe
after renal deterioration.

Apply KB-06 renal estimation
and temporal safeguards.

---

## 3.10 Central nervous system adverse effects

Knowledge ID: NEU-GAB-CNS-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-GABAPENTIN-001

Source sections:

- 5.4
- 6.1

Relevant adverse effects include
sedation, dizziness and impaired
coordination.

These effects may interfere
with neurological assessment
and functional safety.

---

## 3.11 Myoclonus

Knowledge ID: NEU-GAB-MYOCLONUS-001

Evidence type: clinical_evidence_candidate

Source ID:
GABAPENTIN-MYOCLONUS-2023

Evidence design:
Case report

Myoclonus has been described
during gabapentin treatment in
patients with impaired renal function.

This evidence supports consideration
of gabapentin-related toxicity
in the differential assessment.

It does not establish a universal
toxic concentration threshold.

---

## 3.12 Neurological assessment

Knowledge ID: NEU-GAB-NEURO-ASSESS-001

Evidence type: project_rule

Evaluate new neurological findings
in relation to:

- Gabapentin administration.
- Renal function trajectory.
- Concurrent CNS medications.
- Uremic encephalopathy.
- Sepsis-associated encephalopathy.
- Electrolyte abnormalities.
- Other neurological disorders.

Do not diagnose gabapentin
neurotoxicity from AKI alone.

Do not interpret every myoclonic
movement as an epileptic seizure.

Do not exclude drug toxicity
solely because a concentration
measurement is unavailable.

---

## 3.13 Respiratory depression

Knowledge ID: NEU-GAB-RESP-001

Evidence type: clinical_evidence_candidate

Source IDs:

- DRUG-GABAPENTIN-001
- FDA-GABAPENTINOID-RESP-2019

Source location:
Gabapentin Section 5.8

Serious respiratory depression
has been associated with gabapentin,
particularly with concurrent CNS
depressants or impaired respiratory
function.

Older adults may be more
susceptible to respiratory
adverse effects.

---

## 3.14 Treatment interruption

Knowledge ID: NEU-GAB-WITHDRAWAL-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-GABAPENTIN-001

Source sections:

- 2.5
- 5.6

Abrupt gabapentin withdrawal may
increase seizure risk and produce
withdrawal-related adverse effects.

Treatment interruption requires
consideration of the indication
and clinical circumstances.

---

## 3.15 Treatment interruption safeguards

Knowledge ID: NEU-GAB-HOLD-001

Evidence type: project_rule

Distinguish chronic seizure
management from pain treatment.

Evaluate the risks of continued
exposure and treatment interruption.

Do not generate an autonomous
discontinuation or tapering order.

Do not allow routine tapering
considerations to delay emergency
assessment of serious toxicity.

Request timely professional review.

---

# 4. Gabapentin and Hemodialysis

## 4.1 Dialysis removal

Knowledge ID: NEU-GAB-HD-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-GABAPENTIN-001

Source section:
12.3 Hemodialysis

Gabapentin is removable by
hemodialysis.

In a study involving 11 anuric
adults, the apparent half-life
was approximately:

- 132 hours on nondialysis days.
- 3.8 hours during dialysis.

These observations are specific
to the studied population and
dialysis conditions.

---

## 4.2 Post-hemodialysis supplementation

Knowledge ID: NEU-GAB-HD-DOSE-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-GABAPENTIN-001

Source location:
Section 2.3, Table 1

The referenced label lists
post-hemodialysis supplemental
dose options of:

- 125 mg
- 150 mg
- 200 mg
- 250 mg
- 350 mg

These correspond to the applicable
maintenance regimen columns
and a four-hour hemodialysis session.

The options are not interchangeable
or independently selectable.

---

## 4.3 Dialysis dosing safeguards

Knowledge ID: NEU-GAB-HD-VALIDATE-001

Evidence type: project_rule

Verify:

- Actual dialysis modality.
- Session start and completion.
- Session duration.
- Residual kidney function.
- Maintenance regimen.
- Previous supplemental doses.
- Current neurological status.

Do not automatically administer
a supplemental dose solely
because dialysis was scheduled.

Do not apply the four-hour
hemodialysis table directly to
other treatment durations or
dialysis modalities.

Do not assume a supplemental dose
is appropriate during suspected
gabapentin toxicity.

---

## 4.4 Severe poisoning and extracorporeal treatment

Knowledge ID: NEU-GAB-EXTRIP-001

Evidence type: clinical_evidence_candidate

Source ID:
EXTRIP-GABAPENTINOID-2022

Source location:
General Recommendations and
Indications for ECTR

EXTRIP advises against routinely
adding extracorporeal treatment
for severe gabapentinoid poisoning
with normal kidney function.

Recommendation strength: Weak
Evidence quality: Very low

For severe poisoning with impaired
kidney function, particularly
coma requiring mechanical
ventilation, EXTRIP supports
consideration of extracorporeal
treatment in addition to
standard care.

Recommendation strength: Weak
Evidence quality: Very low

These recommendations concern
severe poisoning rather than
routine AKI medication management.

---

## 4.5 Extracorporeal treatment safeguards

Knowledge ID: NEU-GAB-EXTRIP-VALIDATE-001

Evidence type: project_rule

Distinguish:

- Routine dialysis.
- Renal maintenance dosing.
- Suspected drug accumulation.
- Severe poisoning.
- Extracorporeal toxin removal.

Do not infer an indication
for dialysis from drug
dialyzability alone.

Do not autonomously initiate
or discontinue extracorporeal
treatment.

Escalate suspected severe
toxicity for urgent professional
assessment.

---

# 5. Morphine

## 5.1 Pharmacological classification

Knowledge ID: NEU-MOR-MOA-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-MORPHINE-001

Source section:
12 Clinical Pharmacology

Morphine is an opioid agonist.

Its pharmacological effects
include analgesia and
respiratory depression.

Opioid exposure and patient
susceptibility influence the
balance between therapeutic
effects and adverse effects.

---

## 5.2 Product and route identification

Knowledge ID: NEU-MOR-FORMULATION-001

Evidence type: project_rule

Distinguish:

- Intravenous morphine.
- Intramuscular morphine.
- Immediate-release oral morphine.
- Extended-release oral morphine.
- Neuraxial morphine.

Identify the product concentration,
dose unit, route and formulation.

Do not assume identical
bioavailability across routes.

Do not apply systemic injection
instructions to neuraxial products.

Do not confuse morphine sulfate
mass with morphine base mass.

Do not perform autonomous
opioid conversion or rotation.

---

## 5.3 Morphine metabolism

Knowledge ID: NEU-MOR-METAB-001

Evidence type: clinical_evidence_candidate

Source IDs:

- DRUG-MORPHINE-001
- CKD-PAIN-PHARM-2019

Morphine undergoes glucuronidation
to metabolites including:

- Morphine-3-glucuronide.
- Morphine-6-glucuronide.

The metabolites differ in their
pharmacological properties.

Kidney dysfunction may increase
their systemic exposure.

---

## 5.4 Morphine-3-glucuronide

Knowledge ID: NEU-MOR-M3G-001

Evidence type: clinical_evidence_candidate

Source ID:
CKD-PAIN-PHARM-2019

Source location:
Morphine pharmacology discussion

M3G lacks conventional opioid
analgesic activity.

It may contribute to
neuroexcitatory manifestations,
including myoclonus, allodynia
and seizures.

The clinical relationship
between metabolite concentration
and individual symptoms remains
variable.

---

## 5.5 Morphine-6-glucuronide

Knowledge ID: NEU-MOR-M6G-001

Evidence type: clinical_evidence_candidate

Source ID:
CKD-PAIN-PHARM-2019

Source location:
Morphine pharmacology discussion

M6G is a pharmacologically
active opioid metabolite.

Accumulation may contribute to
prolonged opioid effects.

Its central nervous system
distribution and redistribution
are relevant to delayed toxicity.

---

## 5.6 Renal impairment pharmacokinetics

Knowledge ID: NEU-MOR-RENAL-PK-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-MORPHINE-001

Source section:
12.3 Renal Impairment

Renal failure can alter
morphine pharmacokinetics.

Parent drug clearance may
decrease and systemic exposure
may increase.

M3G and M6G concentrations
may also increase substantially.

Evidence in severe renal
impairment remains limited.

---

## 5.7 Renal dosing principles

Knowledge ID: NEU-MOR-RENAL-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-MORPHINE-001

Source section:
8.7 Renal Impairment

The referenced injection label
supports a reduced initial
dose and cautious titration
in renal failure.

Relevant monitoring includes:

- Sedation.
- Respiratory depression.
- Hypotension.

---

## 5.8 Numerical renal dosing evidence gap

Knowledge ID: NEU-MOR-RENAL-GAP-001

Evidence type: evidence_gap

Source ID:
DRUG-MORPHINE-001

A complete universal CrCl-based
percentage reduction table
has not been established
for this module.

Additional review is required
for:

- Product-specific recommendations.
- Route-specific dosing.
- AKI-specific clinical guidance.
- Alternative opioid selection.
- Dialysis-specific management.
- Opioid conversion methods.

Review status: PENDING

Retrieval eligible: false

Do not invent a universal
morphine dose reduction percentage.

---

## 5.9 Morphine accumulation safeguards

Knowledge ID: NEU-MOR-AKI-001

Evidence type: project_rule

Evaluate parent drug and
metabolite accumulation separately.

Do not infer low renal risk
solely because the parent
drug undergoes hepatic metabolism.

Consider:

- Renal function trajectory.
- Hepatic function.
- Actual administered doses.
- Route of administration.
- Previous opioid exposure.
- Concurrent CNS depressants.
- Neurological findings.
- Respiratory status.

Do not estimate M3G or M6G
concentrations without a
validated method.

---

## 5.10 Opioid neurotoxicity

Knowledge ID: NEU-MOR-NEURO-001

Evidence type: clinical_evidence_candidate

Source ID:
CKD-PAIN-PHARM-2019

Morphine-related toxicity
may include cognitive changes
and neuroexcitatory findings.

Metabolite accumulation may
contribute to these effects
in advanced kidney dysfunction.

---

## 5.11 Neurological differential assessment

Knowledge ID: NEU-MOR-NEURO-ASSESS-001

Evidence type: project_rule

Distinguish:

- Expected therapeutic sedation.
- Excessive sedation.
- Delirium.
- Myoclonus.
- Suspected opioid neurotoxicity.
- Alternative neurological causes.

Consider uremia, sepsis,
metabolic disturbances and
other CNS medications.

Do not attribute every
neurological finding to M3G.

Do not attribute every
respiratory finding to M6G.

Do not infer confirmed
metabolite toxicity without
supporting evidence.

---

## 5.12 Respiratory depression

Knowledge ID: NEU-MOR-RESP-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-MORPHINE-001

Source locations:

- Boxed Warning
- Warnings and Precautions
- Overdosage

Morphine may cause severe
or fatal respiratory depression.

Risk assessment is particularly
important during treatment
initiation, dose escalation
and concurrent CNS depressant
exposure.

---

## 5.13 Hypotension and shock

Knowledge ID: NEU-MOR-BP-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-MORPHINE-001

Source section:
Warnings and Precautions

Morphine can cause clinically
significant hypotension.

The referenced injection label
advises avoiding use in
circulatory shock.

Blood pressure and circulatory
status are relevant to
opioid safety assessment.

---

## 5.14 Opioid dependence and interruption

Knowledge ID: NEU-MOR-WITHDRAWAL-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-MORPHINE-001

Source section:
Dosage and Administration

Abrupt interruption in a
physically dependent patient
may cause withdrawal and
inadequate pain control.

The ongoing need for opioid
therapy requires reassessment.

---

## 5.15 Opioid treatment safeguards

Knowledge ID: NEU-MOR-HOLD-001

Evidence type: project_rule

Evaluate analgesic benefit,
adverse effects and treatment
interruption risk.

Distinguish:

- Opioid-naive patient.
- Opioid-tolerant patient.
- Physical dependence.
- Uncertain opioid history.

Do not infer tolerance from
a single previous dose.

Do not generate autonomous
opioid discontinuation,
conversion or replacement orders.

Suspected life-threatening
toxicity requires immediate
clinical escalation regardless
of routine tapering considerations.

---

# 6. Morphine and Hemodialysis

## 6.1 Metabolite removal

Knowledge ID: NEU-MOR-HD-001

Evidence type: clinical_evidence_candidate

Source ID:
CKD-PAIN-PHARM-2019

Hemodialysis can remove
circulating M6G.

However, slow redistribution
from the central nervous system
may limit the immediate
resolution of opioid effects.

Plasma removal and clinical
recovery are not equivalent.

---

## 6.2 Persistent toxicity assessment

Knowledge ID: NEU-MOR-HD-ASSESS-001

Evidence type: project_rule

Continue to evaluate clinical
status after dialysis.

Do not infer complete resolution
of opioid toxicity solely from:

- Completion of dialysis.
- Improved serum creatinine.
- Reduced plasma drug concentration.
- Temporary improvement in alertness.

Consider persistent metabolite
effects and concurrent medications.

Do not assume that dialysis
replaces emergency respiratory
support or opioid toxicity
management.

---

## 6.3 Dialysis dosing evidence gap

Knowledge ID: NEU-MOR-HD-GAP-001

Evidence type: evidence_gap

A complete product-specific
morphine dialysis maintenance
and supplementation protocol
has not been verified.

Review status: PENDING

Retrieval eligible: false

Do not transfer gabapentin
post-hemodialysis supplementation
rules to morphine.

Do not infer equivalent clearance
across dialysis modalities.

---

# 7. Combined CNS and Respiratory Risks

## 7.1 Gabapentin-opioid interaction

Knowledge ID: NEU-DDI-OPIOID-001

Evidence type: clinical_evidence_candidate

Source IDs:

- DRUG-GABAPENTIN-001
- FDA-GABAPENTINOID-RESP-2019

Source location:
Gabapentin Sections 5.8 and 7.1

Concurrent gabapentin and
opioid exposure is associated
with increased concern for
sedation and respiratory depression.

Serious outcomes have been
reported.

---

## 7.2 Pharmacokinetic interaction

Knowledge ID: NEU-DDI-PK-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-GABAPENTIN-001

Source sections:

- 7.1
- 12.3

Morphine coadministration may
increase gabapentin exposure.

This pharmacokinetic interaction
is distinct from combined
central nervous system effects.

---

## 7.3 Pharmacodynamic interaction

Knowledge ID: NEU-DDI-PD-001

Evidence type: clinical_evidence_candidate

Source ID:
FDA-GABAPENTINOID-RESP-2019

Gabapentinoids combined with
opioids or other CNS depressants
may increase respiratory risk.

Underlying respiratory impairment
can increase susceptibility.

---

## 7.4 Combined exposure safeguards

Knowledge ID: NEU-DDI-ASSESS-001

Evidence type: project_rule

Evaluate actual and clinically
relevant overlapping exposure.

Consider:

- Opioids.
- Gabapentinoids.
- Benzodiazepines.
- Sedative medications.
- Other verified CNS depressants.

Distinguish pharmacokinetic
and pharmacodynamic interactions.

Do not infer that every
coadministration is formally
contraindicated.

Do not assume interaction
risks are numerically additive
or multiplicative.

Do not invent an individual
respiratory depression probability.

---

## 7.5 Respiratory susceptibility

Knowledge ID: NEU-RESP-RISK-001

Evidence type: clinical_evidence_candidate

Source IDs:

- FDA-GABAPENTINOID-RESP-2019
- DRUG-MORPHINE-001

Relevant susceptibility factors
include respiratory disease,
advanced age and concurrent
respiratory depressant exposure.

Clinical monitoring is important
when these risk factors coexist.

---

## 7.6 Respiratory assessment

Knowledge ID: NEU-RESP-ASSESS-001

Evidence type: project_rule

Evaluate available:

- Respiratory rate.
- Respiratory pattern.
- Oxygen saturation.
- Oxygen supplementation.
- Level of consciousness.
- Sedation assessment.
- Carbon dioxide measurements.
- Ventilatory support.

Do not infer normal ventilation
from oxygen saturation alone.

Supplemental oxygen may obscure
recognition of hypoventilation
when oxygen saturation is
interpreted in isolation.

Do not fabricate respiratory
or blood gas measurements.

Do not infer clinical stability
from missing monitoring data.

---

## 7.7 Emergency warning recognition

Knowledge ID: NEU-RESP-URGENT-001

Evidence type: project_rule

Potential urgent findings include:

- Markedly reduced responsiveness.
- Severe respiratory slowing.
- Shallow or difficult breathing.
- Apnea.
- Cyanosis.
- Rapid neurological deterioration.

Escalate serious suspected
respiratory or neurological
toxicity immediately.

Do not delay escalation while
waiting for drug concentrations
or complete renal calculations.

The prototype does not execute
emergency treatment orders.

---

## 7.8 Opioid reversal assessment

Knowledge ID: NEU-MOR-REVERSAL-001

Evidence type: project_rule

Suspected opioid-related
respiratory depression requires
urgent clinical assessment
and appropriate emergency care.

Recognize that opioid reversal
may not address non-opioid
contributors to respiratory
depression.

Do not assume transient
improvement establishes
permanent resolution.

Persistent or recurrent toxicity
requires continued assessment.

Do not generate autonomous
naloxone dosing, ventilation
or resuscitation orders.

---

# 8. Dynamic Medication Monitoring

## 8.1 Temporal exposure reconstruction

Knowledge ID: NEU-TEMPORAL-001

Evidence type: project_rule

Distinguish:

- Prescription time.
- Scheduled administration time.
- Actual administration time.
- Medication interruption time.
- Clinical observation time.
- Laboratory result availability time.

Include relevant previous
administrations when assessing
potential accumulation.

Do not equate an active
prescription with confirmed
administration.

Do not assume drug exposure
ends immediately after the
last administration.

Use only information available
at the assessment cutoff.

---

## 8.2 Exposure and dose assessment

Knowledge ID: NEU-DOSE-ASSESS-001

Evidence type: project_rule

Distinguish:

- Prescribed total daily dose.
- Actual administered daily dose.
- Scheduled medication.
- As-needed medication.
- One-time administration.
- Continuous administration.

Use compatible dose units.

Do not calculate actual exposure
from an as-needed prescription
without administration records.

Do not infer an exact serum
concentration from administered
dose alone.

---

## 8.3 Event-triggered reassessment

Knowledge ID: NEU-MONITOR-001

Evidence type: project_rule

Potential reassessment triggers:

- New or worsening AKI.
- Renal recovery.
- New oliguria.
- New dialysis treatment.
- Dialysis interruption.
- Medication initiation.
- Dose escalation.
- Medication interruption.
- New CNS depressant exposure.
- New sedation or confusion.
- Myoclonus.
- Respiratory deterioration.
- Hemodynamic instability.

Reassess medication safety when
clinically relevant information
becomes available.

Do not impose a universal
monitoring interval without
an applicable clinical protocol.

---

## 8.4 Renal recovery

Knowledge ID: NEU-RECOVERY-001

Evidence type: project_rule

Reassess previously modified
regimens during renal recovery.

Evaluate:

- Serial renal function.
- Actual medication exposure.
- Current neurological status.
- Current respiratory status.
- Treatment indication.
- Pain or seizure control.
- Kidney replacement therapy.

Do not assume declining
creatinine immediately eliminates
previously accumulated drugs
or metabolites.

Do not automatically restore
the pre-AKI regimen.

---

## 8.5 Concentration monitoring limitations

Knowledge ID: NEU-TDM-001

Evidence type: project_rule

No universal validated
gabapentin or morphine toxicity
concentration threshold has
been established for this module.

Distinguish:

- Measured parent drug concentration.
- Measured metabolite concentration.
- Estimated concentration.
- Unavailable concentration.

Do not invent concentration values.

Do not apply vancomycin or
aminoglycoside TDM targets
to these medications.

Do not delay urgent assessment
of clinical toxicity solely
because concentration data
are unavailable.

---

## 8.6 Medication risk classification

Knowledge ID: NEU-RISK-001

Evidence type: project_rule

Distinguish:

- Potential accumulation.
- Suspected excessive exposure.
- Observed adverse findings.
- Suspected drug-related toxicity.
- Confirmed adverse drug reaction.

These are separate findings.

Do not assign confirmed
causality from temporal
association alone.

Do not create new numerical
risk weights or severity
thresholds within this module.

Apply the shared project
risk classification rubric.

---

# 9. Graph Representation and Governance

## 9.1 Candidate graph nodes

Knowledge ID: NEU-GRAPH-NODES-001

Evidence type: project_rule

Candidate node types:

- Medication
- Medication formulation
- Medication administration
- Parent drug
- Drug metabolite
- Renal function state
- Hepatic function state
- Neurological observation
- Respiratory observation
- Hemodynamic observation
- Kidney replacement therapy
- Treatment indication
- Assessment time

M3G and M6G may be represented
as distinct metabolite nodes.

Do not create patient-specific
measured metabolite nodes
without actual observations.

---

## 9.2 Candidate graph relationships

Knowledge ID: NEU-GRAPH-EDGES-001

Evidence type: project_rule

Candidate relationship types:

- RENALLY_ELIMINATED
- HEPATICALLY_METABOLIZED
- METABOLIZED_TO
- MAY_ACCUMULATE_DURING
- MAY_INCREASE_CNS_DEPRESSION
- MAY_INCREASE_RESPIRATORY_RISK
- MAY_CONTRIBUTE_TO_MYOCLONUS
- MAY_INCREASE_DRUG_EXPOSURE
- REMOVABLE_BY_HEMODIALYSIS
- REQUIRES_RENAL_DOSE_REVIEW
- REQUIRES_DYNAMIC_REASSESSMENT

General pharmacological edges
are not confirmed patient-specific
causal relationships.

Record supporting evidence,
temporal context and provenance.

Do not assign learned edge
weights without a trained
and evaluated model.

The current prototype does
not execute a trained
graph neural network.

---

## 9.3 Evidence and retrieval governance

Knowledge ID: NEU-RIGHTS-001

Evidence type: project_governance

Source identity review: PARTIAL

Selected clinical content review:
PARTIAL

Gabapentin renal table review:
COMPLETED

Gabapentin table boundary
interpretation:
PENDING

Morphine product-specific
label mapping:
PENDING

Morphine numerical renal
dosing reference:
PENDING

Dialysis protocol review:
PARTIAL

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

Only individually reviewed and
permission-approved evidence units
may enter the active retrieval
corpus.

Apply identical shared temporal,
calculation and validation logic
across experimental groups.

Do not give the RAG group
exclusive access to deterministic
calculation capabilities.

Do not label a claim as
VERIFIED_RETRIEVED unless an
approved retrieved source
supports that specific claim.

Do not interpret source accessibility
as permission for redistribution
or automated retrieval.

This document is intended for
research and educational use only.

---

# End of Document
