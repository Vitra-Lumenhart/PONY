"""Local index query or integrity check. Standard library only."""
import json,sys,sqlite3
from pathlib import Path
root=Path(__file__).resolve().parent
def read(path):return json.loads((root/path).read_text())
data=read('catalog/catalog.json')
issues=data['diagnostics']
def verify():
    db=sqlite3.connect((root/'catalog/parts.sqlite').as_uri()+'?mode=ro',uri=True)
    assert db.execute('pragma integrity_check').fetchone()==('ok',)
    assert not db.execute('pragma foreign_key_check').fetchall()
    records=[json.loads(line) for line in (root/'records.jsonl').read_text().splitlines()]
    assert len(records)==len(data['parts'])+len(issues)
    assert set(issues)=={'Q'+str(i) for i in range(1,22)}
    assert {r['id'] for r in read('atlas/atlas.json')}==set(data['atlas'])
    for k,p in data['parts'].items():
        assert all(i in data['posters'] for i in p['posters'])
        assert all(i in data['atlas'] for i in p['atlas'])
        routes=set(db.execute('select issue,relation from routes where part=?',(k,)))
        assert routes and routes=={(i,'direct') for i in p['faq']}|{(i,'context') for i in p['context']}
        assert all(k in issues[i]['parts'] for i in p['faq'])
    for k,q in issues.items():
        assert q['source'].startswith(read('manifest.json')['faq']+'#'+k.lower()+'-')
        assert all(k in data['parts'][i]['faq'] for i in q['parts'])
    assert issues['Q16']['parts'][:3]==['US','D0','D1']
    assert 'Q14' in data['parts']['SND']['faq'] and 'Q13' in data['parts']['AUDIO']['faq']
    assert 'Q18' in data['parts']['IMU']['faq'] and 'Q18' in data['parts']['RGB']['faq']
    print('Verified',len(records),'records and',db.execute('select count(*) from routes').fetchone()[0],'routes')
if __name__=='__main__':
    term=' '.join(sys.argv[1:]).strip().casefold()
    if term=='--verify':verify();sys.exit()
    if not term:sys.exit('Use a part, symptom, port or FAQ number. Example: python3 lookup.py GPIO17')
    found=set()
    for k,p in data['parts'].items():
        if term in ' '.join([k,p['name'],p['aliases'],p['interface'],*p['objects']]).casefold():
            print(k,p['name'],p['interface'],p['address'],'direct',*p['faq'],'context',*p['context'])
            found.update(p['faq']+p['context'])
    for k,q in issues.items():
        if k in found or k.casefold()==term or term in (q['keywords']+' '+q['title']).casefold():
            print(k,q['title'],q['source']);found.add(k)
    if not found:sys.exit('No indexed match')
