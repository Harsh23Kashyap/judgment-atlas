"""Reproduce available-case models and bound paired perceived-adequacy contrasts."""
import hashlib,itertools,json,random
from collections import Counter
from fractions import Fraction
from pathlib import Path
import numpy as np
from data_io import load,NETWORKS
from mixed_model import fit,NAMES
R=Path(__file__).resolve().parent

def interval(value,indicator):
    if value is None:return (0,1) if indicator else (-1,1)
    val=int(value==-1) if indicator else value
    return val,val

def contrast(groups,network):
    pairs=[{r['Network']:r['OverallRating'] for r in group} for group in groups.values()]
    out={'network':network,'reference':'EmpNetwork','participants':len(pairs)}
    for name,indicator in [('inadequacy',True),('numeric_rating',False)]:
        lower=upper=0;complete=[]
        for pair in pairs:
            a,b=pair[network],pair['EmpNetwork'];la,ua=interval(a,indicator);lb,ub=interval(b,indicator)
            lower+=la-ub;upper+=ua-lb
            if a is not None and b is not None:complete.append(int(a==-1)-int(b==-1) if indicator else a-b)
        out[name]={'lower':lower/len(pairs),'upper':upper/len(pairs),'lower_fraction':str(Fraction(lower,len(pairs))),'upper_fraction':str(Fraction(upper,len(pairs))),'complete_pairs':len(complete),'complete_pair_mean':sum(complete)/len(complete) if complete else None}
        if indicator and complete:
            rng=random.Random(731);draws=[sum(rng.choices(complete,k=len(complete)))/len(complete) for _ in range(4000)]
            out[name]['bootstrap_percentile95']=np.quantile(draws,[.025,.975],method='linear').tolist()
            out[name]['bootstrap_seed']=731
    return out

def main():
    for name,digest in json.loads((R/'seal.json').read_text()).items():assert hashlib.sha256((R/name).read_bytes()).hexdigest()==digest,name
    data=load();report={'scope':'Historical survey perceptions; complete-case reproduction and finite-cohort completion bounds, not security effectiveness','datasets':{}}
    for threat,d in data.items():
        rows=d['rows'];observed=[r for r in rows if r['OverallRating'] is not None]
        counts=Counter(r['OverallRating'] for r in rows)
        full=fit(rows);null=fit(rows,null=True);reml=fit(rows,reml=True)
        lr=2*(full['log_likelihood']-null['log_likelihood']);x=lr/2;p=__import__('math').exp(-x)*(1+x+x*x/2)
        cells=[]
        for network,transaction,password,timer in itertools.product(NETWORKS,['E','F'],['strong','weak'],['no','yes']):
            group=[r for r in rows if r['Network']==network and r['Transaction']==transaction and r['Password']==password and r['Timer']==timer];c=Counter(r['OverallRating'] for r in group)
            cells.append(dict(network=network,transaction=transaction,password=password,timer=timer,total=len(group),inadequate=c[-1],adequate=c[0],excessive=c[1],unknown=c[None]))
        report['datasets'][threat]=dict(source=d['source'],sha256=d['sha256'],rows=len(rows),participants=len(d['groups']),observed_overall=len(observed),unknown_overall=counts[None],category_counts=dict(inadequate=counts[-1],adequate=counts[0],excessive=counts[1]),models=dict(names=NAMES,ml_full=full,ml_null=null,reml_full=reml,likelihood_ratio=lr,degrees_of_freedom=6,p_value=p),contrasts=[contrast(d['groups'],n) for n in NETWORKS[1:]],cells=cells)
    (R/'analysis').mkdir(exist_ok=True);(R/'analysis/results.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print('Saved two source-bound reproductions and six paired completion-bound contrasts; original IDs omitted from report.')
if __name__=='__main__':main()
