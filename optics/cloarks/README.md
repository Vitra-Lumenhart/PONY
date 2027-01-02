# CLOARKS · Instrument commissioning (R033)

CLOARKS extends PONY from calibrated emitters to calibrated observers. The physical
instrument and Blender's observer model should improve one another through DSR
residuals. This accession is a **read-only preflight and evidence contract**, not
a motor driver, firmware replacement, or claim of a successful physical pan.

## Role separation

Assign a reference instrument that remains operational and a development
instrument for reversible experiments. Supply its already configured SSH alias
and independently known hostname at runtime. Never commit local device
identifiers, IP addresses, credentials, images, logs or native firmware.

From a trusted host on the instrument's private network:

```sh
python3 tools/cloarks_preflight.py --ssh-alias YOUR_DEV_ALIAS --expect-hostname YOUR_DEV_HOSTNAME
```

No subnet scan, cloud login, host-key bypass, remote file writes, motor commands,
process termination or firmware changes. Output is a categorical JSON receipt;
a present device node is not proof of a working sensor or actuator. A missing
GPIO export is not evidence of an unpowered motor. Recording state is unverified.
A ready-for-review result does not authorize a handoff.

| Receipt | Next step |
|---|---|
| network_unreachable | Inspect power, Wi-Fi association, DHCP and the local route to the known chassis. |
| name_resolution_failure | Check the existing SSH alias or DNS entry. |
| ssh_refused / timeout | Recheck the known service and link; avoid blind restarts. |
| host_key_failure | Verify the physical chassis and trusted key independently. Do not auto-accept a replacement. |
| authentication_failure | Verify existing local credentials; no guessing. |
| identity_mismatch | Stop: wrong instrument. |
| existing_lease | Investigate prior experiment restoration before another lease. |
| incomplete_inventory / native_lifecycle_unverified | Establish the device and application baseline. |
| ready_for_review | Review native ownership, recording and calibrated limits before a separate actuation procedure. |

For offline development:
```sh
PYTHONPATH=src python3 -m unittest discover -s tests -p test_cloarks.py -v
```

## R034: recoverable failure contract

Preflight retains its original status and exit convention (0 ready for review,
1 blocked, 2 invalid arguments), with a nested `recovery` object. The stable
`code`, `phase`, `next_action.id`, instruction and verification predicate
allow simple agents to choose a single recovery action without parsing logs.
`automatic_retry` and `actuation_authorized` are always false. A retry after
verification means only the failed non-actuating phase, never movement.

The separate offline tool classifies known build and recording-guard failures:

```sh
printf '%s\n' 'STOP: ARM toolchain unavailable' | python3 tools/cloarks_recovery.py --phase build
printf '%s\n' 'undefined reference to __aeabi_idivmod' | python3 tools/cloarks_recovery.py --phase build
printf '%s\n' 'sh: awk: not found' | python3 tools/cloarks_recovery.py --phase recording_guard
python3 tools/cloarks_recovery.py --phase motion --code restoration_unverified
```

Build and guard advice is valid only when those phases precede motor dispatch.
Unknown failures stop for review; an unknown or interrupted motion has unknown
side effects. Do not replay a movement after timeout or lost acknowledgement.
A successful classifier identifies a known recovery, not a successful repair.
The recording guard can already have changed before its verification fails.
Read the effective mount state before any further handoff. Raw diagnostics,
hostnames, credentials and media are not emitted.

These rules are implemented in the read-only commissioning tools, not yet in
the native motor executable or a live runtime. Future motion operations should
emit a unique operation ID, phase, dispatch/acknowledgement and restoration
evidence, with a chassis-local deadline and no replay after ambiguous dispatch.

## Next commissioning gates

1. **Connectivity:** authenticated, bounded SSH; explicit device identity.
2. **Ownership:** verify actual native file descriptors, firmware/module
   provenance, controller configuration and recording policy locally. Retain
   watchdog and native acquisition; no competing actuator writers.
3. **Mobility:** favor a verified native operational command path. In a cleared
   physical environment, use a single bounded movement within established travel
   limits. Preserve native recording unless explicitly authorized otherwise.
   Corroborate motion against stationary landmarks or the reference instrument
   before any app restart or rehome. A software counter is not optical evidence.
4. **Restore:** attest native device nodes, power state, acquisition and
   recording policy after any reversible development session.
5. **Calibration:** repeat bidirectionally; characterize angular increments,
   backlash, settling and uncertainty. Use optical pose, not a guessed
   conversion between internal steps and degrees.
6. **Instrument abstraction:** expose separately qualified capabilities for
   CMOS/ISP, audio capture and output, buttons, illumination, IR cut, auxiliary
   sensors, motors, encoding and health. Native device nodes are only census
   candidates. Each capability requires units, range, timing, owner and a
   calibration receipt.
7. **Timing and Chopper:** distinguish physical acquisition, encoder production,
   transport arrival and DSR consumption; carry monotonic time, clock transform
   and uncertainty. Validate and stage versioned experiment profiles; coordinate
   illumination with exposure and gain. No profile is an authorization to exceed
   hardware limits.
8. **Interactive transport:** retain working acquisition; WebRTC can carry
   media and control but does not confer device capability. Build an optional
   local gateway only after the instrument contract is defined.

## White Fang handoff

DSR uses measured observations, calibrated camera state and timestamp uncertainty.
Blender predicts observations using the same coordinate conventions as
[the R005 optical lab](../r005/README.md). Compare held-out predictions with
physical evidence before accepting a retained correction. Keep synthetic,
replayed and measured records distinct. The preflight emits unqualified
capabilities; it changes no geometry or calibration.

## Community accession (references only)

These are historical research leads, not verified compatibility or licensing
claims. No upstream code or native firmware is redistributed by this addition.
Pin and review a revision and license before importing any code.

- [Anyka Camera Firmware](https://github.com/MuhammedKalkan/Anyka-Camera-Firmware)
  and [OpenIPC Linux](https://github.com/OpenIPC/linux): platform/driver inventory.
- [MS32006 community driver](https://github.com/song7788/driver_for_ms32006)
  and [OpenIPC motors](https://github.com/OpenIPC/motors): controller behavior
  and service architecture; integration is unqualified.
- [vicostream](https://github.com/bbielsa/vicostream) and
  [vico-cli](https://github.com/dydx/vico-cli): command/media protocol research;
  no cloud account dependency is adopted.
- [OpenIPC qemu-bench](https://github.com/OpenIPC/qemu-bench): independent virtual
  workshop; simulated results are not physical sensor evidence.
