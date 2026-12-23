import unittest
from pony.cloarks_stream import audit_stream, FrameStats

def rows(lumas, chromas=None, dark=0, bright=0, seq=True):
    if chromas is None:
        chromas = [.4]*len(lumas)
    return [FrameStats(i*1.25, luma, dark, bright, chromas[i], i if seq else None)
            for i, luma in enumerate(lumas)]

class StreamTest(unittest.TestCase):
    def test_stable(self):
        receipt = audit_stream(rows([90,91,95,90,94]), now_s=5.1)
        self.assertEqual(receipt["status"], "stable_candidate")
        self.assertFalse(receipt["calibration_authorized"])
        self.assertFalse(receipt["frames_saved"])

    def test_exposure_and_chroma(self):
        receipt = audit_stream(rows([10,235,12,230,10], [.01,.45,.02,.44,.01]), now_s=5.1)
        self.assertIn("exposure_like_oscillation", receipt["diagnoses"])
        self.assertIn("color_like_oscillation", receipt["diagnoses"])

    def test_clipping(self):
        receipt = audit_stream(rows([10]*5, dark=.4, bright=.21), now_s=5.1)
        self.assertIn("dark_clipping_observed", receipt["diagnoses"])
        self.assertIn("bright_clipping_observed", receipt["diagnoses"])
        self.assertNotIn("exposure_like_oscillation", receipt["diagnoses"])

    def test_stale_and_progress(self):
        receipt = audit_stream(rows([90]*5,seq=False), now_s=8)
        self.assertIn("stale_delivery", receipt["diagnoses"])
        self.assertIn("decoder_progress_unverified", receipt["diagnoses"])
        self.assertNotIn("exposure_like_oscillation", receipt["diagnoses"])

    def test_repeat_sequence(self):
        r = [FrameStats(i*1.25,90,0,0,.4,4) for i in range(5)]
        self.assertIn("decoder_sequence_not_advancing", audit_stream(r,now_s=5.1)["diagnoses"])

    def test_static_values_not_stale(self):
        self.assertEqual(audit_stream(rows([90]*5),now_s=5.1)["status"], "stable_candidate")

    def test_invalid_samples(self):
        with self.assertRaises(ValueError):
            audit_stream(rows([90]*5,dark=.6,bright=.6),now_s=5.1)
        with self.assertRaises(ValueError):
            audit_stream(rows([float("nan")]*5),now_s=5.1)

    def test_empty(self):
        self.assertIn("no_frames", audit_stream([],now_s=5.1)["diagnoses"])

    def test_singular_change_not_oscillation(self):
        r = audit_stream(rows([5,5,5,210,210,210]), now_s=6.3)
        self.assertNotIn("exposure_like_oscillation",r["diagnoses"])
        self.assertIn("exposure_like_transition",r["diagnoses"])

if __name__ == "__main__":
    unittest.main()
