# Beta-lactam Antibiotics:
# Dynamic Medication Safety in Acute Kidney Injury

## Document Metadata

- Module ID: KB-08
- Document ID: MEDSAFE-BETA-LACTAM-001
- Document version: 1.0.0
- Source verification date: 2026-12-07
- Language: English
- Clinical review status: PENDING
- Permission review status: PENDING
- Retrieval eligibility: PENDING
- Research use only: true

### Clinical scope

Adult hospitalized and critically ill patients
with acute kidney injury, evolving renal
dysfunction or renal recovery.

Covered medications:

- Cefepime
- Ceftriaxone
- Ampicillin

Primary clinical topics:

- Renal medication safety
- Drug accumulation
- Neurotoxicity
- Antimicrobial PK/PD
- Renal dose assessment
- Therapeutic drug monitoring
- Critical illness
- Dynamic medication reassessment

This document supports a research prototype.

It is not a validated clinical decision
support system, prescribing protocol,
or individualized dosing engine.

---

# 1. Evidence Sources

## 1.1 Source registration

Knowledge ID: BL-SOURCE-001

Evidence type: source_metadata

### Cefepime prescribing information

Proposed source ID:
DRUG-CEFEPIME-001

Source type:
U.S. prescribing information

Product:
Cefepime for Injection

Formulation:
Powder for parenteral administration

Official repository:
DailyMed, U.S. National Library of Medicine

Set ID:
c654ef2e-1067-4026-8931-6a0dc2a17ad1

URL:
https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=c654ef2e-1067-4026-8931-6a0dc2a17ad1

Relevant sections:

- Indications and Usage
- 2.1 Adult Dosage
- 2.3 Renal Impairment
- Table 2
- 5.2 Neurotoxicity
- 8.6 Renal Impairment
- 10 Overdosage
- 12.3 Pharmacokinetics

Source accessibility: VERIFIED
Selected renal dosing content: VERIFIED
Exact SPL version: PENDING
Full content review: PENDING

### Ceftriaxone prescribing information

Proposed source ID:
DRUG-CEFTRIAXONE-001

Product:
Ceftriaxone for Injection, USP

Set ID:
790279d4-2456-4091-abec-960b78885432

URL:
https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=790279d4-2456-4091-abec-960b78885432

Relevant sections:

- Clinical Pharmacology
- Contraindications
- Warnings
- Precautions
- Patients with Renal or Hepatic Impairment
- Gallbladder Pseudolithiasis
- Urinary Tract Precipitation
- Dosage and Administration

Source accessibility: VERIFIED
Selected renal safety content: VERIFIED
Exact SPL version: PENDING
Full content review: PENDING

### Supplementary ceftriaxone label

Proposed source ID:
DRUG-CEFTRIAXONE-002

Set ID:
4c5c2d3f-5038-41a1-a2fe-4dcd048dbac1

URL:
https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4c5c2d3f-5038-41a1-a2fe-4dcd048dbac1

Relevant section:
Neurological Adverse Reactions

Source accessibility: VERIFIED
Selected neurological warning: VERIFIED
Exact formulation and SPL version: PENDING

Do not merge separate product labels
into one unidentified source record.

### Ampicillin prescribing information

Proposed source ID:
DRUG-AMPICILLIN-001

Product:
Ampicillin for Injection, USP

Set ID:
38ec7b7a-9caf-45f2-88a1-0f78f089a1e4

URL:
https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=38ec7b7a-9caf-45f2-88a1-0f78f089a1e4&type=display

Relevant sections:

- Clinical Pharmacology
- Contraindications
- Warnings
- Adverse Reactions
- Overdosage
- Dosage and Administration
- Directions for Use

Source accessibility: VERIFIED
Selected seizure and dialysis content: VERIFIED
Exact SPL version: PENDING
Full content review: PENDING

### Critical care antimicrobial TDM

Proposed source ID:
ICU-ANTIMICROBIAL-TDM-2020

Abdul-Aziz MH, et al.

Antimicrobial therapeutic drug monitoring
in critically ill adult patients:
a Position Paper.

Intensive Care Medicine.
2020;46:1127-1153.

DOI:
10.1007/s00134-020-06050-1

PMID:
32383061

PMCID:
PMC7223855

URL:
https://pmc.ncbi.nlm.nih.gov/articles/PMC7223855/

