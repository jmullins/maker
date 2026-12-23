# Case 02 · Symmetric corner fit kit

![Corner and end plug](renders/corner.png)
![Looking down the channels](renders/section.png)

Gold is printed, tan is the structural board and green is the backing with
an illustrative finish. The same section can rest on either exterior face.
The opening-side lip projects into the interior at the corners. Check the
book and cartridge against those lips before setting the finished case size.

## Cut two identical samples

For each, cut a 40 × 40 mm .080 inch Davey core and a 34.2 × 40 mm
.060 inch facing. Align the far ends, leaving 5.8 mm of bare core along
one 40 mm edge. Keep adhesive, lining and folded cloth off that tongue.
The 5 mm lip leaves a nominal 0.8 mm reveal. On full panels repeat the
setback at each captured edge. Match grain, press and let both sides cure.
Measure the bare tongue and the finished step above it separately.

## Test in order

Order one of each STL in mm for the complete comparison. Keep variants
identified by filename or measure with calipers. Use the same print process.

1. At 1.90 mm lip height compare 2.15, 2.35 and 2.55 mm channels.
   Nominal total play is 0.118, 0.318 and 0.518 mm respectively.
   Start loose. Check sliding force, square and edge damage.
2. At 2.15 mm slot width compare 1.70, 1.90 and 2.10 mm lips.
   These allow 0.176, 0.376 and 0.576 mm over nominal backing for finish
   and glue. If too tight, compare the lip against the step end-on.
   Check both faces on a flat surface for rocking and daylight.
3. Try the 2.75 then 2.90 mm square pins in the 3 mm socket.
   They gauge clearance only. Do not lift a loaded sleeve by these plugs.
   Check plug removal and interference at the mouth.

Physical fit, warping, seam alignment, positive locking, segmented rails,
recessed decoration and loaded support remain untested. The gauges do not
form a complete case.

## Magnetic end fittings · 2026-12-23

![Connector, cap underside and engraved face](renders/magnetic.png)

Replace the old stop files with these connectors. Test one of each pin size,
one plain cap and one engraved cap. Both pins fit the same nominal 3 mm socket.
The four-part trial takes two 5 × 2 mm disc magnets and two 5 × 1 mm
magnetic steel discs if all samples are populated.

1. Dry-fit the 3.5 mm connector plate and check the pin stays seated.
   Its 5.3 × 2.2 mm central pocket leaves 1.3 mm behind the magnet.
2. Test both 1.4 mm square cap keys in the 2.5 mm diameter locating holes.
   They engage 1.2 mm into 1.55 mm deep seats. Test that the faces meet.
3. Bond the magnet in the connector and steel in the 5.3 × 1.15 mm
   cap pocket. Keep both at or below flush. Cure apart per adhesive
   instructions. Keep loose magnets away from children.
4. Check removal force and watch for the plug coming out with the cap.
   The clearance pins have no positive lock. Stop if the connector pulls free.
   Each capped end adds 6.1 mm along the rail. Both ends give 128.2 mm
   total on a 116 mm rail. Side faces remain flush by design. Rear bearing
   and full sleeve integration still need testing.

## Rebuild from repository root

Use a fresh output directory. The saved scene includes reference panels.
The export includes five gauges, four magnetic fittings and three rail pieces. The rail scene is saved separately.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 -P projects/slipcases/case-02/generate.py -- build/case-02-new
python3 projects/slipcases/case-02/check.py build/case-02-new/stl
```

The first export passed Blender manifold checks and independent STL edge,
envelope and volume checks on 2026-12-23.

## Full-depth rail comparison

![Continuous and split rails](renders/rails.png)

Use one each of continuous-116, male-58 and socket-58 to compare two
116 mm runs on the same pair of panels. This matches Case 01's mini depth.
For a four-edge trial order three continuous rails and one split pair.
The combined archive contains each unique file once. Set quantities when quoting.

Cut two 40 × 116 mm cores and two 34.2 × 116 mm facings as above.
Both profiles assume a 1.90 mm outer lip and a 2.35 mm channel
(0.318 mm nominal play on bare .080 board). The split version uses a
12 mm long, 2.75 mm square integral pin entering a 3 mm socket.
The male print measures 70 mm overall. Push the shoulders together
before sliding in panels. Check for twist, a snag at midspan and rocking
on each face. The pin aligns the pieces but does not lock against pullout.
Physical fit and long-rail bow remain untested.
