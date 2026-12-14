"""Read the source domains without recoding blank ratings."""
import csv,hashlib
from collections import defaultdict
from pathlib import Path
from acquire import SOURCES
R=Path(__file__).resolve().parent
NETWORKS=['EmpNetwork','PublicWIFI','VPNEncrypted','VPNUnencrypted']
OUTCOMES=['OverallRating','NetworkRating','ConnRating','PWRating','TimerRating']

def load():
    data={}
    for name,meta in SOURCES.items():
        path=R/'sources'/name;assert hashlib.sha256(path.read_bytes()).hexdigest()==meta['sha256'],name
        with path.open(newline='',encoding='utf-8-sig') as f:rows=[{k.strip():v.strip() for k,v in row.items()} for row in csv.DictReader(f)]
        groups=defaultdict(list)
        for row in rows:
            assert row['ID'] and row['Network'] in NETWORKS
            assert row['Transaction'] in ['E','F'] and row['Password'] in ['strong','weak'] and row['Timer'] in ['no','yes']
            row['Score']=int(row['Score']);assert 0<=row['Score']<=10
            for col in OUTCOMES:
                v=row[col];row[col]=None if v=='' else int(v)
                assert row[col] is None or row[col] in ([-1,0,1] if col=='OverallRating' else [1,2,3,4,5]),(name,col,v)
            groups[row['ID']].append(row)
        for key,group in groups.items():
            assert len(group)==4 and sorted(r['Network'] for r in group)==sorted(NETWORKS),(name,'duplicate or missing network',key)
            for col in ['Transaction','Password','Timer','Score']:assert len({r[col] for r in group})==1,(name,'conflicting assigned factor',col)
        data['MITM' if name.startswith('MITM') else 'Packet']={'rows':rows,'groups':dict(sorted(groups.items())),'source':name,'sha256':meta['sha256']}
    return data
