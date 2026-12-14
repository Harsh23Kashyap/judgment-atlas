"""Acquire checksum-bound public sources and reproduce in a temporary workspace."""
import hashlib,json,os,shutil,subprocess,sys,tempfile
from pathlib import Path
R=Path(__file__).resolve().parent

def close(a,b,tolerance=1e-6):
    if isinstance(a,dict):
        assert set(a)==set(b)
        for key in a:close(a[key],b[key],tolerance)
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):close(x,y,tolerance)
    elif isinstance(a,float):assert abs(a-b)<=tolerance,(a,b)
    else:assert a==b,(a,b)

def main():
    seals=json.loads((R/'seal.json').read_text())
    for name,digest in seals.items():assert hashlib.sha256((R/name).read_bytes()).hexdigest()==digest,name
    with tempfile.TemporaryDirectory(prefix='judgment-atlas-') as td:
        dest=Path(td)
        for name in [*seals,'seal.json','check_bootstrap.py']:shutil.copy2(R/name,dest/name)
        # Fresh author-hosted acquisition; raw participant files never enter the release tree.
        env={**os.environ,'OPENBLAS_NUM_THREADS':'1','VECLIB_MAXIMUM_THREADS':'1'}
        for script in ['acquire.py','study.py','check.py','independent_models.py','check_bootstrap.py']:
            subprocess.run([sys.executable,script],cwd=dest,env=env,check=True)
        expected=json.loads((R/'analysis/results.json').read_text());fresh=json.loads((dest/'analysis/results.json').read_text());close(expected,fresh)
        refs=json.loads((dest/'analysis/independent-models.json').read_text());assert refs['passed'],refs
        for threat,d in expected['datasets'].items():
            # Bound endpoints, counts and source identity are exact; fitted numerical models use1e-6 portability tolerance.
            for key in ['source','sha256','rows','participants','observed_overall','unknown_overall','category_counts','contrasts','cells']:assert d[key]==fresh['datasets'][threat][key],(threat,key)
        report={'passed':True,'frozen_files':len(seals),'raw_files_reacquired_and_hash_checked':2,'independent_models':len(refs['models']),'model_tolerance':1e-6,'counts_bounds_bootstrap_exact':True,'saved_science_unchanged':True}
        (R/'PORTABILITY_REPORT.json').write_text(json.dumps(report,indent=2)+'\n')
    print('Fresh source acquisition and isolated reproduction passed. Counts/bounds exact; models agree within1e-6.')
if __name__=='__main__':main()
