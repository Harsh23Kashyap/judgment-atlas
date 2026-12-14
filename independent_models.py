"""Predeclared independent MixedLM and dense covariance reference checks."""
import json,warnings
from pathlib import Path
import numpy as np
from statsmodels.regression.mixed_linear_model import MixedLM
from data_io import load
from mixed_model import design
R=Path(__file__).resolve().parent

def main():
    saved=json.loads((R/'analysis/results.json').read_text());data=load();results=[]
    for threat,d in data.items():
        rows=[r for r in d['rows'] if r['OverallRating'] is not None];X=design(rows);y=np.array([r['OverallRating'] for r in rows],float);groups=np.array([r['ID'] for r in rows]);same=groups[:,None]==groups[None,:]
        dense=[]
        for ratio in [0,.5,2]:
            V=np.eye(len(rows))+ratio*same;dense_wx=np.linalg.solve(V,X);dense_wy=np.linalg.solve(V,y);block_x=X.copy();block_y=y.copy()
            for key in sorted(set(groups)):
                ids=np.flatnonzero(groups==key);c=ratio/(1+len(ids)*ratio);block_x[ids]-=c*X[ids].sum(axis=0);block_y[ids]-=c*y[ids].sum()
            error=max(float(np.max(np.abs(dense_wx-block_x))),float(np.max(np.abs(dense_wy-block_y))));assert error<1e-10;dense.append(dict(ratio=ratio,max_difference=error))
        for reml,null,label in [(False,False,'ml_full'),(False,True,'ml_null'),(True,False,'reml_full')]:
            old=saved['datasets'][threat]['models'][label];exog=X[:,:1] if null else X
            try:
                with warnings.catch_warnings(record=True) as captured:
                    warnings.simplefilter('always');fitted=MixedLM(y,exog,groups).fit(reml=reml,method='powell',maxiter=2000,disp=False)
                beta=float(np.max(np.abs(np.asarray(fitted.fe_params)-old['beta'])));ll=abs(float(fitted.llf)-old['log_likelihood'])
                results.append(dict(threat=threat,model=label,converged=bool(fitted.converged),max_beta_difference=beta,log_likelihood_difference=ll,warnings=[str(w.message) for w in captured],passed=bool(fitted.converged) and beta<1e-5 and ll<1e-5,dense_covariance=dense))
            except Exception as error:results.append(dict(threat=threat,model=label,passed=False,error_type=type(error).__name__,error=str(error),dense_covariance=dense))
    (R/'analysis/independent-models.json').write_text(json.dumps(dict(passed=all(r['passed'] for r in results),models=results),indent=2)+'\n');print('Independent model reference:',sum(r['passed'] for r in results),'/',len(results),'passed; no result-selective retry.')
if __name__=='__main__':main()
