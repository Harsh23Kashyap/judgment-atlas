"""Post-collection independent resampling audit, without changing frozen analyses."""
import csv,json,random
from pathlib import Path
R=Path(__file__).resolve().parent

def percentile(values,q):
    ordered=sorted(values);pos=(len(ordered)-1)*q;lo=int(pos);hi=min(lo+1,len(ordered)-1)
    return ordered[lo]+(pos-lo)*(ordered[hi]-ordered[lo])
def main():
    report=json.loads((R/'analysis/results.json').read_text());checks=0
    for d in report['datasets'].values():
        with (R/'sources'/d['source']).open(newline='') as f:rows=[{k.strip():v.strip() for k,v in r.items()} for r in csv.DictReader(f)]
        groups={}
        for row in rows:groups.setdefault(row['ID'],{})[row['Network']]=row['OverallRating']
        for c in d['contrasts']:
            differences=[]
            for key in sorted(groups):
                group=groups[key];a,b=group[c['network']],group['EmpNetwork']
                if a and b:differences.append(int(a=='-1')-int(b=='-1'))
            rng=random.Random(731);n=len(differences);replicates=[]
            for _ in range(4000):replicates.append(sum(differences[int(rng.random()*n)] for _ in range(n))/n)
            expected=[percentile(replicates,.025),percentile(replicates,.975)]
            assert expected==c['inadequacy']['bootstrap_percentile95'];checks+=1
    out={'passed':True,'contrasts':checks,'replicates_per_contrast':4000,'scope':'Post-collection independent check of declared resampling and percentile interpolation; does not remedy missingness or degenerate zero-difference bootstrap'}
    (R/'analysis/bootstrap-check.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
if __name__=='__main__':main()
