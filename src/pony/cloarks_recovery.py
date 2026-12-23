"""Static, bounded recovery advice. Never executes commands or copies logs."""
from __future__ import annotations

SCHEMA = "pony.cloarks.recovery.v1"

# Values: (next action id, action, verification, retry policy).
# Retry policy refers to the failed phase only: no movement is ever replayed.
PREFLIGHT = {
    "ready_for_review": ("review_handoff", "Review ownership, recording policy and calibrated limits; do not actuate.", "Separate handoff authorization and baseline evidence.", "not_needed"),
    "invalid_arguments": ("correct_arguments", "Supply the explicit, plain SSH alias and independently known hostname.", "Both arguments are valid host identifiers.", "after_verification"),
    "invalid_receipt": ("inspect_protocol", "Inspect the local survey version and completeness; do not infer missing fields.", "A complete v1 receipt with only expected fields.", "after_verification"),
    "identity_mismatch": ("verify_physical_identity", "Stop and independently identify the intended chassis.", "Trusted key and expected hostname agree with the physical chassis.", "after_verification"),
    "existing_lease": ("audit_lease", "Audit previous lease ownership and restoration; do not delete locks or kill owners.", "Prior controller release and restored paths are verified.", "after_verification"),
    "incomplete_inventory": ("audit_inventory", "Inspect the missing device nodes and firmware baseline on the known chassis.", "Required nodes are present and explained.", "after_verification"),
    "native_lifecycle_unverified": ("audit_native_lifecycle", "Inspect application and watchdog ownership; do not restart or kill either blindly.", "Expected native application and supervisor state is verified.", "after_verification"),
    "host_key_failure": ("verify_host_key", "Independently verify the chassis and trusted SSH key; never disable strict checking.", "Trusted key matches the intended chassis.", "after_verification"),
    "network_unreachable": ("check_known_route", "Check chassis power, Wi-Fi, DHCP and route to the configured alias; do not scan the subnet.", "Known chassis route and SSH link are available.", "after_verification"),
    "name_resolution_failure": ("check_alias", "Inspect the existing SSH alias or DNS entry.", "Alias resolves to the independently identified chassis.", "after_verification"),
    "ssh_refused": ("check_ssh_service", "Check the known SSH service and port; do not blindly restart.", "Expected SSH service is reachable on the known chassis.", "after_verification"),
    "authentication_failure": ("check_credentials", "Verify the existing authorized credentials; do not guess credentials.", "Authorized noninteractive SSH succeeds.", "after_verification"),
    "timeout": ("check_link", "Check power, link and SSH availability for the known chassis.", "Bounded authenticated read-only probe completes.", "after_verification"),
    "ssh_failure": ("inspect_transport", "Inspect SSH diagnostics locally; do not publish raw logs.", "Cause of SSH failure is resolved.", "after_verification"),
    "ssh_missing": ("locate_ssh_client", "Locate an existing SSH client on the trusted development host.", "SSH is available on the selected host.", "after_verification"),
    "local_transport_failure": ("inspect_local_transport", "Inspect local process and resource availability.", "Local SSH invocation succeeds.", "after_verification"),
}
BUILD = {
    "arm_toolchain_unavailable": ("locate_arm_toolchain", "Check the other trusted development hosts for arm-linux-gnueabi-gcc or ARM-target Clang plus LLD before installing anything. Transfer verified source to that host.", "Compiler produces ARM EABI executable; verify architecture, ABI and source hashes.", "after_verification"),
    "arm_arithmetic_linkage_missing": ("link_compiler_runtime", "For the freestanding GCC build, place -lgcc after the source/object inputs; retain -nostdlib and -static.", "Link succeeds; nm -u is empty and readelf -l has no INTERP segment.", "after_verification"),
}
GUARD = {
    "guard_verifier_unavailable": ("verify_mount_on_host", "The mount may already have changed. Read /proc/mounts through SSH and parse exact target and ro option on the trusted host instead of using camera awk.", "Read-only policy is verified on the effective DCIM mount; if missing, stop before handoff.", "after_verification"),
}
MOTION = {
    "counter_unverified": ("audit_motion_state", "Do not resend the command. Audit idle state, controller position and lease restoration.", "Actuation state and safe position are reconciled by an independent witness.", "never"),
    "physical_movement_unattested": ("obtain_physical_witness", "Do not increase the displacement. Review independent physical observation before any rehome; if no movement, investigate power and mechanical coupling.", "Independent pre-rehome evidence of physical displacement, not a counter alone.", "never"),
    "restoration_unverified": ("audit_restoration", "Stop all new motion. Inspect ownership, idle state, device paths, GPIO and recording policy; do not blindly restart.", "Complete restoration and safe idle state are independently verified.", "never"),
    "physical_movement_attested": ("calibrate_separately", "Record the observed result; plan a separate bounded calibration with fresh authorization.", "Physical displacement and restoration are attested; angles still require calibration.", "not_needed"),
}
UNKNOWN = ("stop_and_audit", "Stop. Preserve local evidence, reconcile side effects and identify the failure; no automatic replay.", "Failure and state are independently understood.", "never")
TABLES = {"preflight": PREFLIGHT, "build": BUILD, "recording_guard": GUARD, "motion": MOTION}


def recovery(code: str, *, phase: str = "preflight") -> dict:
    """Return fixed instructions; unrecognized codes and phases fail closed."""
    known = phase in TABLES and code in TABLES[phase]
    if not known:
        phase, code = "unknown", "unknown_failure"
    action, instruction, verify, retry = TABLES.get(phase, {}).get(code, UNKNOWN)
    return {
        "schema": SCHEMA,
        "phase": phase,
        "code": code,
        "motion_command_sent": False if phase in ("preflight", "build", "recording_guard") else None,
        "recording_guard_state": "unverified",
        "restoration_state": "not_required" if phase in ("preflight", "build") else "unverified",
        "automatic_retry": False,
        "retry_policy": retry,
        "next_action": {"id": action, "instruction": instruction, "verify": verify},
        "actuation_authorized": False,
    }


def diagnose_failure(phase: str, diagnostic: str) -> dict:
    """Classify only known local failure signatures; never echo diagnostics.

    Phase must describe the operation that failed, not a phase guessed from
    free-form text. Never use build classification for post-dispatch errors.
    """
    msg = diagnostic.lower()
    if phase == "build":
        if "arm toolchain unavailable" in msg:
            return recovery("arm_toolchain_unavailable", phase=phase)
        if "undefined reference" in msg and "__aeabi_idivmod" in msg:
            return recovery("arm_arithmetic_linkage_missing", phase=phase)
    if phase == "recording_guard" and "awk: not found" in msg:
        return recovery("guard_verifier_unavailable", phase=phase)
    return recovery("unknown_failure", phase=phase)