Relevant sections:

- Beta-lactams
- Pharmacokinetics
- Pharmacodynamics
- Dosing in critically ill patients
- Therapeutic drug monitoring

Source identity: VERIFIED
Selected PK/PD content: VERIFIED

### Surviving Sepsis Campaign 2026

Source ID:
SSC-SEPSIS-2026

Prescott HC, et al.

Surviving Sepsis Campaign:
International Guidelines for Management
of Sepsis and Septic Shock 2026.

DOI:
10.1097/CCM.0000000000007075

URL:
https://www.sccm.org/clinical-resources/guidelines/guidelines/surviving-sepsis-campaign-international-guidelines-for-management-of-sepsis-and-septic-shock-2026

Relevant recommendations:

- Antimicrobial initiation
- Prolonged beta-lactam infusion
- Antimicrobial TDM
- Antimicrobial de-escalation

Source identity: VERIFIED
Selected recommendation review: COMPLETED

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

All source permission statuses: PENDING

Retrieval eligible: false

---

# 2. Beta-lactam Pharmacology

## 2.1 Drug classification

Knowledge ID: BL-CLASS-001

Evidence type: clinical_evidence_candidate

Source IDs:

- DRUG-CEFEPIME-001
- DRUG-CEFTRIAXONE-001
- DRUG-AMPICILLIN-001

Cefepime is a fourth-generation
cephalosporin.

Ceftriaxone is a third-generation
cephalosporin.

Ampicillin is an aminopenicillin.

All three medications are beta-lactam
antibacterial agents.

Their antimicrobial spectra,
elimination pathways and renal
dosing requirements differ.

---

## 2.2 Mechanism of action

Knowledge ID: BL-MOA-001

Evidence type: clinical_evidence_candidate

Source IDs:

- DRUG-CEFEPIME-001
- DRUG-CEFTRIAXONE-001
- DRUG-AMPICILLIN-001

Source section:
Microbiology or Clinical Pharmacology

Beta-lactam antibacterial activity
involves inhibition of bacterial
cell wall synthesis.

Clinical activity depends on
organism susceptibility, adequate
drug exposure and infection context.

Class membership alone does not
establish equivalent antibacterial
coverage.

---

## 2.3 Time-dependent antibacterial activity

Knowledge ID: BL-PD-001

Evidence type: clinical_evidence_candidate

Source ID:
ICU-ANTIMICROBIAL-TDM-2020

Source section:
Beta-lactam pharmacodynamics

An important beta-lactam PK/PD index
is the duration of unbound drug
exposure above the organism MIC.

Adequate exposure depends on the
concentration-time profile rather
than peak concentration alone.

---

## 2.4 PK/PD metric definition

Knowledge ID: BL-FTMIC-001

Evidence type: calculation_definition

The percentage of a dosing interval
during which unbound drug concentration
exceeds the MIC is represented by:

fT_above_MIC_percent =
100 * time_above_MIC / dosing_interval

The time values must use compatible
units.

A valid result ranges from 0 to 100.

The calculation requires an appropriate
concentration-time profile.

A single concentration does not
generally establish the complete
concentration-time profile.

This definition is not an implemented
or validated pharmacokinetic model.

---

## 2.5 Critical care exposure targets

Knowledge ID: BL-PD-TARGET-001

Evidence type: clinical_evidence_candidate

Source ID:
ICU-ANTIMICROBIAL-TDM-2020

Source section:
Beta-lactam pharmacodynamics

Prolonged exposure above MIC,
including a proposed target of
100 percent fT above MIC, has been
discussed for critically ill adults.

The appropriate target depends on
the drug, organism, infection site,
patient characteristics and
monitoring method.

This is not a universal regulatory
target for every beta-lactam regimen.

---

## 2.6 PK/PD calculation safeguards

Knowledge ID: BL-PD-VALIDATE-001

Evidence type: project_rule

Do not fabricate MIC values.

Distinguish:

- Measured organism-specific MIC.
- Susceptibility breakpoint.
- Assumed reference MIC.
- Unknown MIC.

Do not treat a susceptibility
breakpoint as a measured MIC.

Do not substitute total concentration
for unbound concentration without
a justified method.

Do not calculate a definitive
fT above MIC percentage from an
insufficient concentration dataset.

Do not assume that target attainment
guarantees clinical cure.

