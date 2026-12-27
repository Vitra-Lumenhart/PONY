import json, pathlib, subprocess, tempfile
exe=pathlib.Path(__file__).resolve().with_name('coi')
with tempfile.TemporaryDirectory() as d:
 def run(commands,*args):
  result=subprocess.run([exe,*args],input=commands+'\n',text=True,capture_output=True,cwd=d,check=True)
  return result.stdout,[json.loads(line) for line in result.stdout.splitlines() if line.startswith('{')]
 s,r=run('run 60')
 assert len(r)==60 and sum('Y8x4' in x for x in r)==30
 assert [x['seq'] for x in r if 'luma_photo' in x]==[1,31]
 for i,row in enumerate(r):
  for j,k in enumerate('RAG'):
   p=row['centroids'][k]
   assert (p['x'],p['y'])==(8.5+j*20+2*(i%4),8.5+j*8)
 s,r=run('begin\nset rag 0\nset ir 1\ncommit\nstatus\nbegin\nset photo 0\nset rag 0\ncommit\nrun 1')
 assert 'ERR aborted' in s and 'rag=1' in s and 'centroids' not in r[0] and 'luma_photo' not in r[0]
 file=pathlib.Path(d)/'input'
 file.write_bytes(bytes([90]*32+[128]*16+[1]))
 s,r=run('set photo 0\nrun 2',file,'8','4')
 assert 'ERR truncated' in s and r[0]['Y8x4']==[90]*32 and not any(r[0]['centroids'].values())
 print('PASS synthetic 60 frames / 30 grids / 2 photos / 180 centroids; transaction and NV12 checks passed')
