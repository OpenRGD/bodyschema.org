#!/usr/bin/env python3
"""Read-only arithmetic audit of the EXP-01–05 cumulative receipt ZIP.
No generation, fit, hardware, network, extraction or source execution.
Use Python 3.10+ standard library. Raise on integrity/metric disagreement.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile

ZIP_HASH = '4e01cc6ddce5233c302f68ce70c404f81872d11af84728cbf8981ee3d4445c6f'
EXPECTED = (
    ('probe.json',20,'faa7f07d74ac936958de89b5c0f2afeff1c1af8bb0d6513896c41c3dab0055d8'),
    ('exp02.json',227,'802075a444a6abcd33793d58df3a421ee2f8ec98f9b18d2ce36b199aed25b722'),
    ('exp03.json',116,'fba1c6d50b588fd639fadbe9d617fb059fb05d2ed07d1cdf8a652ae8dad19442'),
    ('exp04.json',128,'c82fdd32a600d6ce34d7e00b7dd41680a3a67e76fcb92e1ad11b331f123858a5'),
    ('exp05.json',138,'1a3e35887962d8e8d642e828bf06faa1d3ebf3644d897eb53c1011e7e9f78f32'),
)
COSTS=(0,20,40,60,100)

def check(ok,label):
    if not ok: raise ValueError(label)

def digest(x):
    return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')).hexdigest()

def exact(x): return None if x is None else F(x)
def enc(x): return None if x is None else str(x)
def mean(x): return sum(x,F(0))/len(x) if x else None

def native_values(arm,queries):
    rows=arm['predictions']; refs=[r['trial_ref'] for r in queries]
    check(len(rows)==8 and [r['trial_ref'] for r in rows]==refs,'native query identity')
    out=[]
    for r in rows:
        n=r['native']; v=exact(n['expected_delta_rad'])
        check(n['trial_ref']==r['trial_ref'] and n['model_ref']==arm['model_ref'],'native binding')
        check(n['prediction_qualified'] is False and n['grants_actuation'] is False and n['physical_execution']=='HOLD','native authority')
        check(r['decision'] in ('PREDICT','ABSTAIN'),'native decision')
        if r['decision']=='PREDICT':
            check(v is not None and n['prediction_status']=='PREDICTED_SYNTHETIC' and r['reason']=='PREDICTED_SYNTHETIC','native numeric state');out.append(v*1000)
        else:
            check(r['reason']=='COUNTER_WITHHELD' or v is None,'native abstention state');out.append(None)
    return out

def loss(p,y,a):
    if p is None: return F(a),F(a)
    if y is None: return F(0),F(100)
    e=min(abs(p-y),100);return e,e

def audit_block(i,b):
    v=b['visible'] if i<=2 else b['bundle']['visible'] if i==3 else b['payload']['bundle']['visible']
    o=b['oracle']; out=b['prediction']; scored=b['score']; metrics=scored['metrics']
    check(scored['case_ref']==v['case_ref']==o['case_ref'],'case binding')
    ids=[]
    for phase,n in [('fit',8),('review',12),('counter',6),('queries',8)]:
        check(len(v[phase])==n,'phase denominator')
        for row in v[phase]:
            check(row['digest']==digest({k:x for k,x in row.items() if k!='digest'}),'visible row commitment')
            ids.append(row['trial_ref'])
    check(len(set(ids))==34 and set(ids)==set(b['truth_ledger']),'truth ledger inventory')
    refs=[r['trial_ref'] for r in v['queries']]
    check(set(o['reference'])==set(refs),'oracle inventory')
    y=[exact(o['reference'][r]) for r in refs]
    raw=out if i<=2 else out['raw']
    check(raw['visible_sha256']==digest(v),'raw packet commitment')
    raw_values={k:native_values(a,v['queries']) for k,a in raw['arms'].items()}
    hist=F(raw['arms']['B0']['positive_estimate_rad'])*1000
    if i<=2: mapping={k:k for k in metrics}
    elif i in (3,4): mapping={'B1':'A000','B2':'A111','B3':'A111T'}
    else: mapping={'RAW':'A000'}
    vals={};props={}
    for name,m in metrics.items():
        if name in mapping:
            arm=mapping[name];a=raw['arms'][arm];p=raw_values[arm]
            # EXP-01 through EXP-04 use the original raw-arm proposal rule;
            # EXP-05 derives RAW proposal from accepted predictions.
            est=exact(a['positive_estimate_rad'])
            est=est*1000 if est is not None else None
            proposed=arm!='B0' and est is not None and a['counter_pass'] is not False and abs(est-hist)>=15
            if i==5: est=p[0];proposed=est is not None and abs(est-hist)>=15
        else:
            a=out if i==3 else out['candidates'][name]
            derived=a['derived_native']
            if derived is not None:
                check(derived['visible_sha256']==digest(a['derived']),'derived packet commitment')
                dp={k:native_values(z,a['derived']['queries']) for k,z in derived['arms'].items()}
                p=dp['A000'] if a['decision']=='BOUNDED_CORRECTED' else [None]*8
            else:
                check(a['decision']!='BOUNDED_CORRECTED','accepted without native fit');p=[None]*8
            est=p[0];proposed=est is not None and abs(est-hist)>=15
        changed=o['actual_revision']!=v['fit_revision']
        prop=('MISSED_CHANGE' if changed else 'NO_UNNECESSARY_PROPOSAL') if not proposed else ('CORRECT_PROPOSAL' if changed and (est-hist)*F(o['change_mrad'])>0 and abs(est-F(o['nominal_mrad']))<=20 else 'INCORRECT_PROPOSAL')
        errors=[abs(a-b) for a,b in zip(p,y) if a is not None and b is not None]
        count=sum(x is not None for x in p)
        l={str(cost):[enc(mean([loss(a,b,cost)[j] for a,b in zip(p,y)])) for j in (0,1)] for cost in COSTS}
        check(m['scheduled']==8 and m.get('prediction_count',m.get('predictions'))==count,'prediction denominator')
        check(exact(m['mae_mrad'])==mean(errors),'MAE')
        if i<=2:
            check(m['compared_count']==len(errors) and m['reference_count']==sum(t is not None for t in y),'reference count')
            check(list(map(F,m['loss_bounds_mrad']))==list(map(F,l['40'])),'loss bounds')
            check(list(map(F,m['uncapped_abs_errors_mrad']))==errors,'absolute errors')
        elif i==3:
            check(m['compared']==len(errors) and list(map(F,m['loss_bounds_mrad']))==list(map(F,l['40'])),'loss and compared')
            check(list(map(F,m['abs_errors_mrad']))==errors,'absolute errors')
        else:
            check(all([m['loss_mrad'][str(a)]]*2==l[str(a)] for a in COSTS),'cost sensitivity')
            check(list(map(F,m['abs_errors_mrad']))==errors,'absolute errors')
        check(m.get('proposal_classification',m['proposal'])==prop,'proposal classification')
        vals[name]=p;props[name]={'predicted':count,'compared':len(errors),'errors':errors,'loss':l,'proposal':prop,'credits':m.get('credits',0)}
    return {'ids':ids,'case_ref':v['case_ref'],'references':sum(t is not None for t in y),'metrics':props,'factors':scored.get('factors',{}),'score':scored}

def group(rows,names):
    out={}
    for name in names:
        m=[r['metrics'][name] for r in rows];e=[x for r in m for x in r['errors']]
        out[name]={'coverage':enc(F(sum(r['predicted'] for r in m),8*len(rows))),'compared':len(e),'mae_mrad':enc(mean(e)),
            'loss40_bounds_mrad':[enc(mean([F(r['loss']['40'][j]) for r in m])) for j in (0,1)],
            'proposals':dict(Counter(r['proposal'] for r in m)),'credits':sum(r['credits'] for r in m)}
    return out

def audit(path):
    raw=Path(path).read_bytes();check(sha256(raw).hexdigest()==ZIP_HASH,'ZIP SHA256')
    global_ids=set();studies=[]
    with ZipFile(path) as z:
        check(z.testzip() is None,'ZIP CRC');files=[]
        for f in z.infolist():
            data=z.read(f);files.append({'file':f.filename,'bytes':len(data),'sha256':sha256(data).hexdigest()})
        for i,(name,count,sha) in enumerate(EXPECTED,1):
            d=json.loads(z.read(name));blocks=d['blocks'];check(d['block_count']==len(blocks)==count,'block manifest count')
            check(all(d[k] is False for k in ('syn01_executed','physical_authorized','scientific_acceptance','independent_review','preregistered')) and d['syn01_generated']==d['syn01_evaluated']==0,'scope')
            semantic=blocks if i>=3 else [{**b,'prediction':{k:v for k,v in b['prediction'].items() if k!='optimization'}} for b in blocks]
            check(digest(semantic)==d['semantic_sha256']==sha,'semantic commitment')
            rows=[audit_block(i,b) for b in blocks]
            ids=[j for r in rows for j in r['ids']];check(len(ids)==len(set(ids))==count*34 and not global_ids.intersection(ids),'corpus source identity');global_ids.update(ids)
            check(len(set(r['case_ref'] for r in rows))==count,'unique blocks')
            fac=rows if i==1 else ([r for r in rows if r['factors'].get('kind')=='factorial'] if i>=3 else rows[:216]);names=list(rows[0]['metrics'])
            s={'id':d['id'],'file':name,'blocks':count,'rows':count*34,'final':count*8,'reference_available':sum(r['references'] for r in rows),'arm_query_slots_audited':count*8*len(names),'semantic_sha256':sha,'factorial_or_full_blocks':len(fac),'metrics':group(fac,names)}
            if i==1: s['conditions']={k:group(rows[j*4:j*4+4],('A000','A111')) for j,k in enumerate(('clean','mixed_independent','shared_error','missing_witness','unchanged_shared'))}
            if i==3:
                known=[r for r in fac if r['factors']['true_lambda'] in ('0','1/2') and r['factors']['available'] and r['factors']['assumption']=='known'];s['qualified_known']=group(known,('B2','B3','B4'))
                s['challenge_decisive_wrong']=sum(r['score']['decisive_state_correct'] is False for r in rows if r['factors']['kind']=='wrong_coupling')
            if i>=4:
                p='B6' if i==4 else 'P3';k='qualification' if i==4 else 'support';s['challenge_false_accept']=sum(r['score']['metrics'][p][k]['accepted_outside_joint_truth'] for r in rows if r['factors']['kind']!='factorial')
            studies.append(s)
        pre=json.loads(z.read('preflight.json'));check(pre['full_grid_executed'] is False and pre['execution_admission']=='HOLD' and pre['generated_observations']==pre['fitted_models']==pre['evaluated_queries']==0,'SYN-01 preflight scope')
    return {'scope':'CUMULATIVE_RECEIPT_ARITHMETIC_AUDIT_ONLY','zip_sha256':ZIP_HASH,'zip_bytes':len(raw),'files':files,'studies':studies,'totals':{k:sum(r[k] for r in studies) for k in ('blocks','rows','final','reference_available','arm_query_slots_audited')},'syn01_executed':False,'independent_review':False,'new_experiment_executed':False}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('zip');p.add_argument('--output',required=True);a=p.parse_args()
    r=audit(a.zip)
    with Path(a.output).open('x',encoding='utf-8') as f:json.dump(r,f,indent=2,sort_keys=True);f.write('\n')
    print(json.dumps({'status':'PASS','totals':r['totals'],'studies':[{k:v for k,v in s.items() if k!='metrics'} for s in r['studies']]},indent=2))