---

# 3. Critical Illness and AKI

## 3.1 Altered pharmacokinetics

Knowledge ID: BL-ICU-PK-001

Evidence type: clinical_evidence_candidate

Source ID:
ICU-ANTIMICROBIAL-TDM-2020

Critical illness may alter:

- Volume of distribution.
- Renal drug clearance.
- Protein binding.
- Extracorporeal drug clearance.

Both insufficient and excessive
antimicrobial exposure may occur.

---

## 3.2 AKI accumulation risk

Knowledge ID: BL-AKI-ACCUM-001

Evidence type: clinical_evidence_candidate

Source IDs:

- DRUG-CEFEPIME-001
- ICU-ANTIMICROBIAL-TDM-2020
- CJASN-AKI-MEDICATION-2023

Reduced renal clearance can increase
exposure to renally eliminated
antibacterial medications.

The extent of accumulation depends on
drug-specific elimination, administered
doses and changes in renal function.

Accumulation risk is not equivalent
to confirmed drug toxicity.

---

## 3.3 Non-steady-state renal assessment

Knowledge ID: BL-AKI-ESTIMATE-001

Evidence type: project_rule

Apply the shared renal estimation
safeguards in KB-06.

During evolving AKI:

- Identify creatinine measurement time.
- Evaluate serial renal function.
- Flag non-steady-state limitations.
- Preserve the original renal metric.
- Avoid definitive clearance claims.

Do not treat an isolated creatinine
measurement as a complete description
of current drug elimination.

Do not use future renal observations.

---

## 3.4 Augmented renal clearance

Knowledge ID: BL-ARC-001

Evidence type: clinical_evidence_candidate

Source ID:
ICU-ANTIMICROBIAL-TDM-2020

Some critically ill patients have
increased renal elimination of
antimicrobial medications.

Augmented renal clearance may increase
the risk of inadequate drug exposure.

A normal serum creatinine concentration
does not independently establish
adequate antimicrobial exposure.

---

## 3.5 Renal recovery

Knowledge ID: BL-RECOVERY-001

Evidence type: project_rule

Reassess previously modified
antimicrobial regimens when renal
function improves.

Evaluate:

- Serial creatinine.
- Urine output.
- Actual administration history.
- Available drug concentrations.
- Current infection severity.
- Current treatment indication.

Do not automatically restore
the pre-AKI regimen.

Do not infer complete recovery
from a single declining creatinine.

Consider the risk of inadequate
antimicrobial exposure.

---

# 4. Cefepime

## 4.1 Renal elimination

Knowledge ID: BL-FEP-PK-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFEPIME-001

Source sections:

- 2.3
- 8.6
- 12.3

Cefepime elimination is strongly
dependent on renal function.

Impaired renal elimination may
increase systemic exposure.

Renal function assessment is
important during treatment.

---

## 4.2 Renal adjustment threshold

Knowledge ID: BL-FEP-RENAL-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFEPIME-001

Source section:
2.3 Dosage Adjustments in Patients
with Renal Impairment

The referenced adult prescribing
information requires renal regimen
adjustment at creatinine clearance
of 60 mL/min or lower.

The renal metric is CrCl in mL/min.

Do not reinterpret the threshold
as indexed eGFR without justification.

---

## 4.3 Adult maintenance dosing reference

Knowledge ID: BL-FEP-DOSE-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFEPIME-001

Source location:
Section 2.3, Table 2

The following table summarizes the
referenced label's adult maintenance
regimen categories.

It is a source reference table,
not an individualized prescription.

| CrCl (mL/min) | Baseline 500 mg q12h | Baseline 1 g q12h | Baseline 2 g q12h | Baseline 2 g q8h |
|---|---|---|---|---|
| >60 | 500 mg q12h | 1 g q12h | 2 g q12h | 2 g q8h |
| 30-60 | 500 mg q24h | 1 g q24h | 2 g q24h | 2 g q12h |
| 11-29 | 500 mg q24h | 500 mg q24h | 1 g q24h | 2 g q24h |
| <11 | 250 mg q24h | 250 mg q24h | 500 mg q24h | 1 g q24h |

The baseline regimen must first
be established using the relevant
infection indication and label.

The table does not define a single
regimen for every infection.

Dialysis-specific regimens are
considered separately.

---

## 4.4 Renal table applicability

