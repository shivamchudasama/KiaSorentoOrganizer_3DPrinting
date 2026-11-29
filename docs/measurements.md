# Kia Sorento (India, 2026) — centre armrest bin: reference measurements

Research done 2026-11-26. **No source publishes the interior dimensions of the armrest bin.** That includes Kia India, Kia's global parts and owner's-manual sites, forums, and free 3D-model sites. Sections 1–3 are confirmed context or indirect bounds.

On 2026-11-29 the bin was scanned five times in the car with an iPhone 17 Pro Max (section 6):

- once with TrueDepth;
- twice with LiDAR, as fused meshes;
- twice with LiDAR, as raw depth frames.

Section 5 holds the cavity sizes taken from those scans; they replace the estimates in section 3. The shape comes from the TrueDepth scan, and each size is the median of the scans that measure it reliably. Four of the five lie within about 2.5 mm of the median, and the fifth reads 2–4 mm longer, so expect about ±2 mm on the numbers. They are still not tape measurements: check one length and one width with a rule before printing a final part.

A 3D model of the cavity built from these numbers is in `src/reference_bin_cavity/` (section 7). All three designs are sized to it (section 9).

## 1. Which car this is

| Item | Value | Confidence | Source |
|---|---|---|---|
| Market launch | 4 Sep 2026, from Rs 27.99 lakh | Confirmed | Autocar India |
| Generation | 4th gen (MQ4), 2024+ facelift. Same cabin as global 2024–2026 Sorento | High (exterior dims match the global facelift) | Autocar India, CarsGuide |
| Drive side | Right-hand drive | Confirmed (India) | — |
| Length × width × wheelbase | 4,815 × 1,900 × 2,815 mm | Confirmed | Autocar India launch report |
| Height | 1,785 mm with roof rails (≈1,695–1,700 mm without) | Sources disagree | Autocar India, CarsGuide |

Because the cabin is shared with the global MQ4 facelift, aftermarket parts listed for "2021–2026 Sorento / Sorento MQ4" are the closest available references. The bin is a centre part, so it is probably the same in left- and right-hand-drive cars. No source confirms that.

## 2. Armrest bin layout (India-spec, from Team-BHP's review photos)

