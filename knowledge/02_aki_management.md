
# AKI Management and Medication Safety

## Document Metadata

- Module ID: KB-02
- Document ID: MEDSAFE-AKI-MGMT-001
- Document version: 1.0.1
- Last source verification: 2026-12-06
- Primary source ID: KDIGO-AKI-2012
- Supplementary source: NICE NG148
- NICE source usage: External reference only
- NICE AI retrieval permission: PENDING
- NICE-derived content retrieval eligibility: false
- KDIGO content permission review: PENDING
- Guideline publication status: FINAL
- Population: Adult hospitalized patients
- Clinical setting: Acute and critical care
- Document type: Independently authored research rules
- Clinical review status: PENDING
- Permission review status: PENDING
- Retrieval eligibility: PENDING
- Research use only: true

This module defines the medication safety
assessment workflow of MedSafe Agent.

Clinical evidence and project implementation
rules must be distinguished.

This module is not a clinical treatment protocol
and does not authorize autonomous prescribing.

---

## 1. Clinical Evidence Anchors

Knowledge ID: AKI-MGMT-EVIDENCE-001
Content type: Clinical factual notes

KDIGO-AKI-2012:

- 2.2.1: Exposure-based and susceptibility-based
  risk assessment.
- 2.3.1-2.3.3: Cause identification, renal
  surveillance and individualized management.
- 3.1.1-3.1.2: Hemodynamic support.
- 3.4.1-3.4.2: Restrictions on diuretic use
  as an AKI intervention.
- 3.5.1: No renal-protective low-dose dopamine.
- 3.8.1: Preference for suitable alternatives
  to aminoglycosides when available.

NICE NG148:

- 1.1.1 and 1.1.13: Medication-related and
  perioperative risk factors.
- 1.2.11-1.2.13: Clinical decision support
  and pharmacist involvement.
- 1.2.14: Conditional ACE inhibitor and ARB
  interruption during selected acute illnesses.
- 1.3.2: Individualized creatinine monitoring.
- 1.5.8-1.5.9: Clinical assessment of
  renal replacement therapy requirements.

These references provide clinical anchors.

All subsequent workflow rules are original
MedSafe implementation rules unless otherwise
specified.

---

## 2. Medication Safety Assessment Workflow

Knowledge ID: AKI-MGMT-WORKFLOW-001
Content type: Project implementation rule

Perform medication assessment in this order:

1. Establish the requested assessment time.
2. Evaluate AKI status and severity.
3. Identify renal function trajectory.
4. Review possible reversible contributors.
5. Identify active medication exposures.
6. Evaluate medication-specific risks.
7. Evaluate the necessity of each treatment.
8. Retrieve applicable clinical evidence.
9. Generate conditional medication recommendations.
10. Define monitoring and reassessment requirements.

Do not use observations recorded after
the requested assessment time.

Do not assume that an active prescription
confirms actual medication administration.

---

## 3. Stage-Based Review Framework

Knowledge ID: AKI-MGMT-STAGE-001
Content type: Project implementation rule

### High risk without established AKI

Review:

- Baseline renal function.
- Potentially harmful medication exposures.
- Hydration and perfusion status.
- Monitoring requirements.
- Preventable medication-related risks.

### AKI Stage 1

Prioritize:

- Early identification of reversible contributors.
- Review of avoidable nephrotoxic exposure.
- Assessment of medication necessity.
- Review of renal elimination.
- Follow-up renal measurements.

### AKI Stage 2

Additionally emphasize:

- Drug accumulation assessment.
- Review of ongoing maintenance regimens.
- Therapeutic drug monitoring when applicable.
- Electrolyte and fluid balance assessment.
- Need for specialist involvement.

### AKI Stage 3

Prioritize urgent professional assessment of:

- Serious medication-related toxicity.
- Severe electrolyte disturbances.
- Acid-base disturbances.
- Fluid overload.
- Renal replacement therapy considerations.
- Drug clearance during renal replacement therapy.

These categories describe review priorities.

They do not establish exclusive treatment
requirements for individual AKI stages.

Any serious complication may require urgent
assessment regardless of the AKI stage.

---

## 4. Mechanism-Based Medication Risk

Knowledge ID: AKI-MGMT-MECHANISM-001
Content type: Project classification rule

Classify medication-related risks into
the following categories.

### Hemodynamic renal risk

A medication may alter renal perfusion
or intraglomerular pressure.

Examples of mechanisms include:

- Reduced prostaglandin-mediated vasodilation.
- Changes in efferent arteriolar tone.
- Excessive reduction in circulating volume.

### Direct renal injury risk

Potential mechanisms include:

- Tubular injury.
- Interstitial inflammation.
- Intratubular crystal formation.

### Drug accumulation risk

Reduced elimination may increase systemic
drug exposure or active metabolite exposure.

A medication can accumulate during AKI
without directly causing kidney injury.

### Electrolyte-related risk

Medication effects may become clinically
important when renal regulation of
electrolytes is impaired.

### Drug-disease interaction

An existing disease or acute physiological
disturbance may change medication safety.

### Combined exposure risk

Multiple medications may interact through
shared renal, hemodynamic or electrolyte effects.

Do not classify all renally eliminated
medications as nephrotoxic.

Do not classify every nephrotoxic medication
as primarily renally eliminated.

---

## 5. Medication Reconciliation

Knowledge ID: AKI-MGMT-RECON-001
Content type: Project implementation rule

For each relevant medication, identify:

- Generic drug name.
- Formulation.
- Administration route.
- Prescribed dose.
- Prescribed frequency.
- Treatment indication.
- Prescription start time.
- Prescription stop time.
- Actual administration records, if available.
- Recent regimen changes.
- Relevant cumulative exposure.

Distinguish between:

- Active prescriptions.
- Confirmed administrations.
- Previously discontinued medications.
- Historical medication exposure.

If administration records are unavailable,
describe exposure as prescribed rather than
confirmed.

Do not invent medication indications
or administration times.

---

## 6. Hemodynamic and Fluid Status Assessment

Knowledge ID: AKI-MGMT-HEMO-001
Content type: Project implementation rule
Clinical basis: KDIGO-AKI-2012, Chapter 3.1

Evaluate available information about:

- Blood pressure trajectory.
- Heart rate.
- Vasopressor requirements.
- Fluid intake.
- Urine output.
- Non-urinary fluid losses.
- Cumulative fluid balance.
- Evidence of congestion.
- Clinical signs of impaired perfusion.
- Recent surgery.
- Infection and sepsis.

Reduced oral intake may increase the
possibility of inadequate hydration.

However, oral intake alone does not
establish intravascular volume depletion.

A positive fluid balance does not necessarily
establish adequate intravascular volume.

A normal blood pressure does not exclude
impaired renal perfusion.

Avoid recommending automatic fluid boluses
based only on increasing creatinine.

Fluid and vasopressor decisions require
assessment of the complete clinical context.

---

## 7. Fluid Balance Calculation

Knowledge ID: AKI-MGMT-FLUID-CALC-001
Content type: Project calculation rule

For a complete observation interval:

net_fluid_balance_ml =
    total_intake_ml - total_output_ml

Cumulative balance is the sum of valid,
non-overlapping interval balances.

Do not subtract urine output again if
it is already included in total output.

Record:

- Observation start time.
- Observation end time.
- Intake volume.
- Output volume.
- Net balance.
- Missing or unmeasured losses.

Positive balance means recorded intake
exceeds recorded output.

Negative balance means recorded output
exceeds recorded intake.

Neither result independently establishes
intravascular volume status.

---

## 8. Medication Necessity Assessment

Knowledge ID: AKI-MGMT-NECESSITY-001
Content type: Project implementation rule

Before recommending a medication change,
evaluate the consequences of continuing
and interrupting treatment.

Consider:

- Treatment indication.
- Severity of the underlying disease.
- Availability of effective alternatives.
- Consequences of inadequate treatment.
- Potential medication toxicity.
- Renal function trajectory.
- Monitoring feasibility.

Do not automatically discontinue all
medications associated with renal risk.

Essential antimicrobial treatment must not
be interrupted solely because AKI is present.

When an essential medication requires
modification, request professional review
of an appropriate replacement or adjusted
treatment strategy.

---

## 9. Medication Action Classification

Knowledge ID: AKI-MGMT-ACTION-001
Content type: Project implementation rule

Use action categories compatible with
the active MedSafe Agent system prompt.

Possible clinical review intents include:

### Continue

No specific modification is supported
by the currently available information.

This does not imply absence of all risk.

### Consider temporary interruption

Potential harm may justify reviewing
whether treatment should be withheld.

### Consider substitution

A clinically appropriate alternative
may reduce medication-related risk.

### Review dose

Current drug exposure may be inappropriate
for the patient's changing condition.

### Review dosing interval

Reduced clearance may require reassessment
of the administration interval.

### Intensify monitoring