Knowledge ID: BL-FEP-DOSE-VALIDATE-001

Evidence type: project_rule

Before comparing an administered
regimen with the reference table,
establish:

- Drug formulation.
- Infection indication.
- Baseline regimen.
- Actual dose.
- Actual dosing interval.
- Renal estimation method.
- Renal stability.
- Kidney replacement therapy status.

Do not assume the highest baseline
regimen applies to every infection.

Do not round CrCl silently to resolve
a dosing boundary.

If a fractional value falls between
the displayed integer categories,
report the boundary uncertainty.

Do not automatically prescribe a
replacement regimen.

---

## 4.5 Initial versus maintenance exposure

Knowledge ID: BL-FEP-INITIAL-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFEPIME-001

Source section:
2.3

The label generally preserves the
initial cefepime dose in renal
impairment, with a separate approach
for hemodialysis patients.

Subsequent maintenance exposure
requires renal assessment.

Initial treatment and repeated
maintenance doses are distinct
clinical decisions.

---

## 4.6 Neurotoxicity warning

Knowledge ID: BL-FEP-NEURO-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFEPIME-001

Source sections:

- 5.2 Neurotoxicity
- 10 Overdosage

Potential neurological toxicity
includes:

- Encephalopathy.
- Altered consciousness.
- Confusion.
- Myoclonus.
- Seizures.
- Nonconvulsive status epilepticus.

Renal impairment and excessive
drug exposure are important
safety concerns.

---

## 4.7 Neurotoxicity assessment

Knowledge ID: BL-FEP-NEURO-ASSESS-001

Evidence type: project_rule

Evaluate neurological findings
in relation to:

- Cefepime exposure.
- Renal function trajectory.
- Actual administration times.
- Other neurological medications.
- Sepsis-associated encephalopathy.
- Metabolic abnormalities.
- Other plausible causes.

Do not diagnose cefepime
neurotoxicity from AKI alone.

Do not exclude toxicity solely
because a regimen appears
appropriately adjusted.

Suspected serious neurotoxicity
requires urgent professional review.

Do not delay escalation solely
because drug concentrations
are unavailable.

---

## 4.8 Neurotoxicity response

Knowledge ID: BL-FEP-NEURO-ACTION-001

Evidence type: project_rule

New severe neurological symptoms
during cefepime treatment require
prompt clinical assessment.

Consult the applicable prescribing
information for discontinuation
and supportive management warnings.

The prototype may identify the need
for urgent medication review.

It must not autonomously execute
medication discontinuation, seizure
treatment or dialysis orders.

---

## 4.9 Cefepime and dialysis

Knowledge ID: BL-FEP-KRT-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFEPIME-001

Source sections:

- 2.3
- 10 Overdosage

Hemodialysis can remove cefepime.

The referenced label contains
separate maintenance schedules
for intermittent hemodialysis
and continuous ambulatory
peritoneal dialysis.

Hemodialysis-day administration
timing is relevant to exposure.

These schedules are not automatically
applicable to continuous kidney
replacement therapy.

---

# 5. Ceftriaxone

## 5.1 Elimination pathways

Knowledge ID: BL-CRO-PK-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFTRIAXONE-001

Source section:
Clinical Pharmacology

Ceftriaxone undergoes both renal
and biliary elimination.

Its renal dosing requirements
differ from those of predominantly
renally eliminated cephalosporins.

---

## 5.2 Renal impairment

Knowledge ID: BL-CRO-RENAL-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFTRIAXONE-001

Source section:
Patients with Renal or Hepatic Impairment

The referenced label generally does
not require routine adjustment for
isolated renal impairment when
usual ceftriaxone doses are used.

This statement does not establish
universal safety during severe AKI.

Clinical context and concurrent
hepatic dysfunction remain relevant.

---

## 5.3 Combined renal and hepatic impairment

Knowledge ID: BL-CRO-HEPATIC-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFTRIAXONE-001

Source section:
Patients with Renal or Hepatic Impairment

For patients with hepatic dysfunction
and significant renal disease,
the referenced label limits
ceftriaxone to 2 g daily.

Close clinical monitoring is
important when both elimination
pathways are substantially impaired.

---

## 5.4 Protein binding

Knowledge ID: BL-CRO-BINDING-001

Evidence type: clinical_evidence_candidate

Source IDs:

