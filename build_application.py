"""Post-result matched-transition projection for the review application."""
import itertools,json
from pathlib import Path
from data_io import load,NETWORKS
R=Path(__file__).resolve().parent

def main():
    result=json.loads((R/'analysis/results.json').read_text());data=load();transitions=[]
    categories=[-1,0,1,None]
    for threat,d in data.items():
        for transaction,password,timer,target in itertools.product(['E','F'],['strong','weak'],['no','yes'],NETWORKS[1:]):
            groups=[g for g in d['groups'].values() if g[0]['Transaction']==transaction and g[0]['Password']==password and g[0]['Timer']==timer]
            matrix=[[0]*4 for _ in range(4)]
            for group in groups:
                by={r['Network']:r['OverallRating'] for r in group};a,b=by['EmpNetwork'],by[target];matrix[categories.index(a)][categories.index(b)]+=1
            transitions.append(dict(threat=threat,transaction=transaction,password=password,timer=timer,target=target,participants=len(groups),matrix=matrix))
    result['transitions']=transitions
    result['projection_scope']='Matched transition counts added after primary results for the application; no new primary finding. Aggregate cells only, no IDs or original participant rows.'
    result['paper_reference']={'names':['Intercept','PublicWIFI','VPNEncrypted','VPNUnencrypted','TransactionF','PasswordWeak','TimerYes'],'MITM':[-.24,-.50,.03,-.24,-.03,.06,.14],'Packet':[.10,-.03,.10,-.04,-.02,-.05,.03],'paper_likelihood_ratio':{'MITM':142.2,'Packet':20.4},'archived_script_likelihood_ratio':{'MITM':142.18,'Packet':19.822},'source':'Physical page5 TableIII and text; archived example R output; rounded references, not raw original model objects'}
    (R/'site').mkdir(exist_ok=True);(R/'site/data.json').write_text(json.dumps(result,separators=(',',':'),allow_nan=False)+'\n')
    print('Projected64vignettecells and48matched transition matrices, without IDs or participant rows.')
if __name__=='__main__':main()