Additional clinical measurements or drug
concentration measurements may be required.

### Request urgent professional review

A serious or time-sensitive safety concern
requires prompt clinical assessment.

### Insufficient information

Available data do not support a reliable
medication-specific recommendation.

These descriptions do not introduce new
JSON enumeration values.

Map each intent to the action_type values
defined by the active system prompt.

---

## 10. Nephrotoxic Medication Review

Knowledge ID: AKI-MGMT-NEPHROTOX-001
Content type: Project implementation rule

For a potentially nephrotoxic medication:

1. Identify the documented exposure.
2. Identify the relevant mechanism.
3. Assess the temporal relationship.
4. Evaluate competing causes of AKI.
5. Retrieve drug-specific evidence.
6. Assess treatment necessity.
7. Consider feasible risk reduction.
8. Define monitoring requirements.

Avoid asserting that a medication caused
AKI solely because it was prescribed before
the creatinine increase.

Distinguish:

- Confirmed exposure.
- Known medication safety concern.
- Suspected contribution.
- Confirmed clinical causality.

The prototype must not independently
assign confirmed drug-induced AKI.

---

## 11. NSAID Safety Review

Knowledge ID: AKI-MGMT-NSAID-001
Content type: Project implementation rule

When NSAID exposure is documented,
evaluate:

- Current kidney function.
- Creatinine trajectory.
- Volume status.
- Recent surgery.
- Concurrent medication exposures.
- Analgesic indication.
- Treatment duration.
- Alternative pain management options.

Retrieve the drug-specific prescribing
information before assigning a formal
contraindication or dose restriction.

Do not assume that every NSAID has
identical renal dosing instructions.

Ketorolac-specific recommendations must
be supported by the dedicated ketorolac
knowledge module.

---

## 12. ACE Inhibitor and ARB Review

Knowledge ID: AKI-MGMT-RAAS-001
Content type: Project implementation rule
Clinical basis: NICE NG148, Recommendation 1.2.14

Evaluate:

- Original treatment indication.
- Blood pressure.
- Potassium.
- Renal function trajectory.
- Acute infection.
- Possible volume depletion.
- Heart failure status.
- Concurrent medications.

Consider whether temporary interruption
requires professional assessment during
acute clinical instability.

Do not automatically classify every
ACE inhibitor or ARB as directly
nephrotoxic.

Do not automatically discontinue these
medications in every AKI episode.

If interruption is considered, include
a future reassessment plan.

Restart decisions require review of
clinical stability, renal function,
potassium and the original indication.

---

## 13. Diuretic Review

Knowledge ID: AKI-MGMT-DIURETIC-001
Content type: Project implementation rule
Clinical basis: KDIGO-AKI-2012, Chapter 3.4

Distinguish between:

- Treatment of fluid overload.
- Treatment of another valid indication.
- Attempted prevention of AKI.
- Attempted reversal of AKI.

Evaluate:

- Volume status.
- Congestion.
- Blood pressure.
- Urine output.
- Electrolytes.
- Recent diuretic exposure.

Do not interpret increased urine output
after diuretic administration as proof
of renal recovery.

Do not recommend a diuretic solely to
normalize an AKI stage.

---

## 14. Renally Eliminated Medication Review

Knowledge ID: AKI-MGMT-RENAL-DOSE-001
Content type: Project implementation rule

For a medication with relevant renal
elimination, evaluate:

- Current regimen.
- Renal elimination characteristics.
- Active metabolite elimination.
- Therapeutic window.
- Current renal function trajectory.
- Drug-specific dosing information.
- Available concentration measurements.
- Renal replacement therapy status.

Distinguish loading dose assessment
from maintenance dose assessment.

Do not apply a universal percentage
dose reduction to all medications.

Do not infer an individualized dose
from AKI stage alone.

Use the renal function metric required
by the relevant prescribing information.

Do not treat eGFR and creatinine clearance
as automatically interchangeable.

During unstable kidney function, report
limitations of creatinine-based estimates.

---

## 15. Therapeutic Drug Monitoring

Knowledge ID: AKI-MGMT-TDM-001
Content type: Project implementation rule

Before interpreting a drug concentration,
identify:

- Drug name.
- Measured concentration.
- Measurement unit.
- Sample collection time.
- Actual dose administration time.
- Infusion start and end times.
- Current regimen.
- Previous regimen changes.
- Treatment indication.
- Relevant monitoring method.
- Applicable target range.
- Current renal function trajectory.

Do not label a concentration as a trough
solely because it is low.

