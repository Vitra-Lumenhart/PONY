import subprocess
import unittest
from pony.cloarks_recovery import PREFLIGHT, TABLES, recovery, diagnose_failure
from pony.cloarks import FLAGS, CAPABILITIES, probe, parse_survey, qualify_pan


def fixture(**overrides):
    fields = dict(protocol="cloarks-preflight-v1", identity="match",
                  native_app="1", supervisor="1", complete="yes")
    fields.update({flag: "present" for flag in FLAGS})
    fields.update(lease="absent", motor_gpio_export="absent")
    fields.update(overrides)
    return "".join(f"{key}={value}\n" for key, value in fields.items())


class CloarksTest(unittest.TestCase):
    def test_success_is_not_control(self):
        result = parse_survey(fixture())
        self.assertEqual(result["status"], "ready_for_review")
        self.assertFalse(result["actuation_enabled"])
        self.assertEqual(result["physical_movement"], "unattested")
        self.assertEqual(result["recording_state"], "unverified")
        self.assertTrue(all(result["capabilities"][k] == "unqualified" for k in CAPABILITIES))

    def test_gates(self):
        for data, status in (
            (fixture(lease="present"), "existing_lease"),
            (fixture(motor="absent"), "incomplete_inventory"),
            (fixture(native_app="0"), "native_lifecycle_unverified"),
            (fixture(supervisor="2"), "native_lifecycle_unverified"),
            (fixture(complete="no"), "invalid_receipt"),
            (fixture() + "motor=present\n", "invalid_receipt"),
            (fixture() + "secret=not-for-publication\n", "invalid_receipt"),
            ("protocol=cloarks-preflight-v1\nidentity=mismatch\n", "identity_mismatch"),
        ):
            with self.subTest(status=status):
                result = parse_survey(data)
                self.assertEqual(result["status"], status)
                self.assertFalse(result["actuation_enabled"])
                self.assertNotIn("not-for-publication", repr(result))

    def test_transport_and_privacy(self):
        def runner(args, **kwargs):
            self.assertIn("StrictHostKeyChecking=yes", args)
            self.assertIn("BatchMode=yes", args)
            self.assertEqual(args[-2:], ["camera-demo", "sh -s -- camera-demo"])
            self.assertEqual(kwargs["timeout"], 20)
            return subprocess.CompletedProcess(args, 255, "", "No route to host: private-host")
        result = probe("camera-demo", "camera-demo", runner=runner)
        self.assertEqual(result["status"], "network_unreachable")
        self.assertNotIn("private-host", repr(result))

    def test_transport_failures(self):
        for message, status in (
            ("REMOTE HOST IDENTIFICATION HAS CHANGED!", "host_key_failure"),
            ("Connection refused", "ssh_refused"),
            ("Permission denied", "authentication_failure"),
            ("Could not resolve hostname", "name_resolution_failure"),
            ("Connection timed out", "timeout"),
        ):
            with self.subTest(status=status):
                def runner(args, **kwargs):
                    return subprocess.CompletedProcess(args, 255, "", message)
                self.assertEqual(probe("demo", "demo", runner=runner)["status"], status)

    def test_timeout_and_argument_validation(self):
        def timeout(args, **kwargs):
            raise subprocess.TimeoutExpired(args, 20)
        self.assertEqual(probe("demo", "demo", runner=timeout)["status"], "timeout")
        for alias, identity in (("-oProxyCommand=x", "demo"), ("demo", "x;id")):
            with self.assertRaises(ValueError):
                probe(alias, identity, runner=timeout)

    def test_recovery_contract(self):
        for phase, table in TABLES.items():
            for code in table:
                with self.subTest(phase=phase, code=code):
                    result = recovery(code, phase=phase)
                    self.assertEqual(result["code"], code)
                    self.assertFalse(result["automatic_retry"])
                    self.assertFalse(result["actuation_authorized"])
                    self.assertTrue(result["next_action"]["verify"])
        self.assertEqual(parse_survey(fixture())["recovery"], recovery("ready_for_review"))
        self.assertEqual(recovery("unexpected")["retry_policy"], "never")

    def test_historical_recovery(self):
        for phase, diagnostic, code in (
            ("build", "STOP: ARM toolchain unavailable", "arm_toolchain_unavailable"),
            ("build", "undefined reference to __aeabi_idivmod", "arm_arithmetic_linkage_missing"),
            ("recording_guard", "sh: awk: not found", "guard_verifier_unavailable"),
        ):
            result = diagnose_failure(phase, diagnostic + " PRIVATE_ENDPOINT")
            self.assertEqual(result["code"], code)
            self.assertFalse(result["motion_command_sent"])
            self.assertNotIn("PRIVATE_ENDPOINT", repr(result))
            self.assertEqual(diagnose_failure("motion", diagnostic)["code"], "unknown_failure")
        self.assertEqual(recovery("restoration_unverified", phase="motion")["retry_policy"], "never")
        self.assertIsNone(recovery("counter_unverified", phase="motion")["motion_command_sent"])

    def test_pan_evidence(self):
        cases = [
            ((True, False, True, True), "physical_movement_unattested"),
            ((True, True, False, True), "physical_movement_unattested"),
            ((True, True, True, False), "restoration_unverified"),
            ((False, True, True, True), "counter_unverified"),
            ((True, True, True, True), "physical_movement_attested"),
        ]
        for args, status in cases:
            self.assertEqual(qualify_pan(**dict(zip(
                ("counter_completed", "optical_witness", "before_restart", "restored"), args))), status)


if __name__ == "__main__":
    unittest.main()
