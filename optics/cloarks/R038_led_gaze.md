# R038 — PiDog optical reacquisition and gaze commissioning

The room-light page at `http://127.0.0.1:8772/` and the triad page at
`http://127.0.0.1:8772/triad` share the same existing native-frame cache.
Neither page is a motor owner. Do not restart acquisition to switch views.

Run `python3 tools/cloarks_led_acquire.py --self-test` and then
`python3 tools/cloarks_led_acquire.py --a X,Y --b X,Y` with optional native
pixel priors. Omit the priors to search the overlapping grid. The tool only
reads localhost /fit, stores no images, opens no SSH sessions, and writes no
camera or lighting settings. A single tile's peaks come from one decoded
frame; peaks from different tiles are never merged. A repeatable triad
requires three distinct increasing decoder sequence numbers, the same three
colors, noncollinearity, and at most 15 native pixels displacement per peak.
This is repeatability, not identification. The search returns the first
repeatable hypothesis, not an exhaustive uniqueness proof. The time budget
is checked between requests; in-flight fits can overrun it.

## Gaze and the DSR–Blender oscillator

1. Keep ambient illumination fixed; require stable color and fresh streams.
2. Recover peaks in each camera's own native pixel space. Partial evidence
   is diagnostic only; it cannot calculate an autonomous LED-following turn.
   Explicit operator-directed motor requests are independent of LED acquisition.
3. Associate individual persistent emitters with the physical PiDog LED
   IDs and their Blender coordinates. A red/amber/green triangle alone
   does not establish correspondence. A same-color emitter seen by each
   camera need not be the same physical emitter.
4. Survey static world landmarks with Blender coordinates, camera intrinsics
   and distortion. Fit and validate each camera extrinsic against independent
   landmarks. The existing DSR planar homography is not a general 3D camera
   projection. For a qualified common LED, intersect calibrated viewing
   rays (or minimize reprojection residual) in the same Blender metric frame.
   Reject low parallax, occlusion and inconsistent reprojection.
5. Measure the local signed pixel response to bounded known motor steps
   on one camera, using independent continuous observations. The established
   exclusive motor lease interrupts the native application and may permit
   rehoming, so pre/post-restart frames alone cannot calibrate that response.
   Do not introduce a concurrent motor writer into the native owner.
6. Once qualified, use the measured local image-to-step Jacobian, a deadband,
   bounded commands, fresh feedback and stop-on-loss. Motor counters are
   not optical pose. Revalidate the camera extrinsic after a turn.

Manual motor commands retain their own dedicated backend and mechanical limits;
loss of tracking is not an interlock for an explicit operator command. This
release does not install or modify that backend.

No world positions, motor directions, effective focal lengths, or motor
step conversion are inferred by the R038 reacquisition tool. Its pixel
error is measured relative to the image midpoint (not a calibrated
principal point). The receipts are intermediate observations for DSR,
which can inform the Blender prior and receive predictions back from it.
No images, home landmark coordinates, or live receipts belong in this
public repository.
