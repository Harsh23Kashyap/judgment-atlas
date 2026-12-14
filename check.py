"""Independently recount released-data aggregates and verify bound endpoints."""
import csv,hashlib,itertools,json
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parent

def main():
    report=json.loads((R/'analysis/results.json').read_text());checked=0;cells_checked=0
    for threat,d in report['datasets'].items():
        path=R/'sources'/d['source'];assert hashlib.sha256(path.read_bytes()).hexdigest()==d['sha256']
        with path.open(newline='') as f:rows=[{k.strip():v.strip() for k,v in row.items()} for row in csv.DictReader(f)]
        grouped=defaultdict(dict)
        for r in rows:grouped[r['ID']][r['Network']]=None if not r['OverallRating'] else int(r['OverallRating'])
        assert d['rows']==len(rows) and d['participants']==len(grouped)
        assert d['unknown_overall']==sum(not r['OverallRating'] for r in rows)
        for c in d['cells']:
            subset=[r for r in rows if all(r[k.title() if k!='network' else 'Network']==c[k] for k in ['network','transaction','password','timer'])]
            cnt=Counter(r['OverallRating'] for r in subset)
            assert c['total']==len(subset) and c['unknown']==cnt[''] and c['inadequate']==cnt['-1'] and c['adequate']==cnt['0'] and c['excessive']==cnt['1'];cells_checked+=1
        for contrast in d['contrasts']:
            for kind in ['inadequacy','numeric_rating']:
                endpoints=[]
                for endpoint in ['min','max']:
                    differences=[]
                    for group in grouped.values():
                        a,b=group[contrast['network']],group['EmpNetwork']
                        if kind=='inadequacy':
                            a=(0 if endpoint=='min' else 1) if a is None else int(a==-1)
                            b=(1 if endpoint=='min' else 0) if b is None else int(b==-1)
                        else:
                            a=(-1 if endpoint=='min' else 1) if a is None else a
                            b=(1 if endpoint=='min' else -1) if b is None else b
                        differences.append(a-b)
                    endpoints.append(sum(differences)/len(grouped))
                assert endpoints==[contrast[kind]['lower'],contrast[kind]['upper']]
                valid=[(g[contrast['network']],g['EmpNetwork']) for g in grouped.values() if g[contrast['network']] is not None and g['EmpNetwork'] is not None]
                assert len(valid)==contrast[kind]['complete_pairs']
                mean=sum((int(a==-1)-int(b==-1)) if kind=='inadequacy' else a-b for a,b in valid)/len(valid)
                assert mean==contrast[kind]['complete_pair_mean'];checked+=1
    toy_states=0;completions=0
    for n in range(1,5):
        for state in itertools.product([0,1,None],repeat=2*n):
            missing=[i for i,v in enumerate(state) if v is None];values=[]
            for assignment in itertools.product([0,1],repeat=len(missing)):
                filled=list(state)
                for i,v in zip(missing,assignment):filled[i]=v
                values.append(sum(filled[2*i]-filled[2*i+1] for i in range(n)));completions+=1
            low=sum((0 if state[2*i] is None else state[2*i])-(1 if state[2*i+1] is None else state[2*i+1]) for i in range(n))
            high=sum((1 if state[2*i] is None else state[2*i])-(0 if state[2*i+1] is None else state[2*i+1]) for i in range(n))
            assert min(values)==low and max(values)==high;toy_states+=1
    out=dict(passed=True,contrasts_checked=checked,cells_checked=cells_checked,toy_states=toy_states,exhaustive_completions=completions,scope='Finite-cohort bounds and observed counts, not a missingness-mechanism or security certification')
    (R/'analysis/check.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
if __name__=='__main__':main()
