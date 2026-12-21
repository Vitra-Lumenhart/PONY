# A paired experiment in LED placement

Open `index.html` locally in a browser. Choose sample **806** in this viewer and the [R001 viewer](../r001/index.html) to reproduce the [figure](../../docs/chest-projection.svg). The sliders select a nearby sampled camera. The sample field selects an exact entry. Hollow dots indicate unknown light states. A site can be geometrically visible while switched off.

## What changed?

The [baseline](../r001/README.md) placed the chest board vertically. R002 tilts it 28° about Y to align it with the provisional carrier, offsets its center 2.1 mm from the carrier, and places the emitter centers another 1.2 mm outward. Pitch remains 5.6 mm. These are assumptions for a sensitivity study. The mechanical ROS 2 rig is a separate experiment.

The baseline includes 11 RGB chest sites, five HAT indicators and two Pi indicators. R002 adds two hypothetical Ethernet indicators, for 20 candidate sites. There are 33 independent chest color channels. The nine other sites are single-channel placeholders with unknown emission properties. The [97-frame simulated sequence](sequence.json) includes isolated channels, dark intervals and exposure brackets. It can depict optional HAT USER and Pi ACT states. Passive status lights remain unknown. The sequence describes desired states only.

## What changed in the projection?

The simulations share 4,096 seeded camera draws. [The comparison](compare.py) matches view and emitter IDs and checks all seven camera variables. Across 73,728 common observations, 7,149 changed geometric classification, all on the chest. Of the 11,435 chest observations visible in both versions, median displacement was 5.24 px and the 95th percentile was 26.32 px on a 1920 × 1080 reference plane. The illustrated sample has an unusually large displacement.

| Geometric outcome | R001 | R002, same 18 sites |
|---|---:|---:|
| Visible | 20,129 | 22,836 |
| Back-facing | 38,058 | 37,483 |
| Occluded | 11,798 | 9,855 |
| Outside frame | 3,743 | 3,554 |

These counts describe ideal rays and provisional geometry. They cannot establish which model matches a real dog or predict detection rates. Collinear lights alone leave pose ambiguities. The CSV stores a geometric flux term before occlusion. Use the visibility field to mask it. The viewer shows the masked relative signal in arbitrary units.

## Reproduce

From the repository root, in a disposable checkout, run the following commands. They regenerate the plan, comparison, viewer and figure from the packaged data.

```sh
python3 optics/r002/calibration_sequence.py
python3 optics/r002/compare.py
python3 optics/r002/make_lookup.py
python3 tools/compare_view.py
node optics/r002/test_lookup.js optics/r002/index.html
```

To rebuild the simulated geometry and CSV first, use `blender -b --disable-autoexec --python-exit-code 1 --python optics/r002/build.py` with Blender 4.3.2. The builder replaces the scene and outputs beside it. Binary file hashes may change on regeneration. Compare decoded rows and numerical results. See the [inventory](inventory.json), [paired results](comparison.json), [SunFounder RGB board](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_rgb_board.html) and [Robot HAT V5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/features.html).
