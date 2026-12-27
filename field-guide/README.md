# PiDog V2 | Engineering field guide

**Release 03** · Reference build **Raspberry Pi 4 / Robot HAT 5** · Source review **26 December 2026**

[Symptoms](diagnostics.md) · [Parts](parts.md) · [Drawings](atlas/README.md) · [Blender](catalog/README.md) · [Poster crosswalk](catalog/posters.csv) · [Machine entry point](manifest.json)

Choose an observation, then follow the signal to the appropriate instrument. Each record separates the first check from the evidence needed to close it. The reference build and its engineering associations are maintained by PONY. SunFounder supplies the linked operating procedures.

## Illustrated repairs

**Writing a report?** Start with the [authoring instructions and stylesheet](repair/field.css). Follow the three diagnostic decisions from raw I/O to a single channel, then repeat the original test. [Worked example](repair/head-wires.html)

[Four loose head wires](visuals/README.md#four-loose-head-wires) · [Image register](visuals/README.md) · [Visual addresses](visuals/map.json)

Open `repair/head-wires.html` after extracting the repository. The catalog links to the visual viewer by part or FAQ number. Manufacturer figures load from SunFounder when online.

## Quick reference

| Observation | Check | Evidence |
|---|---|---|
| Range returns −1 | [Q16](diagnostics.md#q16) · [Step 72](atlas/README.md#r-72) | A repeatable valid return from a stationary target |
| No touch transition | [Q15](diagnostics.md#q15) · [D2](parts.md#d2) and [D3](parts.md#d3) | Separate active-low transitions |
| Camera missing | [Q11](diagnostics.md#q11) · [Pi 4 ribbon](atlas/README.md#r-04) | Enumeration and a fresh image |
| Audio recorded, bearing absent | [Q14](diagnostics.md#q14) · [direction board](parts.md#snd) | A direction event under a known stimulus |
| Both inertial and light boards absent | [Q18](diagnostics.md#q18) · [shared bus](parts.md#i2c) | Separate responses at 0x36 and 0x74 |
| Local zero works, software motion fails | [Q10](diagnostics.md#q10) · [stack](atlas/README.md#r-pi4) | Independent host communication |

**Wiring control.** Disconnect power before moving plugs. On the range harness, white is GPIO17 and yellow is GPIO4. The touch harness also carries yellow, on GPIO22. Trace the bundle first. GPIO identifiers are distinct from physical header positions. See [SunFounder Q16](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q16-why-is-the-ultrasonic-sensor-not-working) and the supplied assembly sheet, step 72.

## Use locally

Download the repository and open **field-guide/catalog/index.html** in a browser. Search by symptom or port, or enter a fragment such as `#Q16`, `#IMU` or `#AT08`. GitHub renders the Markdown edition directly. The lookup and checks require only Python 3.10+ and no hardware.

~~~sh
cd field-guide
python3 lookup.py GPIO17
python3 lookup.py "no echo"
python3 lookup.py --verify
~~~

**Drawings.** The atlas shows the location of every region without a PDF. To restore detailed clips locally from your copy of the SunFounder PiDog V2 assembly sheet Z0111V20, install PyMuPDF in a local virtual environment and run the importer. It checks the document SHA-256 before rendering. The original images and manual stay local.

~~~sh
python3 -m venv .venv
.venv/bin/python -m pip install PyMuPDF
.venv/bin/python atlas/import_manual.py "/path/to/PiDog v2 Assembly Manual.pdf"
~~~

## Data and retrieval

| File | Contract |
|---|---|
| [manifest.json](manifest.json) | Version, counts, source URLs and entry points |
| [records.jsonl](records.jsonl) | One UTF-8 object per line. Index by (record, id). Join part.faq to issue.id. Preserve source URL, check and acceptance in the same retrieval unit. |
| [catalog/catalog.json](catalog/catalog.json) | Parts, terms, Blender names, bones, poster links, region IDs and diagnostics |
| [catalog/parts.sqlite](catalog/parts.sqlite) | Relational snapshot. Join routes.part to parts.id and routes.issue to faq.id. Use figures for drawing regions. |
| [atlas/atlas.json](atlas/atlas.json) | Upper-left sheet coordinates, normalized rectangles and reverse links |
| [catalog/Parts.blend](catalog/Parts.blend) | Data-only Blender register. The optional lookup panel runs in a separate model. |

Direct routes connect a part to a relevant symptom. Context routes point to nearby background information. Neither is a failure probability. A model label, including WS2812, is never a bus specification. Preserve unknown values and record command, acquisition and observation independently. A test should have a single hardware owner.

## Source control

The [manufacturer FAQ](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html) is live. The record IDs are stable within this edition. If an anchor changes, check the question meaning before updating its URL. The eleven companion pages are listed in the manifest. The source of signal names is the assembly sheet and driver crosswalk. Poster and software links refer to pinned GitHub revisions. The original experiments are proposals, not measured outcomes or endorsements.

For corrections, include part ID, issue ID, build revision, test conditions and a minimal reproducible observation. Exclude credentials, private network details and identifiable room images.
