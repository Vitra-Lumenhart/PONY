import unittest
from pony.cloarks_hue_hold import plan_hold, execute_hold

def eligible(row):
    return "deferred" if row.get("skip") else None

def brightness(row):
    return row["brightness"]

class Hue:
    def __init__(self):
        self.rows = {"a":{"brightness":40}, "b":{"brightness":60,"skip":True}, "c":{"brightness":100}}
        self.calls = []
        self.fail_after_write = False

    def light(self, rid):
        return dict(self.rows[rid])

    def dim(self, rid, value):
        self.calls.append((rid, value))
        self.rows[rid]["brightness"] = value
        if self.fail_after_write:
            self.fail_after_write = False
            raise RuntimeError("ack lost")

class HoldTest(unittest.TestCase):
    def test_plan_and_restore(self):
        h = Hue()
        plan = plan_hold(h, h.rows, eligible, brightness)
        self.assertEqual([p["id"] for p in plan], ["a"])
        seen = []
        result = execute_hold(h, plan, eligible, brightness, lambda: seen.append(h.rows["a"]["brightness"]),
                              lambda _:None, sleep=lambda _:None)
        self.assertEqual(seen, [100])
        self.assertEqual(h.calls, [("a",100),("a",40)])
        self.assertTrue(result["restoration_verified"])
        self.assertEqual(result["status"], "hold_restored")

    def test_ack_loss(self):
        h = Hue()
        plan = plan_hold(h, h.rows, eligible, brightness)
        h.fail_after_write = True
        result = execute_hold(h, plan, eligible, brightness, lambda:None, lambda _:None, sleep=lambda _:None)
        self.assertEqual(result["status"], "hold_interrupted")
        self.assertTrue(result["restoration_verified"])
        self.assertEqual(h.rows["a"]["brightness"], 40)
        self.assertEqual(h.calls, [("a",100),("a",40)])

    def test_external_change(self):
        h = Hue()
        plan = plan_hold(h, h.rows, eligible, brightness)
        def changed():
            h.rows["a"]["brightness"] = 73
        result = execute_hold(h, plan, eligible, brightness, changed, lambda _:None, sleep=lambda _:None)
        self.assertFalse(result["restoration_verified"])
        self.assertEqual(h.calls, [("a",100)])
        self.assertEqual(result["status"], "restoration_unverified")

    def test_baseline_change(self):
        h = Hue()
        plan = plan_hold(h, h.rows, eligible, brightness)
        h.rows["a"]["brightness"] = 70
        result = execute_hold(h, plan, eligible, brightness, lambda:None, lambda _:None, sleep=lambda _:None)
        self.assertEqual(h.calls, [])
        self.assertEqual(result["status"], "hold_interrupted")

if __name__ == "__main__":
    unittest.main()
