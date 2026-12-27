# White Fang • Engineering register 02

Open index.html offline. Try D0 → head wiring → poster 07, then IMU → poster 08. Click a poster to follow its decision, guest reference, handoff and related parts. A guest link identifies intellectual context only. No endorsement or collaboration is implied. Each code link is a related implementation or design reference, not a claim that a driver is installed.

## In Blender

Parts.blend is a data sheet in Blender 4.3 format. Expand the Outliner collections and inspect each record's Object Properties → Custom Properties. The records are hidden empties with no geometry. The Text Editor contains twelve field notes. Keep your existing assembly as the geometry master.

For lookup in a model, open the extracted blender.py from disk in Blender's Text Editor and run once. In the 3D View press N → White Fang. Select a matched object for links. Reopen the panel script after restarting Blender. It compares exact object name and parent bone, reads the adjacent catalog.json, adds no drivers and saves nothing. An unmatched object needs review. For a different model revision, reconcile identifiers before reuse.

## Data contract

catalog.json is the portable snapshot. parts.sqlite provides relational tables and the kit view. CSV lists use a spaced vertical bar between values. Every part has a stable catalog key and one parent grouping except SYS. Groupings are functional and do not specify rigid parenting. Quantity — means unquantified or inapplicable. Kit and Host form a preliminary build list. Check stock before ordering. Fastener counts are supplied inventory, potentially including spares or alternate configurations. Other kit quantities are inferred from the drawings. Accessories without reliable counts require a separate check. Assemblies, allocations, subfeatures, model features, signals and markers overlap physically. Never add these rows to the kit total. This is a reference configuration, not an as-built serial register or purchasing approval.

terms.csv maps short labels, aliases and tags to keys. Some search terms are family or candidate chip names. Verify actual markings before replacing parts. The sibling atlas directory includes a local manual importer. See the field guide. PDF rectangles are in points from the upper left. Browser PDF viewers may ignore viewrect. Direct region links remain the primary addresses. Blank geometry matches are intentional.

Blender reference means an object role match, detail means a subcomponent, candidate means an inferred association, marker means a visual reference. Even exact names do not establish dimensions, pin polarity, channel order or actual motion. Motor 8 is a tail candidate. Neck and leg motor indices are not PWM numbers. Driver order for leg pairs groups left front, right front, left rear and right rear. Confirm joint signs on the real assembly. D0–D3 are digital aliases, never physical header numbers. Disconnect power before handling connectors.

## Reuse

Use index.html#IMU or index.html#AT08 for cross-links. The poster pages are suggestions for repeatable observations. Report the part key, build variant, clock, source, units and uncertainty. Share a synthetic replay or tightly cropped measurement with consent. Keep room photographs, host addresses and personal deployment details local. Preserve upstream attribution and review licenses before redistributing assets.

~~~sql
SELECT p.id, p.name, x.poster, b.object, b.bone
FROM parts p JOIN crosswalk x ON p.id=x.part
LEFT JOIN bindings b ON p.id=b.part WHERE x.poster='08';
~~~
