import unittest, random
from pony.timecode import plan,decode,bits_for
def synth(token,corrupt=False):
    rng=random.Random(9);t=0.;samples=[]
    p=[(0,1.)]+plan(token)+[(0,1.)]
    if corrupt:p[3]=(1,1.25 if p[3][1]<1 else .65)
    end=0.
    for on,dur in p:
        end+=dur
        while t<end:
            samples.append((int(t*1e9),3+on*25+rng.uniform(-1,1)))
            t+=rng.uniform(.027,.041)
    return samples
class Tests(unittest.TestCase):
    def test_every_token(self):
        for n in range(256):
            r=decode(synth(n))
            self.assertTrue(r['valid'],r)
            self.assertEqual(r['decoded'],n)
    def test_invalid_token(self):
        for n in (-1, 256, 1.5):
            with self.assertRaises(ValueError):
                plan(n)
    def test_bad_clock(self):
        self.assertFalse(decode(synth(42)[::-1])['valid'])
    def test_corrupt(self):self.assertFalse(decode(synth(19,True))['valid'])
    def test_dark(self):self.assertFalse(decode([(i*33333333,1.) for i in range(100)])['valid'])
if __name__=='__main__':unittest.main()