Do not label a concentration as a peak
solely because it is high.

Do not assume steady state.

Do not invent missing sample timing.

Do not infer a complete exposure profile
from insufficient concentration data.

Vancomycin and aminoglycoside monitoring
targets must be retrieved from their
dedicated evidence modules.

When required information is missing,
report the concentration as incompletely
interpretable.

---

## 16. Antimicrobial Safety

Knowledge ID: AKI-MGMT-ANTIMICROBIAL-001
Content type: Project implementation rule

Evaluate antimicrobial treatment using:

- Infection site.
- Suspected or confirmed pathogen.
- Culture results.
- Susceptibility results.
- Infection severity.
- Current treatment indication.
- Renal elimination.
- Nephrotoxicity potential.
- Drug concentration measurements.
- Availability of effective alternatives.

Do not recommend substitution without
considering antimicrobial effectiveness.

Do not assume two antibiotics are
clinically interchangeable.

Do not recommend an unsupported
antimicrobial regimen.

When treatment necessity and renal
safety conflict, prioritize prompt
multidisciplinary review.

---

## 17. Electrolyte Safety

Knowledge ID: AKI-MGMT-ELECTROLYTE-001
Content type: Project implementation rule

Evaluate available electrolyte measurements
and their temporal changes.

Relevant parameters may include:

- Potassium.
- Sodium.
- Magnesium.
- Bicarbonate.
- Phosphate.
- Calcium.

Review medications that may contribute
to clinically relevant abnormalities.

Do not diagnose hyperkalemia from
a rising potassium trend alone when
the measured concentration does not
support that diagnosis.

A rising value may justify monitoring
even before an abnormal threshold is met.

Severe abnormalities require appropriate
clinical escalation rather than routine
medication review alone.

---

## 18. Combined Medication Risk

Knowledge ID: AKI-MGMT-COMBINED-001
Content type: Project implementation rule

Evaluate overlapping medication exposures
for potentially additive risks.

Relevant relationships may include:

- Shared nephrotoxicity.
- Reduced renal perfusion.
- Reduced drug elimination.
- Electrolyte disturbances.
- Excessive volume reduction.

Confirm whether exposure periods overlap.

Do not infer simultaneous administration
from a medication list without timing data.

Distinguish:

- Established drug-drug interaction.
- Potential additive adverse effects.
- Drug-disease interaction.
- Temporal association.

Drug-specific evidence is required before
classifying a combination as contraindicated.

---

## 19. Monitoring Plan

Knowledge ID: AKI-MGMT-MONITOR-001
Content type: Project implementation rule

Select monitoring parameters according
to the identified clinical concern.

Potential parameters include:

- Serum creatinine.
- Urine output.
- Blood pressure.
- Fluid balance.
- Potassium.
- Acid-base status.
- Drug concentrations.
- Treatment effectiveness.
- Medication-specific adverse effects.

For each parameter, explain:

- Why monitoring is required.
- Which medication or risk it addresses.
- Appropriate timing, if supported.
- Findings requiring reassessment.
- Relevant evidence source.

Do not invent a universal monitoring
frequency for every AKI patient.

Monitoring intensity should reflect
clinical stability, treatment exposure
and the rate of renal deterioration.

---

## 20. Escalation and Renal Replacement Therapy

Knowledge ID: AKI-MGMT-ESCALATION-001
Content type: Project implementation rule
Clinical basis: NICE NG148, Section 1.5

Flag the need for urgent professional
assessment when available data suggest:

- Severe electrolyte disturbances.
- Serious acid-base abnormalities.
- Clinically significant fluid overload.
- Uremic complications.
- Persistent anuria.
- Rapid clinical deterioration.
- Serious medication-related toxicity.

Do not determine the need for renal
replacement therapy from an isolated
creatinine or BUN value.

Do not autonomously recommend initiation
or discontinuation of dialysis.

If renal replacement therapy is present,
identify the modality and relevant
treatment characteristics before
interpreting medication clearance.

Detailed dialysis dosing is outside
the scope of this module.

---

## 21. Medication Recommendation Structure

Knowledge ID: AKI-MGMT-OUTPUT-001
Content type: Project implementation rule

Each medication recommendation should
contain the following information when
supported by available data:

- drug
- current_regimen
- indication
- identified_risk
- action_type
- suggested_action
- clinical_rationale
- expected_benefit
- potential_action_risks
- reference_dosing_information
- alternative_medications
- priority
- evidence_status
- evidence_sources
- monitoring_parameters
- missing_information
- reassessment_conditions
- requires_professional_review

