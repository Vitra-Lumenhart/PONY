import csv, io, math, pathlib, subprocess, unittest
from pony.imu_contract import FrameMap,decode_raw
from pony.vision import blobs
from pony.known_fields import Fingerprint,compare
from pony.optical_basis import load_view,basis,combine
ROOT=pathlib.Path(__file__).resolve().parents[1]
def replay(rows):
    lines='t_s,ax_g,ay_g,az_g,gx_dps,gy_dps,gz_dps,stationary\n'+''.join(','.join(map(str,x))+'\n' for x in rows)
    return subprocess.run([str(ROOT/'build/pony_imu_replay'),'20'],input=lines,capture_output=True,text=True)
def scenario():
    # Known 60-degree yaw increment after initial calibration and converged startup.
    # All data synthetic: underlying gyro bias +0.1,-0.15,+0.3 dps.
    return [(i/20,0,0,1,.1,-.15,.3+(30 if 160<=i<200 else 0),int(not 160<=i<200)) for i in range(280)]
class OfflineTests(unittest.TestCase):
    def test_frame(self):
        self.assertEqual(FrameMap((2,-1,3)).apply((1,2,3)),(2,-1,3))
        with self.assertRaises(ValueError):FrameMap((2,1,3))
        a,g=decode_raw((0,0,16384),(164,0,0),frame=FrameMap((1,2,3)),
                       acc_lsb_per_g=(16384,)*3,gyro_lsb_per_dps=(16.4,)*3)
        self.assertEqual(a,(0,0,1));self.assertAlmostEqual(g[0],10)
    def test_yaw_relative(self):
        p=replay(scenario());self.assertEqual(p.returncode,0,p.stderr)
        data=list(csv.DictReader(io.StringIO(p.stdout)));last=data[-1]
        self.assertAlmostEqual(float(last['yaw_relative_deg']),60,delta=1.0)
        self.assertEqual(last['yaw_absolute_observable'],'0')
        self.assertEqual(last['startup'],'0')
        self.assertAlmostEqual(float(last['roll_deg']),0,delta=.1)
        self.assertAlmostEqual(float(last['pitch_deg']),0,delta=.1)
        self.assertAlmostEqual(sum(float(last[k])**2 for k in ('qw','qx','qy','qz')),1,delta=.01)
    def test_timestamp_gap(self):
        rows=scenario();rows[80]=(9.,*rows[80][1:])
        self.assertNotEqual(replay(rows).returncode,0)
    def test_rest_gate(self):
        rows=scenario();rows[1]=(rows[1][0],*rows[1][1:-1],0)
        self.assertNotEqual(replay(rows).returncode,0)
    def test_field(self):
        cells=[Fingerprint('pose_A',{'A':(-40,3),'B':(-70,3)}),Fingerprint('pose_B',{'A':(-70,3),'B':(-40,3)})]
        self.assertEqual(compare({'A':-41,'B':-69},cells)['pose_label'],'pose_A')
        self.assertEqual(compare({'A':-55,'B':-55},cells)['status'],'abstain')
        self.assertEqual(compare({'A':-100,'B':-100},cells)['status'],'abstain')
        self.assertEqual(compare({'A':-41},cells)['status'],'abstain')
    def test_vision(self):
        image=bytearray(6*4*3)
        for x,y,v in [(1,1,200),(2,1,240),(5,3,220)]:
            image[3*(y*6+x)]=v
        b=blobs(image,6,4)
        self.assertEqual(len(b),1)
        self.assertEqual(b[0]['pixels'],2)
        self.assertAlmostEqual(b[0]['centroid_px'][0],(200+480)/440)
        self.assertIsNone(b[0]['emitter_id'])
        self.assertEqual(blobs(image,6,4,channel=1),[])
    def test_basis(self):
        atlas=ROOT/'optics/r001/optical_atlas.csv.gz'
        cols=basis(load_view(atlas,3))
        self.assertEqual(len(cols),33)
        self.assertTrue(any(sum(c['sensor_rgb_per_unit'])>0 for c in cols))
        a=combine(cols,[.25]*33);b=combine(cols,[.5]*33)
        for key in a:
            for x,y in zip(a[key],b[key]):self.assertAlmostEqual(x*2,y)
        self.assertTrue(all(math.isfinite(v) for item in b.values() for v in item))
        self.assertTrue(all(c['visibility']=='visible' or c['sensor_rgb_per_unit']==[0.,0.,0.] for c in cols))
if __name__=='__main__':unittest.main()
