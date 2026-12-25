import tempfile,os,time,unittest
from types import SimpleNamespace
from pathlib import Path
import numpy as np
from PIL import Image
from pose import Neck,Timeline,android,rot,transform
from pony_sensor import PiDog
from light import Field,fit
from client import tick,slot,replay

class Tests(unittest.TestCase):
    def test_rig(self):
        n = Neck()
        p = np.array([.07795883,.00050008,.15210524])
        zero = n.eye([0,0,0])[:3,3]
        for y in (-.3,0,.3):
            expected = p+rot([0,0,1],y)@(zero-p)
            np.testing.assert_allclose(n.eye([0,0,y])[:3,3],expected,atol=2e-6)
        for j in ([.1,0,0],[0,.1,0]):
            self.assertGreater(np.linalg.norm(n.eye(j)[:3,3]-zero),.001)

    def test_imu(self):
        dog=SimpleNamespace(accData=[0,0,16384],gyroData=[0,0,0])
        pi=PiDog('synthetic',np.eye(3),1,1/16384,[0,0,0])
        for i in range(501):
            if i>400:dog.gyroData=[0,0,30]
            pi.sample(dog,i*.01,[0,0,0],True)
        row=pi.sniff(4.995,np.ones((90,160,3),np.uint8),[100,100,80,45],5000)
        self.assertAlmostEqual(row['pose'][1][0],.5,delta=.02)
        self.assertEqual(len(row['arrows']),144)
        with self.assertRaises(ValueError):pi.poses.exposure(9)

    def test_phone(self):
        h=Timeline()
        for i in range(3):
            android(h,dict(clock='android.elapsedRealtimeNanos',ns=i*10000000,
                           wxyz=[(-1)**i,0,0,0]),[0,0,0],i<2)
        np.testing.assert_allclose(h.exposure(.005),Neck().eye([0,0,0]))
        with self.assertRaises(ValueError):h.exposure(.015)

    def test_field(self):
        f=Field('r')
        row=f.capture('A',1,transform(p=(-.004,0,0)),np.full((90,160,3),180,np.uint8),[100,100,80,45])
        for s in (1,10,100):
            self.assertEqual(f.estimate(s,(-1,0,0))['samples'],1)
        self.assertIsNone(fit(np.eye(3))['axis'])
        self.assertTrue(f.predict([2,0,0])['predicted'])
        self.assertIsNone(f.grid[2,0,0])
        with self.assertRaises(ValueError):Field('other').accumulate(row)

    def test_pair(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            image=root/'test.jpg'
            Image.new('RGB',(160,90),'white').save(image)
            cfg={'frame':'room'}
            for i,name in enumerate('AB'):
                cfg[name]=dict(snapshot=str(image),size=[160,90],revision='test',
                    K=[100,100,80,45],pose=transform(p=[i,0,0]).tolist(),sd_alias=name)
            calls=[]
            for t in (360,361,540):
                os.utime(image,(t,t))
                tick(cfg,root,t,lambda name,i,p:calls.append((name,i,len(p))))
            self.assertEqual([c[0] for c in calls],['A','B'])
            self.assertTrue(all(c[2]<65536 for c in calls))
            self.assertEqual(len(replay(root,'room').history),2)
            with self.assertRaises(ValueError):tick(cfg,root,720)

if __name__=='__main__':unittest.main()
