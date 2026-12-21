"""Local-only benchmark; generates synthetic IMU samples; no hardware sampling."""
from pathlib import Path
import argparse,csv,io,json,os,platform,subprocess,time
p=argparse.ArgumentParser();p.add_argument('--seconds',type=int,default=300);p.add_argument('--hz',type=int,default=20)
a=p.parse_args()
if not 10<=a.seconds<=1800 or not 5<=a.hz<=500:p.error('bounds: 10..1800 s, 5..500 Hz')
root=Path(__file__).resolve().parents[1]
binary=root/'build/pony_imu_replay'
if not binary.is_file():p.error('run make first')
f=io.StringIO();w=csv.writer(f,lineterminator='\n');w.writerow('t_s,ax_g,ay_g,az_g,gx_dps,gy_dps,gz_dps,stationary'.split(','))
for i in range(a.seconds*a.hz):
    rest=int(i<8*a.hz or (i//a.hz)%10<5)
    w.writerow((i/a.hz,0,0,1,.1,-.15,.3+(0 if rest else 10),rest))
t=time.perf_counter();r=subprocess.run([str(binary),str(a.hz)],input=f.getvalue(),text=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE);seconds=time.perf_counter()-t
if r.returncode:raise SystemExit(r.stderr)
data={'synthetic_only':True,'machine':platform.machine(),'cpu_count_logical':os.cpu_count(),'samples_input':a.seconds*a.hz,'nominal_hz':a.hz,'wall_s':round(seconds,6),'input_samples_per_second':round(a.seconds*a.hz/seconds,1),'real_time_multiple':round(a.seconds/seconds,1),'note':'Includes text I/O; not hardware capture latency, CPU quota, or Pi 4 performance guarantee'}
print(json.dumps(data,indent=2))
