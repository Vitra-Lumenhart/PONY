# Source ledger

The two directories below contain selected, unmodified files. The [machine-readable manifest](UPSTREAM.json) records the repository, source revision, relative filenames and original Git blob IDs. Run `python3 tools/verify_upstream.py` from the repository root to compare every file with the recorded digest and check the file inventory.

| Source | Snapshot | Use and attribution |
|---|---|---|
| [Joel-Baptista/pidog_ros2](https://github.com/Joel-Baptista/pidog_ros2/tree/1e207df947c814a96358539da2b98d189b2f0d2e) | 16 files · [MIT](joel_pidog_ros2/LICENSE) · [package notice](joel_pidog_ros2/pidog_description/LICENSE) | © 2025 Joel-Baptista. The URDF and eleven COLLADA meshes supply the geometry for the mechanical scene and its render. |
| [xioTechnologies/Fusion](https://github.com/xioTechnologies/Fusion/tree/1c688c3e924e22b3173c4475b334a9f2cf48f551) | 18 files · [MIT](xio_fusion/LICENSE.md) | © 2021 x-io Technologies. The C replay links the attitude and bias estimators. |

Keep the upstream notices with copies and substantial derivatives. The included upstream READMEs describe their full repositories. Only the files in the manifest are bundled here. The original `get_center.blend` is a source artifact. Use [PONY's assembled model](../model/README.md) to explore the joints.

The optical generators use published dimensions and original proxy geometry. [R001 source notes](../optics/r001/README.md) distinguish those assumptions from measurements. PONY includes no EvanJayChou policy, URDF or SDK source from SunFounder. See [related projects](../docs/COMMUNITY.md).
