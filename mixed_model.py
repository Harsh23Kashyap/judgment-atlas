"""Profile a Gaussian random-intercept likelihood using covariance blocks."""
import math
import numpy as np
from scipy.optimize import minimize_scalar
NAMES=['Intercept','PublicWIFI','VPNEncrypted','VPNUnencrypted','TransactionF','PasswordWeak','TimerYes']

def design(rows):
    x=np.array([[1,r['Network']=='PublicWIFI',r['Network']=='VPNEncrypted',r['Network']=='VPNUnencrypted',r['Transaction']=='F',r['Password']=='weak',r['Timer']=='yes'] for r in rows],dtype=float)
    return x

def fit(rows,reml=False,null=False):
    rows=[r for r in rows if r['OverallRating'] is not None]
    X=design(rows);X=X[:,:1] if null else X
    y=np.array([r['OverallRating'] for r in rows],dtype=float)
    groups={key:np.array([i for i,r in enumerate(rows) if r['ID']==key]) for key in sorted({r['ID'] for r in rows})}
    n,p=X.shape;df=n-p if reml else n
    def solve(logratio,details=False):
        ratio=math.expm1(logratio);wx=X.copy();wy=y.copy();ld=0.
        for inds in groups.values():
            size=len(inds);c=ratio/(1+size*ratio)
            wx[inds]-=c*X[inds].sum(axis=0);wy[inds]-=c*y[inds].sum();ld+=math.log1p(size*ratio)
        gram=X.T@wx;beta=np.linalg.solve(gram,X.T@wy)
        residual=y-X@beta;weighted=residual.copy()
        for inds in groups.values():weighted[inds]-=ratio/(1+len(inds)*ratio)*residual[inds].sum()
        rss=float(residual@weighted);scale=rss/df
        sign,lg=np.linalg.slogdet(gram);assert sign>0 and scale>0
        nll=.5*(df*(math.log(2*math.pi)+1+math.log(scale))+ld+(lg if reml else 0))
        if details:return dict(beta=beta.tolist(),standard_errors=np.sqrt(np.diag(np.linalg.inv(gram))*scale).tolist(),subject_variance=ratio*scale,residual_variance=scale,variance_ratio=ratio,log_likelihood=-nll,rows=n,participants=len(groups),reml=reml,null=null)
        return nll
    grid=np.linspace(0,math.log1p(1e6),129);values=[solve(float(v)) for v in grid];best=int(np.argmin(values));choices=[(values[0],0.),(values[-1],float(grid[-1]))]
    lo,hi=float(grid[max(0,best-1)]),float(grid[min(128,best+1)])
    if hi>lo:
        result=minimize_scalar(solve,bounds=(lo,hi),method='bounded',options={'xatol':1e-12,'maxiter':500});choices.append((float(result.fun),float(result.x)))
    value,position=min(choices);out=solve(position,True);out['optimizer']='129point profile grid + bounded local scalar optimization + endpoints';out['at_upper_bound']=position>=float(grid[-1])-1e-6
    return out
