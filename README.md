# MedSafe Agent | Dynamic Medication Safety Screening

**Research prototype for acute kidney injury (AKI) in critically ill patients.**

本專案探索如何結合藥學知識、時序臨床資料與可追溯實證，協助辨識急重症病人的動態用藥風險。僅使用合成資料，不供臨床決策。

## Motivation
A creatinine value within a laboratory reference range may still represent meaningful deterioration relative to a patient's baseline. Medication safety assessment therefore needs longitudinal context, not just isolated values.

## Architecture
```mermaid
flowchart LR
 A[Synthetic clinical data] --> B[Time cutoff and deterministic features]
 B --> C[LLM screening prototype]
 D[Evidence registry] --> E[Eligibility gate]
 E -. Future approved retrieval .-> C
 C --> F[Structured risk assessment]
 G[Ground truth: evaluation only] --> H[Offline evaluation]
 F --> H
```
The diagram describes the intended integrated architecture; the local demo implements only deterministic features and a blocked retrieval gate. The LLM pilot was performed separately.

## Completed artifacts
- Eight synthetic development cases covering 16 unique medications.
- Eleven knowledge modules, 672 knowledge IDs and 47 registered source records; clinical and permission review remains incomplete.
- System prompt v2.0 and one recorded temporal LLM pilot without RAG.
- Evaluation-only coverage audit: 52/60 selected clinical topics present; 51/78 total assessment rows have local source-ID mentions. Neither metric establishes clinical accuracy.
- Local Python demo for partial creatinine signals, urine interval means and retrieval approval counts.

## Run the local demo
Python 3.9+; standard library only, no API key or cloud cost.
```bash
python demo.py --case P003 --hour 48
python demo.py --case P003 --hour 24
```
See [example output](demo_output.json). The demo does not access ground truth, call an LLM, recommend doses, or ingest evidence.

## Pilot finding and error analysis
[Original P003 pilot](results/pilot/P003_temporal_no_rag.json): the model identified a creatinine-based stage-1 signal (0.6 to 1.0 mg/dL) but incorrectly calculated the last 24-hour urine rate as 8.2 mL/kg/h. The deterministic calculation is 850 / 52 / 24 = 0.6811 mL/kg/h. Interval means cannot exclude shorter oliguria episodes. This motivates separating numerical computation from LLM interpretation. The original output is preserved rather than silently corrected.

## Repository guide
- [Synthetic cases](data/synthetic_cases.json)
- [System prompt](prompts/system_prompt_v2.0.txt)
- [Evidence registry](knowledge/references.json)
- [Coverage audit](evaluation/coverage/clinical_coverage_report.md)

## Experimental plan and safeguards
Planned comparison: A (snapshot), B (longitudinal), C (longitudinal + approved RAG). Keep model, prompt, output schema and evaluation rubric fixed; use fresh conversations and disable unrelated tools. Ground truth and evaluation artifacts must never enter retrieval or inference context. Filter time-stamped data before calculation. The eight cases are development cases, not independent validation. All current retrieval eligibility flags remain false; no clinical RAG ingestion or A/B/C comparison has been completed.

## Future research
Develop validated temporal features, approved evidence retrieval and a heterogeneous graph linking medications, laboratory trends, clinical conditions and adverse-event risks. Evaluate GNN and temporal LLM approaches on independent appropriately governed data. No GNN training or clinical deployment has been completed.

## Limitations
Research proof of concept only. The deterministic demo implements a subset of creatinine criteria, not a complete AKI classifier. No patient-specific dosing or clinical recommendations should be derived from it. Source rights, exact claim mapping and independent clinical review remain pending.