Maintain compatibility with the active
MedSafe Agent output schema.

Use null or empty arrays when appropriate.

Do not populate unsupported information
merely to complete the JSON structure.

---

## 22. Risk Priority

Knowledge ID: AKI-MGMT-PRIORITY-001
Content type: Project implementation rule

Medication recommendation priority
must reflect clinical urgency.

Consider:

- Severity of possible harm.
- Rate of renal deterioration.
- Current drug exposure.
- Evidence of toxicity.
- Treatment necessity.
- Availability of safer alternatives.
- Reversibility of the potential harm.
- Completeness of available information.

Keep the following concepts separate:

- Clinical AKI stage.
- Overall experimental risk level.
- Individual medication review priority.

A lower AKI stage does not necessarily
indicate a low-priority medication concern.

These priorities are experimental
and have not been clinically validated.

---

## 23. Plain-Language Explanation

Knowledge ID: AKI-MGMT-EXPLANATION-001
Content type: Project communication rule

Clinical explanations should communicate:

1. What changed in kidney function.
2. Why the change is clinically relevant.
3. Which medications require review.
4. Why those medications may be concerning.
5. What additional monitoring is needed.
6. What remains uncertain.

Avoid unsupported statements of causality.

Preserve the original structured JSON
when required by the system prompt.

A human-readable report may be generated
from the structured result in a separate
presentation layer.

Do not alter the clinical meaning when
simplifying medical terminology.

---

## 24. Evidence Verification

Knowledge ID: AKI-MGMT-EVIDENCE-CHECK-001
Content type: Project evidence governance rule

Before classifying a recommendation as
supported by retrieved evidence, confirm:

- Retrieval actually occurred.
- The source exists.
- The source version is identifiable.
- The retrieved section supports the claim.
- The clinical population is applicable.
- The medication and formulation match.
- The evidence is eligible for project use.

Distinguish:

- Guideline-supported information.
- Drug-label-supported information.
- Professional consensus.
- Project implementation rules.
- Unverified general knowledge.

Do not describe project-specific rules
as official clinical recommendations.

Do not fabricate citations.

Do not claim that a guideline contains
a drug-specific dosing recommendation
unless the relevant text supports it.

---

## 25. Source Registry Integration

Knowledge ID: AKI-MGMT-REGISTRY-001
Content type: Project governance rule

Primary source:

KDIGO Clinical Practice Guideline for
Acute Kidney Injury.

Publication:
Kidney International Supplements, 2012.

Source ID:
KDIGO-AKI-2012

Official URL:
https://kdigo.org/guidelines/acute-kidney-injury/

Supplementary source:

NICE guideline NG148.

Title:
Acute kidney injury: prevention,
detection and management.

Publication:
2019, with updates in 2024.

Official URL:
https://www.nice.org.uk/guidance/ng148/chapter/Recommendations

Resolve the NICE source identifier against
references.json before activating retrieval.

Drug-specific prescribing information
must be registered separately.

Do not activate an unregistered source.

---

## 26. Rights and Research Governance

Knowledge ID: AKI-MGMT-RIGHTS-001
Content type: Project governance rule

This document contains original project
workflow rules and concise factual notes.

It does not reproduce original guideline
tables, figures or full-text chapters.

Official source access does not establish
permission for unrestricted redistribution
or AI-based retrieval.

Review the applicable source terms before
activating the module in the retrieval corpus.

KDIGO permissions information:
https://kdigo.org/faqs/

NICE rights information:
https://www.nice.org.uk/terms-and-conditions

Keep benchmark data separate from
the clinical knowledge corpus.

Do not include benchmark patient records,
ground truth annotations or expected answers.

---

## 27. Disclaimer

This module is intended for experimental
research using synthetic patient data.

It has not been independently validated
for clinical decision-making.

It must not be used for autonomous
prescribing, medication discontinuation,
individualized dose adjustment or
renal replacement therapy decisions.

All medication recommendations require
qualified healthcare professional review.
## Retrieval Governance

Clinical evidence, project implementation rules,
mathematical calculations, and research governance
must be classified separately before indexing.

NICE-derived content must remain excluded from
the retrieval corpus until its applicable usage
rights have been reviewed.

Project-specific medication review workflows
must not be represented as official guideline
recommendations.

Shared calculation and reasoning rules must be
applied consistently across all experimental
groups.

Only evidence units that pass source verification,
content review, and permission review may enter
the production research retrieval corpus.
