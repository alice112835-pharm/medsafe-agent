"""Research-only deterministic temporal demo; no LLM, network, or clinical orders."""
import argparse, json
from pathlib import Path
from decimal import Decimal as D
ROOT = Path(__file__).resolve().parent

def analyze(case, hour):
    if case['data_type'] != 'synthetic':
        raise ValueError('Synthetic data only')
    labs = sorted((x for x in case['lab_results'] if x['hour'] <= hour and x.get('scr_mg_dl') is not None), key=lambda x:x['hour'])
    if not labs: return {'status':'insufficient_information'}
    last = labs[-1]; now = D(str(last['scr_mg_dl'])); t = last['hour']
    b = case['baseline_renal_function']
    history = [x for x in labs if x['hour'] < t]
    if b['hour'] < t: history.append(b)
    recent = [D(str(x['scr_mg_dl'])) for x in history if 0 < t-x['hour'] <= 48]
    base = D(str(b['scr_mg_dl'])) if 0 < t-b['hour'] <= 168 else None
    delta = now-min(recent) if recent else None
    ratio = now/base if base and base>0 else None
    stage = 3 if ratio is not None and ratio>=3 else 2 if ratio is not None and ratio>=2 else 1 if (ratio is not None and ratio>=D('1.5')) or (delta is not None and delta>=D('0.3')) else None
    weight = D(str(case['patient_profile']['weight_kg']))
    urine = [{'start_hour':x['start_hour'],'end_hour':x['end_hour'],'mean_ml_kg_h':round(float(D(str(x['urine_output_ml']))/weight/D(str(x['end_hour']-x['start_hour']))),4)} for x in case['fluid_balance'] if x['start_hour']<x['end_hour']<=hour and weight>0]
    return {'patient_id':case['patient_id'],'cutoff_hour':hour,'latest_lab_hour':t,'scr_mg_dl':float(now),'rise_from_lowest_prior_48h':float(delta) if delta is not None else None,'baseline_ratio':round(float(ratio),4) if ratio is not None else None,'partial_creatinine_stage_signal':stage,'urine_interval_means':urine,'limitations':'Partial creatinine signal only; no urine staging, RRT or absolute stage-3 criterion; absence of signal does not exclude AKI. No dose recommendations.'}

def gate(reg):
    # This prototype never ingests; even a future approval requires a separate reviewed pipeline.
    return {'approved_sources':sum(x.get('retrieval_eligible') is True for x in reg['sources']),'approved_knowledge_units':sum(x.get('retrieval_eligible') is True for x in reg['knowledge_units']),'ingestion':'BLOCKED_PROTOTYPE'}

def main():
    p=argparse.ArgumentParser();p.add_argument('--case',default='P003');p.add_argument('--hour',type=int,default=48);a=p.parse_args()
    cases=json.loads((ROOT/'data/synthetic_cases.json').read_text(encoding='utf-8'));reg=json.loads((ROOT/'knowledge/references.json').read_text(encoding='utf-8'))
    print(json.dumps({'analysis':analyze(next(x for x in cases if x['patient_id']==a.case),a.hour),'retrieval_gate':gate(reg)},indent=2))
if __name__=='__main__':main()