- DRUG-CEFTRIAXONE-001
- ICU-ANTIMICROBIAL-TDM-2020

Ceftriaxone is substantially
protein bound.

Changes in albumin and protein
binding may alter the relationship
between total and unbound exposure.

Total drug concentration does not
always represent pharmacologically
active unbound concentration.

---

## 5.5 Ceftriaxone neurotoxicity

Knowledge ID: BL-CRO-NEURO-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFTRIAXONE-002

Source section:
Neurological Adverse Reactions

Reported neurological reactions
include encephalopathy, seizures,
myoclonus and nonconvulsive
status epilepticus.

Such reactions have occurred
in patients with severe renal
impairment and in patients whose
regimens were considered adjusted.

The supplementary label describes
discontinuation and supportive
management when associated
neurological reactions occur.

---

## 5.6 Biliary precipitation

Knowledge ID: BL-CRO-BILIARY-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFTRIAXONE-001

Source section:
Gallbladder Pseudolithiasis

Ceftriaxone-associated biliary
precipitation may produce
gallbladder abnormalities.

Biliary complications may occur
during treatment.

Relevant clinical symptoms and
imaging findings require assessment.

---

## 5.7 Urinary precipitation and obstruction

Knowledge ID: BL-CRO-URINARY-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFTRIAXONE-001

Source section:
Urinary Tract Precipitation

Urinary tract precipitation may
contribute to urinary obstruction
and postrenal kidney injury.

This mechanism differs from
drug accumulation caused by
reduced renal clearance.

---

## 5.8 Calcium compatibility

Knowledge ID: BL-CRO-CALCIUM-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFTRIAXONE-001

Source sections:

- Contraindications
- Warnings
- Dosage and Administration

Ceftriaxone has important
compatibility restrictions involving
calcium-containing intravenous
solutions.

Simultaneous administration through
the same intravenous line is a
precipitation concern.

Neonatal restrictions differ from
adult administration requirements.

Exact product-specific compatibility
instructions require verification
before clinical application.

---

## 5.9 Ceftriaxone and dialysis

Knowledge ID: BL-CRO-KRT-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-CEFTRIAXONE-001

Source section:
Patients with Renal or Hepatic Impairment

The referenced label does not
describe significant removal by
conventional hemodialysis or
peritoneal dialysis.

Routine postdialysis supplementation
is not required by that label.

This does not establish an identical
clearance profile for every
extracorporeal therapy.

---

## 5.10 Ceftriaxone assessment safeguards

Knowledge ID: BL-CRO-ASSESS-001

Evidence type: project_rule

Do not apply cefepime renal dosing
thresholds to ceftriaxone.

Do not conclude that ceftriaxone
is universally safe in AKI.

Evaluate:

- Renal function.
- Hepatic function.
- Albumin when available.
- Neurological symptoms.
- Biliary symptoms.
- Urinary obstruction findings.
- Actual administered regimen.

Do not infer drug accumulation
solely from a low albumin value.

Do not classify all kidney injury
during ceftriaxone treatment as
direct tubular toxicity.

---

# 6. Ampicillin

## 6.1 Renal elimination

Knowledge ID: BL-AMP-PK-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-AMPICILLIN-001

Source section:
Clinical Pharmacology

Renal elimination is important
for ampicillin exposure.

Impaired renal clearance may
increase accumulation risk.

Drug-specific dose assessment
is required during significant
renal dysfunction.

Exact source-section verification:
PENDING

---

## 6.2 Indication-specific dosing

Knowledge ID: BL-AMP-INDICATION-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-AMPICILLIN-001

Source section:
Dosage and Administration

Ampicillin dosing differs across
infection indications.

The referenced label includes
separate regimens for respiratory,
soft tissue, gastrointestinal,
genitourinary, meningeal and
bloodstream infections.

A regimen cannot be evaluated
without its clinical indication.

---

## 6.3 Renal dosing evidence gap

Knowledge ID: BL-AMP-RENAL-001

Evidence type: evidence_gap

Source ID:
DRUG-AMPICILLIN-001

A complete adult CrCl-stratified
maintenance dosing table has not
been verified for this module.

Additional requirements:

- Applicable adult renal dosing
  reference.
- Indication-specific regimen.
- Dialysis-specific guidance.
- Source version.
- Redistribution permission.
- AI retrieval permission.