- **Lid**: single-piece padded lid, wide enough for driver and passenger elbows ([photo 37](https://www.team-bhp.com/forum/attachments/official-new-car-reviews/2922710d1790830064-kia-sorento-review-2026_kia_sorento_interior_37.jpg)).
- **Bin**: deep, roughly rectangular, slightly tapered walls, felt-lined floor ([photo 38](https://www.team-bhp.com/forum/attachments/official-new-car-reviews/2922711d1790830064-kia-sorento-review-2026_kia_sorento_interior_38.jpg)).
- **Factory upper tray**: a removable shallow tray with a ribbed rubber mat. It sits at the top of the bin on ledges along the side walls and covers about half the opening's length. The other half stays open to the full depth.
- Implication for the design: an organizer can either **replace the factory tray** (same ledges, full length or split) or be a **drop-in insert** that sits on the bin floor below/around it. The scans found no ledges (next bullet), so what the factory tray actually rests on is still unknown.
- **The scans (section 6) do not confirm the side ledges.** All five were taken with the factory tray removed. Both side walls run smooth and straight from floor to rim, with no step of 2 mm or more. Photos taken during the scans show a row of slots along the top of the **front and rear** walls. The factory tray probably locates in those slots. The bin is also much deeper than "deep" suggested: 194 mm.
- **The lid hinges at the rear.** In the TrueDepth scan the open lid stands up behind the rear rim.

## 3. Indirect size bounds (third-party, unverified)

| Source | What it describes | Stated size | Use |
|---|---|---|---|
| ECOZEN 2-pc set, 2021–2026 Sorento (Amazon) | Armrest tray + console organizer | 12.6" × 2.95" × 10.63" (≈ 320 × 75 × 270 mm) | Probably the packaging size. Upper bound only. |
| 3-pc set, 2021–2026 Sorento (Amazon) | Armrest tray + console organizer + cupholder insert | 13" × 3.5" × 11" (≈ 330 × 89 × 280 mm) | Packaging size. Upper bound only. |
| CDEFG MQ4 armrest tray (Amazon.ae) | Armrest insert tray | Package 30.48 × 17.78 × 2.54 cm | Tray footprint is under ≈ 305 × 178 mm. Tray depth is ≈ 25 mm or less. |
| Armrest **lid covers** for MQ4 (Amazon) | Outside of the padded lid | 32–35 cm × 17–22 cm (e.g. 33 × 21 cm) | The bin opening must be smaller than the lid. |
| Aftermarket MQ4 armrest tray listing (photos saved as `references/Sorento_Arm_Rest_*.jpg`; URL not recorded) | One-piece drop-in tray, flange on the rim | 11.34" × 8.31" × 2.8" (≈ 288 × 211 × 71 mm) | **The outer size all three designs use** (`flange_length`, `flange_width`). Probably the tray itself, not its packaging, but unverified. |

The rows above are kept only as a record of where the designs' numbers came from. The working envelope previously derived from them has been dropped: section 5 replaces it.

**The 288 × 211 mm figure no longer sets the designs.** It gave a 273 × 196 mm tub top, ≈ 20–30 mm too long for the scanned 245 × 182–189 mm throat (section 5). It probably describes another bin or packaging, not this car's opening. Since 2026-11-30 the designs take their size from the scan instead (section 9).

## 4. Measure-in-car checklist (needed before printing a final part)

Use calipers or a steel rule. Record in mm, with the car on level ground.

1. Opening length (front → rear) at the rim, and again 20 mm below the rim (wall taper).
2. Opening width (left → right) at front and rear ends (this bin is wider at the front).
3. Total depth to the felt floor, at front, centre and rear.
4. Floor length and width (taper from the opening).
5. Side ledges: height below the rim, ledge width, ledge length, and any notches or stops.
6. Factory tray: outer L × W × H, wall thickness, any locating tabs. A photo with a ruler laid across it helps.
7. Corner radii at the rim and at the floor. A paper template or a profile gauge works.
8. Lid clearance: space between the closed lid's underside and the rim, and any hinge or latch protrusion into the opening. Note which end the hinge is at.
9. Obstructions: USB ports, drain holes, latch catch, felt thickness.
10. Photos: straight down with a ruler in frame, plus one from each side.

A cheap shortcut is a cardboard mock-up of the opening, trimmed until it drops in. Then trace it, scan it, and scale it.

The scans (section 5) have since covered items 1–5, 7 and 9. Still needed in the car: items 6 and 8, plus a tape check of items 1 and 2.

## 5. Measured

Numbers refer to the checklist above. Parameters are the `model.param` names in the design scripts (c1 = `concept_1_drop_in_tray`, c2 = `concept_2_cantilever`, c3 = `concept_3_bento`).

Values marked *scan* come from the 2026-11-29 scans (section 6). They are the five-scan consensus the cavity model is built to (section 7). They are inner surfaces, with heights measured from the felt floor. **Rim** means the side-wall tops, 194 mm above the felt. The top ≈ 15 mm of every wall flares out into a rounded rim edge. The **throat** is the section just below that edge, 175 mm above the felt: it is the narrowest opening a part hanging from the rim has to pass. "Rear end" and "front end" widths are measured 70 mm either side of mid-length. Left and right are the car's; right is the driver's side (RHD).

| # | Measurement | Value (mm) | Sets |
|---|---|---|---|
| 1 | Opening length at rim / 20 mm below | *scan* ≈ 262 at the top of the rim edge / 245 at the throat (z = 175). Four scans are within 1 mm of 245 at the throat; the fifth reads 2.6 mm longer (section 6). | Every design's tub length, computed from the section table (section 9), less `fit_clearance` (1.5) per wall |
| 2 | Opening width, front / rear | *scan* throat 189 / 182 (mid-length 186); top of rim edge ≈ 199 / 194. Wider toward the front, mostly because the driver-side wall angles out ≈ 2–3° in plan. TrueDepth shows the passenger-side wall straight, but the 11 mm LiDAR mesh shows it angling out ≈ 1.5° too (section 6). The model follows TrueDepth. | Every design's tub width, the same way. The tubs are rectangles, so the narrower rear end sets their width. |
| 3 | Depth to felt floor, front / centre / rear | *scan* 196 (top of the front lip) / 194 (side-wall tops) / ≈ 200 (where the rear wall turns into the sloping rear trim). TrueDepth only: the LiDAR scans smooth the rim. The floor is flat. The car stood within 0.5–1.3° of level across the scans. | c1 `total_height` (71), c2 `lower_tray_height` + `upper_tray_height` (48 + 24), c3 `tray_depth` (65); each design's `top_above_rim` sets where its top sits relative to 194 |
| 4 | Floor length × width | *scan* 174 × 175 (rear end) to 180 (front end). Wall drafts (range over the scans): **rear 17.2°** (16.3–17.3), front ≈ 5° (4.5–7.6), left ≈ 2° (1.7–2.9; the model keeps TrueDepth's ≈ 1.7°), right ≈ 1° (0.5–1.2). | `front_draft` (5°), `rear_draft` (17°), `side_draft` (2°) in all three designs; c3 `caddy_draft` (3.5°) for the caddy walls facing the saddle |
| 5 | Side ledges: height below rim, width, length | *scan* none of 2 mm or more on either side wall. A row of slots runs along the top of the front and rear walls (photos only). | Nothing rests on ledges: the designs hang on the rim edge (section 9). c1 `side_reliefs` = 0 (the aftermarket tray's wall reliefs have nothing to clear). |
| 6 | Factory tray L × W × H, wall, tabs | Not in scan (tray removed) | Reference only |
| 7 | Corner radius at rim / floor | *scan* plan corners ≈ 3 (2–5); floor-to-wall fillet ≈ 3 (TrueDepth; the LiDAR scans round them to 10–20) | c1 `outer_corner_radius` (8), c2/c3 `corner_radius` (8 / 13): all larger than the bin's, so they clear its corners |
| 8 | Lid clearance above rim; hinge/latch intrusion, hinge end | *scan* the hinge is at the **rear** end. Clearance under the closed lid is not measured (lid open in every scan). | c1 and c3 stop 1 mm below the side-wall tops, so they need none. c2 stands 3 mm above them and its upper tray 24 mm more: it needs ≈ 29 mm under the closed lid. |
| 9 | Obstructions (USB, drain holes, latch catch, felt) | *scan* nothing of 2–3 mm or more inside the bin. The felt mat adds no measurable thickness. | Nothing to cut around |

**Cavity at the designs' depths.** 65–72 mm below the rim (122–129 mm above the felt), the cavity is ≈ 223–226 mm long and ≈ 178 (rear end) to 186 (front end) mm wide. The rear wall leans out 17.2°, so it costs ≈ 22 mm of length over those 72 mm. A tub with a 3.5–4.5° draft that matches the rim length will hit it. The whole bin is 194 mm deep, so the designs use only its top third. A drop-in insert standing on the floor could be up to ≈ 190 mm tall, less whatever clearance the lid needs. Every wall leans outward going up, so anything that fits the cavity can be lowered straight in.

## 6. Scans (2026-11-29)

All five scans were made with the iPhone app "3D Scanner App" (v2.6) on an iPhone 17 Pro Max, with the factory tray removed and the lid open. Each folder holds one `<timestamp>/` capture; the app title is in quotes.

| Scan | Folder ("title") | Data used | Quality | Used for |
|---|---|---|---|---|
| TrueDepth | `ArmRestScan_4/2026_11_29_18_25_09/` ("ArmRest_3") | 627 depth maps (`depth_*.exr`, 640 × 360, metres, 0.12–0.8 m away), with the app's optimized poses for 75 of them | ≈ 1.4 mm noise per point; corners resolved to ≈ 2 mm | Shape, corners, rim edge, lengths, widths, drafts |
| LiDAR mesh, 5 mm | `ArmRestScan_5/2026_11_29_18_35_15/` ("ArmRest_4") | `export_refined.obj` | Smooth; corners and rim edge rounded to ≈ 10 mm | Lengths, widths and drafts below 170 mm |
| LiDAR mesh, 11 mm | `ArmRestScan_2/2026_11_29_18_17_07/` ("ArmRest_1") | `export_refined.obj` (9.4k vertices), sampled at 1 point per mm² | Corners and rim edge rounded to ≈ 20 mm | Lengths, widths and drafts below 170 mm |
| LiDAR raw depth | `ArmRestScan_3/2026_11_29_18_21_31/` ("ArmRest_2") | 1298 depth maps (`depth_*.png`, 256 × 192, mm), each with a confidence map (`conf_*.png`, 0–2; only 2 used) and an ARKit pose (`frame_*.json`) | Poses drift ±5–11 mm over the capture; 2–4 mm between frames | Lengths, widths below 85 mm, drafts |
| LiDAR raw depth | `ArmRestScan_1/2026_11_29_18_00_12/` ("ArmRest") | 605 depth maps, same format | Poses drift ±3–6 mm; few frames see both side walls | Lengths, drafts |

- **Not used:** the TrueDepth scan's own fused mesh (doubled ghost walls make the bin ≈ 10 mm too long), the `points.ply` preview in `ArmRestScan_3`, and the mesh in `ArmRestScan_1`, which has only ≈ 1,000 vertices. Its `measurements.json` is empty.
- **TrueDepth processing.** The 75 posed depth frames were back-projected and placed with their poses; they match each other to about ±1.5 mm. Three frames with pose errors over 4 mm (176, 277, 593) were dropped, and the other 72 were combined into one point cloud.
- **Raw-LiDAR processing.** The confident points (34.9 M for scan 3, 11.8 M for scan 1) were back-projected. Because the poses drift, combining all frames blurs the walls, so every number was measured **within single frames**:
  - **Height zero:** each frame's own view of the floor.
  - **Lengths:** from frames that see both end walls (30–200 frames per height; middle half within 2–4 mm).
  - **Drafts:** from straight-line fits per frame.
  - **Widths:** only where enough frames see both side walls: scan 3 below 85 mm, never in scan 1. Higher up, the near side wall is seen edge-on and smeared outward, giving a false ≈ 207 mm.
- **Mesh processing.** The LiDAR meshes smooth the rounded rim edge down into the walls: from ≈ 170 mm up, the 11 mm mesh reads up to 13 mm too wide. Their numbers are used below 170 mm only.
- **Frame.** All scans are in ARKit world coordinates, with +Y up along gravity (checked by projecting the 5 mm mesh back into its photos). The floor plane was fitted and the bin turned about the vertical so that its walls line up with the axes. The front is identified by the drive-mode buttons just past the steeper end wall (frame 100 of the 5 mm mesh scan) and by the console surface there, 157 mm above the felt. The rear wall slopes 17°, rises to ≈ 200 mm, and then flattens into the rear trim, where the lid hinge is.
- **Method.** Each wall's position is the median of the scan points on it in 5 mm height bands, taken across its middle part. The side walls are also measured near each end, to catch the plan taper.

**Agreement.** Length and mid-length width at each height, in mm. The model uses the median of each row, except where marked †.

| Height above felt | 25 | 65 | 105 | 145 | 175 |
|---|---|---|---|---|---|
| Length, TrueDepth | 185.5 | 200.8 | 216.1 | 231.6 | 244.5 |
| Length, LiDAR mesh 5 mm | 181.6 | 198.6 | 215.5 | 232.4 | 243.8 |
| Length, LiDAR mesh 11 mm | 184.0 | 199.9 | 216.0 | 233.4 | 245.5 |
| Length, LiDAR raw (scan 3) | 186.6 | 203.4 | 219.2 | 234.7 | 247.1 |
| Length, LiDAR raw (scan 1) | 182.5 | 199.3 | 216.2 | 232.3 | 244.4 |
| **Length, model** | **184.0** | **199.8** | **216.1** | **232.4** | **244.5** |
| Width, TrueDepth | 176.4 | 177.4 | 179.2 | 181.9 | 183.9 |
| Width, LiDAR mesh 5 mm | 178.1 | 178.9 | 181.2 | 184.1 | 187.5 † |
| Width, LiDAR mesh 11 mm | 178.8 | 180.1 | 181.5 | 183.4 | 192.2 † |
| Width, LiDAR raw (scan 3) | 178.0 | 179.7 | – | – | – |
| **Width, model** | **178.1** | **179.3** | **181.1** | **183.4** | **185.7** |

† Rim-edge smoothing in the meshes, not used. At 175 mm the model takes TrueDepth plus the +1.8 mm by which the LiDAR scans read wider lower down.

- **Length:** four scans lie within ≈ 2.5 mm of the median at every height. They spread ≈ 4 mm at 25 mm and under 2 mm from 105 mm up. Scan 3 reads 2–4 mm longer throughout and is outvoted.
- **Width:** every LiDAR scan reads 1.5–2.7 mm wider than TrueDepth (the median 1.6–2.0 mm), so the model's side walls sit ≈ 1 mm further out than TrueDepth's.
- **Shape:** all five scans show the same 16–17° rear wall. The TrueDepth front wall (4.5°) is the steepest of the five; the model's front wall leans ≈ 5° (median of the lengths). Every scan that sees the side walls end to end shows the bin widening toward the front, mostly on the driver side. The 11 mm mesh shows more taper: 7–8 mm wider at the front end than at the rear end over 120 mm, both walls angling out. TrueDepth shows ≈ 5 mm; the model keeps TrueDepth's taper.
- **Scale:** the absolute scale relies on the phone and has not been checked against a ruler. Five captures and two sensors agree, which argues against a scale error, but a tape check of one length and one width is still worthwhile.

Cavity size by height above the felt (consensus, as modelled):

| Height above felt | 0 | 15 | 45 | 85 | 125 | 165 | 175 (throat) | 194 (rim edge) |
|---|---|---|---|---|---|---|---|---|
| Length, front → rear | 174 | 180 | 192 | 208 | 224 | 241 | 245 | 262 |
| Width, rear end / front end | 175 / 180 | 175 / 181 | 176 / 182 | 177 / 184 | 178 / 186 | 182 / 188 | 182 / 189 | 194 / 199 |
| Width, mid-length | 178 | 178 | 179 | 180 | 182 | 185 | 186 | 196 |

## 7. 3D model of the cavity

`src/reference_bin_cavity/sorento_armrest_bin_cavity.py` (`cad run` it). It uses the designs' frame: −X front, +Y driver's side, Z = 0 on the felt, XY centred on the throat. The model is a ruled loft through the consensus sections at 0, 25, 65, 105, 145, 175, 185 and 194 mm, with 3 mm corners and a 3 mm floor fillet. The section table is in `bin_geometry.py` beside it, which the three designs also import (section 9): a correction to the table resizes the cavity model, the gauges and every design together. Models:

- `bin_cavity`: the air volume of the bin, ≈ 7.5 L. It is checked against each scan (meshes and point clouds up to 170 mm, raw scans by single-frame length):
  - **TrueDepth:** points sit a median of 1.3 mm from the surface, with 90% within 3.1 mm. The end walls are within 0.3 mm; the side walls are ≈ 1.2 mm inside, because the model takes the wider LiDAR width.
  - **LiDAR mesh 5 mm:** median 0.7 mm, 90% within 2.4 mm, every wall within 1.0 mm.
  - **LiDAR mesh 11 mm:** median 0.9 mm, 90% within 2.4 mm, every wall within 1.6 mm.
  - **LiDAR raw, scan 1:** lengths within 0.5 mm from 65 mm up, 1.5 mm short at 25 mm.
  - **LiDAR raw, scan 3:** lengths 2.3–3.6 mm longer: the outlier.
- `bin_shell`: the walls around the cavity, plus a flat deck at rim height. The wall thickness and the deck are not measured. Put a design in an assembly with it and run `cad model interference` to find where the design hits the bin.
- `max_insert_envelope`: the cavity shrunk by `fit_clearance` (default 1.5 mm) on every wall and raised by it off the floor. This is the largest drop-in insert that still slides in. The scans disagree by up to ≈ 1.5 mm per wall, and near the front end the 11 mm mesh is up to ≈ 2 mm wider than the model. Keep `fit_clearance` at 1.5 mm or more until a tape check confirms the sizes.
- `bin_cavity_assembly`: the shell and the envelope together.

Exports (STEP, STL and GLB) are in `exports/reference_bin_cavity/`. Not modelled: the lid and its clearance, the rim slots, the front lip and the rear trim above the rim.

## 8. Test print: cavity gauges

Before the designs are resized to the cavity model, four printed gauges check it in the car. `src/reference_bin_cavity/cavity_test_gauges.py` makes them; STL, 3MF and STEP of each are in `exports/reference_bin_cavity/` (`cavity_gauge_z25|z105|z145|z175`), with `cavity_gauges_in_bin.glb` showing where each should come to rest.

Each gauge is an 8 mm band of the modelled cavity, cut at one of the measured heights of section 6, as a 2.4 mm ring with two cross ribs and a label ("Z 175", "< FRONT"). Its outer face *is* the modelled wall over that band. Every wall leans outward going up, so a ring lowered into the bin stops where its outer face meets the walls. If the model is right, it stops level, with its underside at its labelled height, and touches all four walls.

| Gauge | Underside length × width at the cross rib (mm) | Underside should rest at (above felt) | Ring top below the side-wall tops | 1 mm of length moves it | 1 mm of width moves it | PETG |
|---|---|---|---|---|---|---|
| `cavity_gauge_z25` | 184.0 × 177.2 | 25 | 161 | 2.6 mm | 41 mm | 33 g |
| `cavity_gauge_z105` | 216.1 × 179.9 | 105 | 81 | 2.5 mm | 20 mm | 36 g |
| `cavity_gauge_z145` | 232.4 × 182.3 | 145 | 41 | 2.5 mm | 15 mm | 37 g |
| `cavity_gauge_z175` (throat) | 244.5 × 184.7 | 175 | 11 | 1.6 mm | 13 mm | 38 g |

"Moves it" is how far the rest height shifts for 1 mm of error in the cavity's length or width there; the ring sinks lower in a bigger bin. The side walls are nearly vertical (1–2°), so the ring's height is very sensitive to width and much less to length. That is why each reading below also checks which walls the ring touches.

**Print.** Flat, as exported (text up), PETG or PLA, 0.2 mm layers, no supports. The largest footprint is 251 × 191 mm (the Z175 ring's top); it needs a 256 mm bed. Start with `z175` (the throat, which decides whether a hanging tub fits) and `z145` (the concepts' tub depth).

**Test.** Leave the felt mat in, as in the scans: heights are measured from its top.

1. Hold the ring level, "< FRONT" toward the front of the car (the console buttons), text up. Lower it into the bin and let go. Do not press it down: on 1–2° side walls it wedges easily. A light tap on the label is fine.
2. Rest height: stand a steel rule on the felt through an open quadrant and read the ring's underside, once near the front end and once near the rear end. For `z175`, measuring from the ring top down from a rule laid across the side-wall tops is easier (11 mm expected).
3. Contact: slide a strip of printer paper (≈ 0.1 mm) down between the ring and each of the four walls. Note which walls grip it and which leave a gap; measure a gap with more paper strips or a feeler gauge.
4. Photo of each ring seated, from above, with the rule in view.

**Reading it** (Δz = measured rest height − labelled height):

| Result | Meaning |
|---|---|
| Within ±2 mm, level, paper grips at all four walls | Model right at this height: length within ≈ ±1 mm, width within ≈ ±0.2 mm. Good to design to. |
| Higher (Δz > 0), **side walls** grip, ends gap | Bin is narrower than modelled: width = model width − Δz / (mm per 1 mm width from the table). Each end gap adds that much length. |
| Higher, **end walls** grip, sides gap | Bin is shorter: length = model length − Δz / (mm per 1 mm length). Each side gap adds that much width. |
| Lower (Δz < 0), end walls grip | Bin is longer by |Δz| / (mm per 1 mm length), and wider by twice the side gap. |
| Tilts (front and rear heights differ by more than ≈ 3 mm) | The drafts are off: the low end's wall leans out more than modelled. Note both heights. |
| `z175` will not go in at all | The throat is smaller than 244.5 × 182–189 mm somewhere; note where it catches. |

Example: `z145` rests 6 mm high, gripping the side walls, with 1 mm gaps at both ends. The width there is 182.3 − 6/15 ≈ 181.9 mm, and the length is 232.4 + 2 × 1 ≈ 234.4 mm at the height it rests (151 mm), against the model's 234.8 there.

FDM usually prints outer sizes 0.1–0.3 mm oversize. That makes a ring sit a few millimetres high on width alone, so a ring a few millimetres high is still a pass. If a rule across the printed ring's rib reads more than 0.3 mm over the table's width, set `gauge_clearance` (mm off every face) and reprint, or subtract it from the result. The table's numbers are the model's, so report the raw readings: they convert straight into corrections of the section table in `bin_geometry.py`.

Not tested by the gauges: the rounded rim edge above 183 mm, the deck around the opening, and the clearance under the closed lid (checklist item 8). A design with a flange on the rim still needs those measured.

## 9. The designs, sized to the scan (2026-11-30)

All three concepts now take their outer shape from the section table in `src/reference_bin_cavity/bin_geometry.py`, not from the 288 × 211 mm listing. Each concept keeps its layout. Its outside works like this:

- **Tub.** The tub runs from the part's floor up to the throat (175 mm above the felt). Its walls lean like the bin's: `front_draft` 5°, `rear_draft` 17°, `side_draft` 2°. `bin_geometry.fit_box` makes it the largest such box that stays `fit_clearance` (1.5 mm) inside every scanned wall. The narrower end sets each side wall, because the driver-side wall angles out toward the front.
- **Collar.** Above the throat, the tub flares out at 45° until it meets the rounded rim edge, less the clearance, and follows that edge up to the part's top. This replaces the flange: **the part hangs on the rim edge**, which centres it like a countersink. Nothing rests on the deck, the front lip or the rear trim, none of which are measured. With 1.5 mm clearance and the rim edge's slope, expect the part to settle ≈ 2–3 mm below its modelled height.
- **Bed.** At the top, the rim edge is ≈ 259 mm long. Each part's collar is trimmed at the rear to `bed_size` − 1 (255 mm), so every part fits a 256 mm bed. Only the top few millimetres of the rear collar become vertical.
- **Frame.** Each design is modelled in the bin's frame: X = Y = 0 on the throat centre, and the part's underside at `Z_BASE` above the felt. To check a part against the bin, put it at `Pos(0, 0, Z_BASE)` in an assembly with `bin_shell`.

| Concept | Top | Underside (above felt) | Outside at the throat | Inside at the floor | Part size |
|---|---|---|---|---|---|
| c1 drop-in tray | 1 mm below the side-wall tops (`top_above_rim` −1) | 122 | 240.4 × 175.5 | 213.7 × 166.8 | 255 × 194.8 × 71 |
| c2 lower tub | 3 mm above them (+3), so the upper tray swings clear of the rim edge and the 196 mm front lip | 150.5 | 240.7 × 175.7 | 225.1 × 168.8 | 255 × 198.4 × 49.5 |
| c3 outer frame | 1 mm below them (−1) | 128 | 240.4 × 175.5 | 215.9 × 167.1 | 255 × 196.2 × 65 |

Layout changes the smaller tubs forced:

- **c1.** `front_bay_length` 62 → 50 and `trough_length` 104 → 70, so the 88.5 mm row of coin rings still fits. `side_reliefs` = 0: the listing's wall reliefs have no ledge to clear (item 5).
- **c2.** The upper tray is now the lower tub's outline at its top (249 × 177, was 264 × 188); its bays are placed from its front wall. The pivot is inset 12 mm from the walls at the boss top, not the floor: the 17° rear wall would otherwise move it 14 mm in from the corner.
- **c3.** The caddies follow the frame's walls: the front caddy's front wall leans 5° and the rear caddy's rear wall 17°. The walls facing the saddle keep `caddy_draft` 3.5°. The caddies are 119 × 176 and 126 × 176 (were 135.5 × 195) and are no longer interchangeable. Only the front caddy keeps the lid-latch relief. The rear caddy's end pocket is 45 mm (was 48) so its spine still carries the folded handle.

All parts pass `cad model dfm --process printing --technology fdm --build-volume 256x256x256`. In the bin, a check of every part at its modelled height finds no overlap with the scanned walls. The c3 TPU liners still fail on hairline slivers of their hatch tread, as they did before this change.

**Before printing a full part,** print its `fit_test_ring`: the top 22–26 mm, from the collar down past the throat. It should drop in and rest on the rim edge, level, ≈ 3–4 mm below the side-wall tops for c1 and c3, and ≈ 0–1 mm above them for c2. If it rests higher, the rim edge is smaller than the scan; if it drops in loose, it is larger. Correct the section table, not the designs.

## Sources

- [Autocar India — Kia Sorento launched at Rs 27.99 lakh](https://www.autocarindia.com/car-news/kia-sorento-launched-at-rs-2799-lakh-440657)
- [Kia India — Sorento specs](https://www.kia.com/in/our-vehicles/sorento/specs.html)
- [Team-BHP — Kia Sorento review (interior / armrest)](https://www.team-bhp.com/forum/official-new-car-reviews/312958-kia-sorento-review.html)
- [CarWale — Sorento diesel AWD first drive](https://www.carwale.com/kia-cars/sorento/expert-reviews/kia-sorento-diesel-automatic-awd-first-drive-review/)
- [CarsGuide — 2026 Sorento dimensions](https://www.carsguide.com.au/kia/sorento/car-dimensions/2026)
- [ECOZEN 2-pc organizer set (Amazon)](https://www.amazon.com/ECOZEN-Organizer-2021-2026-Kia-Sorento/dp/B0GWMPYZW4)
- [3-pc organizer set (Amazon)](https://www.amazon.com/Center-Console-Organizer-2021-2026-Sorento/dp/B0GWMMXF7M)
- [CDEFG MQ4 armrest tray (Amazon.ae)](https://www.amazon.ae/CDEFG-Sorento-Console-Organizer-Accessories/dp/B0D22F158W)
- [Armrest cover sizes for MQ4 (Amazon UK)](https://www.amazon.co.uk/console-Sorento-2021-2024-Multifunctional-Console/dp/B0FS61FQ67)
- Aftermarket MQ4 armrest tray listing, 11.34" × 8.31" × 2.8": the source of the designs' 288 × 211 mm. The URL was not recorded; the listing photos are `references/Sorento_Arm_Rest_1.jpg` and `references/Sorento_Arm_Rest_2.jpg`.
- 3D-model search: [yeggi "kia sorento console"](https://www.yeggi.com/q/kia+sorento+console/) and MakerWorld. Neither has an MQ4 armrest organizer; the only Sorento console models are for 2010–2014 generations.
