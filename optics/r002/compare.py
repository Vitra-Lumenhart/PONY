"""Paired R001/R002 analysis. No measured data."""
import csv,gzip,json,collections,statistics,math,sys
from pathlib import Path
p=Path(__file__).resolve().parent
old=Path(sys.argv[1]) if len(sys.argv)>1 else p.parent/'r001'/'optical_atlas.csv.gz'
def read(path):
 with gzip.open(path,'rt') as f:return {(int(r['view_id']),r['led_id']):r for r in csv.DictReader(f)}
a=read(old);b=read(p/'optical_atlas.csv.gz')
keys=('azimuth_deg','elevation_deg','roll_deg','distance_m','focal_mm','focus_m','f_number')
assert len(a)==4096*18 and len(b)==4096*20 and a.keys()<=b.keys()
assert all(all(a[k][x]==b[k][x] for x in keys) for k in a)
trans=collections.Counter(); chtrans=collections.Counter();shift=[];chshift=[];before=collections.Counter();after=collections.Counter();extra=collections.Counter();perview=collections.defaultdict(list)
for k,r in b.items():
 for name in ('u_norm','v_norm','depth_m','cos_emission','relative_flux','coc_px_1920'):assert math.isfinite(float(r[name]))
 perview[k[0]].append(r)
 if k not in a:extra[r['reason']]+=1;continue
 x=a[k];before[x['reason']]+=1;after[r['reason']]+=1
 tr=(x['reason'],r['reason']);trans[tr]+=1
 chest='RGB chest' in k[1]
 if chest:chtrans[tr]+=1
 if x['visible']=='1' and r['visible']=='1':
  value=math.hypot((float(x['u_norm'])-float(r['u_norm']))*1920,(float(x['v_norm'])-float(r['v_norm']))*1080)
  shift.append(value)
  if chest:chshift.append(value)
def stats(seq):
 s=sorted(seq);return dict(n=len(s),median_px=statistics.median(s),p95_px=s[int(.95*(len(s)-1))],max_px=max(s))
def table(c):return [{'r001':x,'r002':y,'n':n} for (x,y),n in sorted(c.items())]
views=collections.Counter()
for rows in perview.values():
 vis=[r for r in rows if r['visible']=='1'];ch=[r for r in vis if 'RGB chest' in r['led_id']]
 # Count candidates, not sufficient pose geometry.
 views['at_least_one_chest']+=bool(ch)
 views['at_least_four_total_sites']+=len(vis)>=4
 views['chest_and_nonchest']+=bool(ch and len(vis)>len(ch))
result=dict(note='Synthetic paired study, estimated geometry, same camera draws. Not actual detector performance.',views=4096,common_rows=len(a),r002_rows=len(b),r001_state_counts=before,r002_common_state_counts=after,r002_new_ethernet_states=extra,
 changed_classifications=sum(n for (x,y),n in trans.items() if x!=y),chest_changed_classifications=sum(n for (x,y),n in chtrans.items() if x!=y),paired_classifications=table(trans),chest_classifications=table(chtrans),
 both_visible_projection_shift_all=stats(shift),both_visible_projection_shift_chest=stats(chshift),candidate_visibility_by_view=views)
(p/'comparison.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