Review status: PENDING

Retrieval eligible: false

Do not invent missing renal
adjustment thresholds.

---

## 6.4 Ampicillin neurotoxicity

Knowledge ID: BL-AMP-NEURO-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-AMPICILLIN-001

Source section:
Adverse Reactions

Seizures are reported neurological
adverse reactions.

Excessive exposure during renal
dysfunction is a medication
safety concern.

A neurological event requires
assessment of alternative causes.

---

## 6.5 Ampicillin and dialysis

Knowledge ID: BL-AMP-KRT-001

Evidence type: clinical_evidence_candidate

Source ID:
DRUG-AMPICILLIN-001

Source section:
Overdosage

Hemodialysis can remove
ampicillin-class antibacterial
agents.

The referenced overdose information
does not establish a complete
maintenance dosing protocol for
all dialysis modalities.

---

## 6.6 Infusion and stability

Knowledge ID: BL-AMP-INFUSION-001

Evidence type: project_rule

Review the applicable ampicillin
formulation and preparation
instructions before considering
prolonged infusion.

Consider:

- Diluent.
- Concentration.
- Preparation time.
- Chemical stability.
- Infusion duration.
- Intravenous compatibility.

Do not assume that every
ampicillin preparation remains
stable throughout a prolonged
or continuous infusion.

Do not extrapolate stability
information from another
beta-lactam product.

---

## 6.7 Ampicillin assessment safeguards

Knowledge ID: BL-AMP-ASSESS-001

Evidence type: project_rule

Do not apply cefepime renal
adjustment thresholds to ampicillin.

Do not infer an exact ampicillin
maintenance dose without a
verified applicable reference.

Distinguish ampicillin from:

- Ampicillin-sulbactam.
- Amoxicillin.
- Other penicillins.

Do not transfer combination-product
dosing rules to single-agent
ampicillin.

Evaluate concurrent antimicrobial
exposures separately.

Do not infer synergistic treatment
intent solely from coadministration
with an aminoglycoside.

---

# 7. Critical Care Antimicrobial Treatment

## 7.1 Treatment urgency

Knowledge ID: BL-SEPSIS-TIMING-001

Evidence type: clinical_evidence_candidate

Source ID:
SSC-SEPSIS-2026

Source section:
Antibiotic initiation

Antimicrobial treatment urgency
depends on shock status and the
likelihood of infection.

For septic shock and probable
or definite sepsis, prompt
antimicrobial treatment is a
major clinical priority.

Possible sepsis without shock
requires rapid assessment of
infection likelihood.

---

## 7.2 Prolonged infusion

Knowledge ID: BL-SEPSIS-INFUSION-001

Evidence type: clinical_evidence_candidate

Source ID:
SSC-SEPSIS-2026

Recommendation:
33

The guideline favors prolonged
beta-lactam maintenance infusion
after an initial loading dose
in adults with sepsis or septic shock.

Recommendation strength: Strong

Certainty of evidence: Moderate

Application requires an appropriate
drug, formulation and administration
environment.

---

## 7.3 Antimicrobial stewardship

Knowledge ID: BL-SEPSIS-STEWARDSHIP-001

Evidence type: clinical_evidence_candidate

Source ID:
SSC-SEPSIS-2026

Source section:
Antimicrobial therapy

Antimicrobial selection should be
reassessed as diagnostic and
susceptibility information becomes
available.

Unnecessary antimicrobial exposure
should be reduced when appropriate.

Confirmed microbiological findings
can support targeted treatment
and de-escalation.

---

## 7.4 Treatment balance safeguards

Knowledge ID: BL-SEPSIS-BALANCE-001

Evidence type: project_rule

Evaluate both:

- Excessive exposure and toxicity.
- Inadequate exposure and treatment
  failure risk.

Do not recommend automatic
antimicrobial withdrawal solely
because AKI is present.

Do not delay urgent clinical review
when serious toxicity is suspected.

Distinguish initial treatment
from maintenance therapy.

Consider source control, infection
site and microbiological findings.

Do not independently select
a replacement antimicrobial.

---

# 8. Therapeutic Drug Monitoring

## 8.1 Critical care TDM

Knowledge ID: BL-TDM-001

Evidence type: clinical_evidence_candidate

Source IDs:

- ICU-ANTIMICROBIAL-TDM-2020
- SSC-SEPSIS-2026

