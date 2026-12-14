"""Fetch the two public author-linked CSVs and require their frozen hashes."""
import hashlib,json,urllib.request
from pathlib import Path
R=Path(__file__).resolve().parent
SOURCES={
 'MITMDataFile.csv':{'url':'https://www.cs.cmu.edu/~hhibshi/RE15Data/MITMDataFile.csv','sha256':'03295244f84b5b5e8096f8f64293bf168ce0df673cfa1c84c2c1b74154fa5227'},
 'PacDataFile.csv':{'url':'https://www.cs.cmu.edu/~hhibshi/RE15Data/PacDataFile.csv','sha256':'d7a776edd0dd3baa3ba322dcced7f92a31eaad97c3623273d6f112f029d80988'}
}
def main():
    dest=R/'sources';dest.mkdir(exist_ok=True)
    for name,metadata in SOURCES.items():
        path=dest/name
        if path.exists():body=path.read_bytes()
        else:
            with urllib.request.urlopen(metadata['url'],timeout=45) as response:body=response.read()
        assert hashlib.sha256(body).hexdigest()==metadata['sha256'],f'{name}: source changed; do not continue or silently update hash'
        if not path.exists():path.write_bytes(body)
    print('Both original author-linked CSV hashes verified; no authentication or outreach.')
if __name__=='__main__':main()
