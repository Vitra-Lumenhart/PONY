# Mechanical reference

Open `PONY_Joel_Reference_R002.blend` with script auto-execution disabled. Blender 4.3.2 was used for the checked-in scene. The source is [Joel-Baptista/pidog_ros2](https://github.com/Joel-Baptista/pidog_ros2/tree/1e207df947c814a96358539da2b98d189b2f0d2e). Credit and [MIT notice](../third_party/joel_pidog_ros2/LICENSE) travel with the adaptation in Blender's NOTICE.txt text block.

The importer reconstructs mesh positions and triangles from the specific COLLADA subset used by this model. It applies the source node matrices and URDF visual transforms, maps source +Y forward and +X right to PONY +X forward and +Y left, and aligns the hip centroid without rescaling. The source geometry consists of 11 distinct mesh files with 31 visual instances. Materials are illustrative.

Twelve joint bones plus a root drive the rigid parts. Local Y follows the rotation axis. The 18 hidden optical reference points come from the R001 experiment. Their positions remain unmeasured. The optical R002 study has its own 20-point scene.

From the repository root, run `make check-model` to reopen all three PONY scenes. Run `make model` in a disposable checkout to regenerate the mechanical rig, preview and [numerical report](joel_model_receipt.json). The builder clears its Blender scene, checks link transforms against forward kinematics at two poses and saves the rig in the zero pose. The numerical tolerance is 2 micrometers for the computation. Physical accuracy remains unknown.

The source joint limits are useful for simulation. Never interpret the pose, signs or end stops in these scenes as commands for an assembled dog.