Antimicrobial TDM may support
assessment of altered exposure
in selected critically ill patients.

The 2026 sepsis guideline supports
individualized consideration of TDM.

Recommendation strength: Conditional

Certainty of evidence: Very low

TDM availability and applicability
vary across clinical settings.

---

## 8.2 TDM interpretation

Knowledge ID: BL-TDM-VALIDATE-001

Evidence type: project_rule

Record:

- Drug identity.
- Concentration value and unit.
- Total or unbound concentration.
- Actual administration time.
- Actual infusion completion time.
- Specimen collection time.
- Result availability time.
- Renal function context.

Distinguish intermittent,
extended and continuous infusion.

Do not apply aminoglycoside
peak and trough targets to
beta-lactam antibiotics.

Do not apply vancomycin AUC targets
to beta-lactam antibiotics.

Do not fabricate a universal
neurotoxicity concentration threshold.

Do not infer a complete exposure
profile from an isolated result.

---

# 9. Dynamic Monitoring and Graph Representation

## 9.1 Event-triggered reassessment

Knowledge ID: BL-MONITOR-001

Evidence type: project_rule

Potential reassessment triggers:

- New or worsening AKI.
- Renal recovery.
- New oliguria.
- Changes in dialysis modality.
- Medication dose modification.
- Infusion strategy modification.
- New neurological symptoms.
- New drug concentration results.
- New culture or susceptibility results.
- Changes in hepatic function.
- Major changes in fluid status.

Do not interpret missing follow-up
data as clinical stability.

Do not use observations that were
unavailable at the assessment cutoff.

---

## 9.2 Kidney replacement therapy safeguards

Knowledge ID: BL-KRT-VALIDATE-001

Evidence type: project_rule

Distinguish:

- Intermittent hemodialysis.
- Peritoneal dialysis.
- Continuous kidney replacement therapy.
- Prolonged intermittent therapy.

Record the modality, timing,
interruptions and available
treatment parameters.

Do not assume identical drug
clearance across modalities.

Do not apply conventional
hemodialysis regimens directly
to continuous therapy.

Do not infer extracorporeal
clearance without adequate data.

---

## 9.3 Structured relationship representation

Knowledge ID: BL-GRAPH-001

Evidence type: project_rule

Candidate node types:

- Medication
- Medication administration
- Infection
- Organism
- Laboratory observation
- Neurological symptom
- Renal function state
- Hepatic function state
- Kidney replacement therapy
- Assessment time

Candidate relationship types:

- RENALLY_ELIMINATED
- BILIARY_ELIMINATION
- MAY_ACCUMULATE_DURING
- MAY_INCREASE_NEUROTOXICITY_RISK
- REQUIRES_RENAL_DOSE_REVIEW
- REQUIRES_EXPOSURE_REASSESSMENT
- MAY_CAUSE_URINARY_OBSTRUCTION
- MAY_REQUIRE_TDM

General pharmacological relationships
are not confirmed patient-specific
causal relationships.

Record provenance and temporal context.

Do not assign numerical edge weights
without a validated method.

This prototype does not implement
a trained graph neural network.

---

## 9.4 Evidence and retrieval governance

Knowledge ID: BL-RIGHTS-001

Evidence type: project_governance

Source identity review: PARTIAL

Selected clinical content review:
PARTIAL

Exact SPL version review: PENDING

Ampicillin adult renal dosing
reference review: PENDING

Independent clinical review: PENDING

Public repository permission review:
PENDING

AI retrieval permission review:
PENDING

Retrieval eligible: false

The document contains candidate
clinical evidence and shared
project implementation rules.

Separate these content types
before indexing.

Exclude from the clinical corpus:

- Project implementation rules.
- Mathematical definitions.
- Graph relationship schemas.
- Benchmark governance.
- Synthetic patient records.
- Ground truth.
- Previous experimental outputs.
- Unverified clinical claims.
- Content without approved permissions.

Only independently reviewed and
permission-approved evidence units
may enter the active retrieval corpus.

Use identical shared calculation
and validation logic across all
experimental groups.

Do not provide the RAG group
exclusive access to deterministic
calculation capabilities.

Do not label a claim as
VERIFIED_RETRIEVED unless an
approved retrieved source actually
supports that specific claim.

This document is intended for
research and educational use only.

---

# End of Document
