import unittest
import random
import yaw


class Stub:
    def __init__(self):
        self.commands = []

    def angle(self, target):
        self.commands.append(target)


class TestYaw(unittest.TestCase):
    def test_cycle(self):
        rng = random.Random(25)
        s = Stub()
        p = 0
        for _ in range(10000):
            t = yaw.next_angle(p,rng)
            self.assertNotEqual(p,t)
            self.assertLessEqual(abs(t-p),4)
            p = yaw.travel(s,2,p,t,lambda _:None,lambda:False)
            self.assertEqual(p,t)
        self.assertTrue(all(-4<=x-2<=4 for x in s.commands))
        self.assertTrue(all(abs(x-y)==1 for x,y in zip(s.commands,s.commands[1:])))

    def test_stop_and_return(self):
        s = Stub()
        p = yaw.travel(s,0,0,4,lambda _:None,lambda:len(s.commands)>=2)
        yaw.travel(s,0,p,0,lambda _:None,lambda:False)
        self.assertEqual(s.commands,[1,2,1,0])

    def test_bad_target(self):
        with self.assertRaises(ValueError):
            yaw.travel(Stub(),0,0,5,None,None)


if __name__=='__main__':
    unittest.main()
