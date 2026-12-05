# Kia Sorento (India, 2026) — centre armrest bin: reference measurements

Research done 2026-11-26. **No source publishes the interior dimensions of the armrest bin.** That includes Kia India, Kia's global parts and owner's-manual sites, forums, and free 3D-model sites. Sections 1–3 are confirmed context or indirect bounds.

On 2026-11-29 the bin was scanned five times in the car with an iPhone 17 Pro Max (section 6):

- once with TrueDepth;
- twice with LiDAR, as fused meshes;
- twice with LiDAR, as raw depth frames.

Section 5 holds the cavity sizes taken from those scans; they replace the estimates in section 3. The shape comes from the TrueDepth scan, and each size is the median of the scans that measure it reliably. Four of the five lie within about 2.5 mm of the median, and the fifth reads 2–4 mm longer, so expect about ±2 mm on the numbers. They are still not tape measurements: check one length and one width with a rule before printing a final part.

A 3D model of the cavity built from these numbers is in `src/reference_bin_cavity/` (section 7). All three designs are sized to it (section 9).

A sixth scan on 2026-11-30 (photogrammetry, aimed at the rim) found a slotted strip along the rear half of each side wall, the factory sliding tray's mount. It is now in the cavity model (section 10); the designs keep clear of it since 2026-12-06 (section 9).

**On 2026-12-05 the bin was scanned with a Creality structured-light scanner (section 11). That scan now sets every number in the cavity model.** It is a 0.6 mm mesh of the whole bin; its walls sit within 0.1–0.4 mm of straight lines. It shows the iPhone consensus was 2–4 mm short and up to 3 mm narrow near the top. The 15 mm rounded rim edge the iPhone scans showed is not there: the walls run straight up to ≈ 190 and curl over in a small bead. The slotted strips stand 2.9–4.5 mm proud of the wall, and carry four tabs per side, each with a slot behind it (the factory tray's hooks go there). Sections 5–10 are kept as the record of the iPhone work; where section 11 changes them, they say so. On 2026-12-06 the three designs were adapted to it: they now step in past the strips and rest on the ledges under the bin's top, with the strips' tabs in notches in their rims (section 9).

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
- Implication for the design: an organizer can either **replace the factory tray** (same mount, full length or split) or be a **drop-in insert** that sits on the bin floor below/around it. There are no ledges (next bullet): the tray hangs on a slotted strip along the rear half of each side wall (section 10).
- **The scans (section 6) do not confirm the side ledges.** All five were taken with the factory tray removed. Both side walls run smooth and straight from floor to rim, with no step of 2 mm or more. Instead, scan 6 (section 10) shows a **slotted strip just under the rim along the rear half of each side wall** (not on the front and rear walls, as these notes first guessed): four windows and two pairs of fins. That rear half matches the factory tray's half-length. The bin is also much deeper than "deep" suggested: 194 mm.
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

The scans (section 5) have since covered items 1–5, 7 and 9. Still needed in the car: items 6 and 8. The Creality scan (section 11) has metric scale, so the tape check of items 1 and 2 is now a cross-check, not a correction.

## 5. Measured

Numbers refer to the checklist above. Parameters are the `model.param` names in the design scripts (c1 = `concept_1_drop_in_tray`, c2 = `concept_2_cantilever`, c3 = `concept_3_bento`).

Values marked *Creality* come from the structured-light scan of 2026-12-05 (section 11) and are what the cavity model is built to (section 7); *iPhone* values are the five-scan consensus of 2026-11-29 (section 6), kept for the record. All are inner surfaces, with heights measured from the felt's mean surface. **Rim** is the crest of the bead the walls curl over into: 192.7 along the front lip, rising along the side walls from 193 at the front end to 197.8 at X = +124 (one plane, `bg.crest_z`), then climbing at the rear corners to the top of the step behind the rear ledge, 201.5. The section table stops at **192.5** (`RIM_Z`), just under the crest's lowest point; the designs' heights are set from it. The cavity model carries on up to the crest itself (section 7). The **throat** (175 mm above the felt) is kept as a reference height: the designs' tubs end there. "Rear end" and "front end" widths are measured 70 mm either side of the throat's mid-length. Left and right are the car's; right is the driver's side (RHD).

| # | Measurement | Value (mm) | Sets |
|---|---|---|---|
| 1 | Opening length at rim / 20 mm below | *Creality* 246.7 at the throat; 252.2 at 185; 261.4 at 192.5, where the rear wall rounds over. *iPhone* 245 at the throat, ≈ 262 at a 194 "rim edge". | Every design's tub length, computed from the section table (section 9), less `fit_clearance` (1.5) per wall |
| 2 | Opening width, front / rear | *Creality* throat 192.3 / 185.4 (mid-length 188.9); 196.0 / 189.2 at 192.5. A symmetric trapezoid: each side wall angles out 1.3–1.5° in plan. *iPhone* 189 / 182 at the throat, ≈ 199 / 194 at the rim edge. | Every design's tub width, the same way. The tubs are rectangles, so the narrower rear end sets their width. |
| 3 | Depth to felt floor, front / centre / rear | *Creality* front lip crest 192.7 (level across the width); side-wall crest 193.1 at the front end to 197.6 at X = +110; at the rear the wall rounds over onto a ledge at 193–194, then a vertical step to the rear trim at ≈ 200. *iPhone* 196 / 194 / ≈ 200. | c1 `total_height` (71), c2 `lower_tray_height` + `upper_tray_height` (48 + 24), c3 `tray_depth` (65); each design's `top_above_rim` sets where its top sits relative to `RIM_Z` (now 192.5, was 194) |
| 4 | Floor length × width | *Creality* 178.5 × 175.3 (rear end) to 180.8 (front end). Drafts: **rear 16.2°**, front 5.7°; the side walls stand upright from the floor to ≈ 50 mm, then lean out ≈ 3° (2.4° averaged from 45 to 175). *iPhone* 174 × 175–180; rear 17.2°, front ≈ 5°, sides 1–2°. | `front_draft` (5°), `rear_draft` (17°), `side_draft` (2°) in all three designs; c3 `caddy_draft` (3.5°) for the caddy walls facing the saddle |
| 5 | Side ledges: height below rim, width, length | *Creality* the slotted strip along the rear half of each side wall (X 6 to the rear wall): three pads standing **2.9–4.5 mm** into the bin (deeper toward the rear), from a bevel at Z 177.6–187 up to a shelf at 188.2–190.7, parted by two 5.5 mm gaps, with fins down to Z 176.5 beside the gaps. On the shelf stand **four tabs per side**, 3.8–3.9 mm tall, with a **≈ 1.8 mm slot** behind each, down to the shelf (section 11, table there). No other ledge. | Nothing rests on ledges: the designs hang on the rim edge (section 9), which section 11 shows is not there. c1 `side_reliefs` = 0. c1 and the c2 lower tub run into the strips (section 9). The tabs and slots are where a tray can hook on. |
| 6 | Factory tray L × W × H, wall, tabs | Not in scan (tray removed) | Reference only |
| 7 | Corner radius at rim / floor | *Creality* plan corners 7–8 at the front, 5–6 at the rear (model 6); the floor fillet is hidden by the felt (model 3). *iPhone* ≈ 3 / ≈ 3. | c1 `outer_corner_radius` (8), c2/c3 `corner_radius` (8 / 13): all larger than the bin's, so they clear its corners |
| 8 | Lid clearance above rim; hinge/latch intrusion, hinge end | *scan* the hinge is at the **rear** end. Clearance under the closed lid is not measured (lid open in every scan). | c1 and c3 stop 1 mm below `RIM_Z`, so they need none. c2 stands 3 mm above it and its upper tray 24 mm more: it needs ≈ 29 mm under the closed lid. |
| 9 | Obstructions (USB, drain holes, latch catch, felt) | *Creality* nothing on the walls except the strips. The felt mat waves ±2 mm, its front-left corner lifts ≈ 5 mm, it leaves a 1–4 mm gap along the right wall, and it has a 6 × 12 mm notch, ≈ 5 mm deep, at the foot of the rear wall on the centre line. | Nothing to cut around; keep a part's underside ≥ 2 mm off the felt's mean surface |

**Cavity at the designs' depths** (Creality). 122–129 mm above the felt, the cavity is ≈ 225–228 mm long and ≈ 179 (rear end) to 185 (front end) mm wide. The rear wall leans out 16.2°, so it costs ≈ 20 mm of length over the top 70 mm. Every wall leans outward going up, except that the side walls stand upright for the bottom ≈ 50 mm, so anything that fits the cavity can be lowered straight in. The slotted strips are the exception: their pad faces are 182.5 mm apart at the front end (X 10), 178.6 at X 70 and 173.6 at the rear end; anything wider must stay below Z 176.5.

Cavity size by height above the felt (Creality, as modelled):

| Height above felt | 0 | 25 | 45 | 85 | 125 | 145 | 175 (throat) | 185 | 192.5 (table top) |
|---|---|---|---|---|---|---|---|---|---|
| Length, front → rear | 178.5 | 188.1 | 195.7 | 211.1 | 226.7 | 234.6 | 246.7 | 252.2 | 261.4 |
| Width, rear end / front end | 175.3 / 180.8 | 174.8 / 180.7 | 174.6 / 180.9 | 175.7 / 182.0 | 179.1 / 185.3 | 181.4 / 187.9 | 185.4 / 192.3 | 187.2 / 194.1 | 189.2 / 196.0 |
| Width, mid-length | 178.1 | 177.8 | 177.8 | 178.9 | 182.2 | 184.6 | 188.9 | 190.7 | 192.6 |

## 6. Scans (2026-11-29)

**Superseded by the Creality scan (section 11)**, which has metric scale and ≈ 10× the resolution. Against it, the median of these scans was 2–4 mm short at every height and up to 3 mm narrow near the top. The "outlier" scan 3 had the lengths right to within 1.5 mm. The meshes had also smoothed the rim bead into a 15 mm flare. Kept as the record of how the earlier model was made. The scan folders below were deleted on 2026-12-06.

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
- **Shape:** all five scans show the same 16–17° rear wall. The TrueDepth front wall (4.5°) is the steepest of the five; the model's front wall leans ≈ 5° (median of the lengths). Every scan that sees the side walls end to end shows the bin widening toward the front, mostly on the driver side. The 11 mm mesh shows more taper: 7–8 mm wider at the front end than at the rear end over 120 mm, both walls angling out. TrueDepth shows ≈ 5 mm; the model keeps TrueDepth's taper, split equally between the two side walls (section 7).
- **Scale:** the absolute scale relies on the phone and has not been checked against a ruler. Five captures and two sensors agree, which argues against a scale error, but a tape check of one length and one width is still worthwhile.

Cavity size by height above the felt (iPhone consensus, as modelled until 2026-12-05; the current table is in section 5):

| Height above felt | 0 | 15 | 45 | 85 | 125 | 165 | 175 (throat) | 194 (rim edge) |
|---|---|---|---|---|---|---|---|---|
| Length, front → rear | 174 | 180 | 192 | 208 | 224 | 241 | 245 | 262 |
| Width, rear end / front end | 175 / 180 | 175 / 181 | 176 / 182 | 177 / 184 | 178 / 186 | 182 / 188 | 182 / 189 | 194 / 199 |
| Width, mid-length | 178 | 178 | 179 | 180 | 182 | 185 | 186 | 196 |

## 7. 3D model of the cavity

`src/reference_bin_cavity/sorento_armrest_bin_cavity.py` (`cad run` it). It uses the designs' frame: −X front, +Y driver's side, Z = 0 on the felt, XY centred on the throat. Since 2026-12-05 the model is a ruled loft through the Creality sections (section 11) at 0, 25, 45, 65, 85, 105, 125, 145, 160, 175, 180, 185, 188, 191 and 192.5 mm, with 6 mm corners (`corner_radius`) and a 3 mm floor fillet. The section table is in `bin_geometry.py` beside it, which the three designs also import (section 9): a correction to the table resizes the cavity model, the gauges and every design together.

The scanned rows are kept as `SCANNED_SECTIONS`. The model uses `SECTIONS`, which is the same rows made symmetric about the throat's centre line: each row keeps its length and its width at each end, and the two side walls share the plan taper and lean equally. This followed the first gauge fit in the car (2026-11-30), and the Creality scan confirms the bin is symmetric (section 11). Its rows were already within ≈ 0.5 mm of symmetric. Models:

- `bin_cavity`: the air volume of the bin from the felt up to the rim crest, 7.71 L (with the strips cut out). Checked against the Creality scan: 200k points on the walls between 20 and 192 mm sit a median of +0.03 mm from the model, 90% within 0.73 mm. Every wall's median in every height band is within 0.4 mm. The strips (pads, shelf, tabs, slots, fins and the upper wall behind the slots) are within 0.43 mm for 90% of their points (`tools/creality/s_validate_strips.py`); the gaps between the pads are the worst, 0.5 mm inside the real wall (the side wall's local bow). The model is slightly inside the real wall at the corners: the side walls bow ≈ 1 mm, and the model's lines are fitted to their middle. It is also slightly inside along the front lip above 186, where the bead starts.
- `bin_shell`: the walls around the cavity up to the crest, plus a deck whose top follows the crest. The wall thickness and the deck are not measured. Put a design in an assembly with it and run `cad model interference` to find where the design hits the bin.
- `max_insert_envelope`: the cavity shrunk by `fit_clearance` (default 1.5 mm) on every wall and raised by it off the floor, with the strips grown by it. This is the largest drop-in insert that still slides in. The scan's walls are within ≈ 0.5 mm of the model, so 1.0 mm would do. The felt (±2 mm, a lifted corner) argues for keeping a part's underside off the floor.
- `bin_cavity_assembly`: the shell and the envelope together.

**Top: the rim crest** (since 2026-12-05). All three models end at the crest of the rim bead, not at a flat height:
  - **Crest** (`bg.crest_z(x)`, level across the bin): along the front lip and both side walls it is one plane, Z = 195.32 + 0.0199 X (1.14°). That gives 192.8 at the front lip and 197.8 at X 124. Its fit to the scan's side crests is rms 0.05 mm, max 0.15, and the front lip, 192.7, lies on it. Toward the rear corners it climbs into the rear trim: 198.5 at X 128, 199.4 at 132, 200.8 at 136, and 201.5 at X 139, the top of the rear step. Left and right agree within 0.3 mm.
  - **Above `RIM_Z`** (192.5) the cavity rises straight up from the 192.5 section. The side and front walls curl outward there, so all of that is air.
  - **At the rear** the cavity reaches back over the ledge (rising from 192.5 to 193.9) to the step at X 139 (`bg.rim_rows`). The step's ends swing in toward the side walls, so its plan corners are 14 mm (`LEDGE_RADIUS`).
  - **Upper wall behind the tabs:** it stands straight up to the crest instead of curling out, and the strip solids carry it there (`STRIP_WALL_TOP_Z`).
  - **Checked against the scan** (`tools/creality/`, scan points above 192.5): along the front lip and the mid rear wall the model reaches at most 0.6 mm past the real surface, and along the side walls past 1 mm at only 12 points. Just above 192.5 at the rear corners and the rear end of the side walls it reaches up to 1.5 mm past it. That is the same corner and side-wall overlap the table rows have just below 192.5 (1.2–1.6 mm).
  - **Asserts:** `check_crest` asserts the top in both `bin_cavity` and `max_insert_envelope`. `tools/crest_check_fault.py` shows it catches a cavity cut flat at `RIM_Z` and one without the rear ledge.

**Wall step (the shallow ledge).** A ledge 0.5–0.8 mm wide runs along the front wall and both side walls, 7.85 mm under the crest and parallel to it (section 11). All three models carry it as a sharp step (`bg.step_z`, `bg.lower_rows`, `bg.upper_rows`): one loft of the lower walls and one of the upper walls, joined at the tilted step plane.
  - **Below the step** the front and side walls carry on at their lean between the 180 and 185 rows.
  - **Above the step** they stand upright, as in rows 188–192.5.
  - **The rear wall** is the same in both lofts, so it has no step, as in the car.
  - **In the envelope** the step rises by `fit_clearance`, as the material under it grows.
  - **Before this change** a loft of level rows smeared the step into a 3 mm slope between rows 185 and 188, at the wrong height at both ends.
  - **Checked against the scan:** within ±0.5 mm of the step, 90% of scan points are now within +0.31 mm of the model on the side walls (was +0.60) and +0.14 on the front wall (was +0.56). Cross-sections put the model's step at 186.3 where the scan has 186.0–186.5 (X −60), and at 187.1 where it has 187.0–187.5 (X −20).
  - **Asserts:** `check_step` asserts it in `bin_cavity` and `max_insert_envelope`, and `tools/step_check_fault.py` shows it catches the smeared version.

The gauges are unchanged: their bands end below the step.

`bin_cavity`, `bin_shell` and `max_insert_envelope` also carry the slotted strips of sections 10–11 (pads, gaps, fins, tabs and the slots behind them). The crest is above every tab, so all three hold the tabs whole with their slots open to the top. `cavity_solid`, which the gauges use, has no strips. `bg.strip_envelope(clearance, z0, z1)` gives the strips' upright envelope, for a part that must pass them going down.

Exports (STEP, STL and GLB) are in `exports/reference_bin_cavity/`. Not modelled: the lid and its clearance, the outward curl of the rim bead between 192.5 and the crest (the model's walls stand straight there, inside it), the rear trim beyond the step, the rounding of the strips' pad ends and tab corners (r ≈ 1–3 mm), and the felt's waviness.

## 8. Test print: cavity gauges

Before the designs are resized to the cavity model, four printed gauges check it in the car. `src/reference_bin_cavity/cavity_test_gauges.py` makes them; STL, 3MF and STEP of each are in `exports/reference_bin_cavity/` (`cavity_gauge_z25|z105|z145|z175`), with `cavity_gauges_in_bin.glb` showing where each should come to rest.

Each gauge is an 8 mm band of the modelled cavity, cut at one of the measured heights of section 6, as a 2.4 mm ring with two cross ribs and a label ("Z 175", "< FRONT"). Its outer face *is* the modelled wall over that band. Every wall leans outward going up, so a ring lowered into the bin stops where its outer face meets the walls. If the model is right, it stops level, with its underside at its labelled height, and touches all four walls.

The gauges were regenerated from the Creality model on 2026-12-05; the table is theirs. Rings printed before that are 2–4 mm short and should rest ≈ 10 (Z25), 7 (Z105) and 6 (Z145) mm below their labels in the real bin. If you still have them, that is a quick check between the two scans.

**Z175 and the strips.** Its band (175–183) reaches the slotted strips' fins (from 176.5) and pad bevels (from 177.6). Those stand 2.9–4.5 mm into the bin along the rear half, and a ring lowered from above has to pass them. Along the rear half (X > 4.5) its side walls step in to clear them by 1 mm (`STRIP_RELIEF`). There the ring does not touch the bin: Z175 checks the end walls and the front half of the side walls only.

| Gauge | Underside length × width at the cross rib (mm) | Underside should rest at (above felt) | Ring top below the rim's lowest point (192.7) | 1 mm of length moves it | 1 mm of width moves it | PETG |
|---|---|---|---|---|---|---|
| `cavity_gauge_z25` | 188.1 × 177.8 | 25 | 160 | 2.6 mm | — (side walls upright) | 33 g |
| `cavity_gauge_z105` | 218.9 × 180.4 | 105 | 80 | 2.6 mm | 11 mm | 36 g |
| `cavity_gauge_z145` | 234.6 × 184.6 | 145 | 40 | 2.5 mm | 7 mm | 37 g |
| `cavity_gauge_z175` (throat) | 246.7 × 188.9 | 175 | 10 | 1.9 mm | 6 mm (front half) | 39 g |

"Moves it" is how far the rest height shifts for 1 mm of error in the cavity's length or width there; the ring sinks lower in a bigger bin. The side walls lean only 0–3°, so the ring's height is more sensitive to width than to length. Z25 is the exception: there the side walls stand upright and only the length seats it. That is why each reading below also checks which walls the ring touches.

**Print.** Flat, as exported (text up), PETG or PLA, 0.2 mm layers, no supports. The largest footprint is 251 × 196 mm (the Z175 ring's top); it needs a 256 mm bed. Start with `z175` (the throat, which decides whether a hanging tub fits) and `z145` (the concepts' tub depth).

**Test.** Leave the felt mat in, as in the scans: heights are measured from its top.

1. Hold the ring level, "< FRONT" toward the front of the car (the console buttons), text up. Lower it into the bin and let go. Do not press it down: on 0–3° side walls it wedges easily. A light tap on the label is fine.
2. Rest height: stand a steel rule on the felt through an open quadrant and read the ring's underside, once near the front end and once near the rear end. For `z175`, measuring the ring top down from a rule laid across the front lip is easier (9.7 mm expected at the front end).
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
| `z175` will not go in at all | The throat is smaller than 246.7 × 185–192 mm somewhere, or the strips stand further in than 2.9–4.5 mm; note where it catches. |

Example: `z145` rests 6 mm high, gripping the side walls, with 1 mm gaps at both ends. The width there is 184.6 − 6/7 ≈ 183.7 mm, and the length is 234.6 + 2 × 1 ≈ 236.6 mm at the height it rests (151 mm), against the model's 237.0 there.

FDM usually prints outer sizes 0.1–0.3 mm oversize. That makes a ring sit a few millimetres high on width alone, so a ring a few millimetres high is still a pass. If a rule across the printed ring's rib reads more than 0.3 mm over the table's width, set `gauge_clearance` (mm off every face) and reprint, or subtract it from the result. The table's numbers are the model's, so report the raw readings: they convert straight into corrections of the section table in `bin_geometry.py`.

Not tested by the gauges: the rim bead above 183 mm, the slotted strips, the deck around the opening, and the clearance under the closed lid (checklist item 8). A design with a flange on the rim still needs those measured.

## 9. The designs, sized to the scan (2026-11-30; seated on the ledges 2026-12-06)

All three concepts take their outer shape from the section table in `src/reference_bin_cavity/bin_geometry.py` (since 2026-12-05 the Creality table, section 11), not from the 288 × 211 mm listing, and each keeps its layout. `exports/concept_*` hold these builds.

**Why they changed on 2026-12-06.** Until then each part hung in the bin by a 45° collar above the throat, on the 15 mm rounded rim edge the iPhone scans showed. The Creality scan found no such edge (the walls run straight up to ≈ 190 and curl over in a small bead), so the collars had nothing to hang on. It also found the slotted strips standing 2.9–4.5 mm proud along the rear half of the side walls; the c1 tray, the c2 lower tub and the c3 frame ran into them by up to 7.6 mm (≈ 4,600–5,600 mm³ each). A first rework that day sat the parts on pads against the two end walls; it cleared the strips but did not use them. The parts now sit on the ledges under the bin's top, as the factory tray does.

**How each part sits now:**

- **Tub.** From the part's floor up to the throat (175 mm above the felt) its walls lean like the bin's: `front_draft` 5°, `rear_draft` 17°, `side_draft` 2°. `bin_geometry.fit_box` makes it the largest such box that stays `fit_clearance` (1.5 mm) inside every scanned wall.
- **Ledge rim.** The part's rim (`bg.ledge_block`) rests on the ledges under the bin's top: the wall step along the front wall and the front half of the side walls (`step_z`, 185.0 at the front wall to 187.5 at X 0), and the strips' shelf along the rear half (`strip_shelf_z`, 188.2 at X 6 to 190.7 at X 127, ≈ 0.6 mm above the step). Its sides are the walls above the step, `ledge_gap` (0.3 mm) in, and the upper wall behind the strips' slots, 0.3 mm off; below the shelf it keeps out of the strip relief, so it bears on the shelf's top. There is no ledge along the rear wall: there the rim keeps the band's clearance. Its underside is the measured ledge, so the part sits at its modelled height (the ledges are good to ≈ ±0.3 mm).
- **Tabs and hooks.** Each strip's four tabs stand in notches in the rim (`bg.strip_tab_notches`, the tab 0.3 mm bigger all round, open below and above: the tabs show through the rim). Between each notch and the wall, the rim hangs down into the tab's slot to the shelf as a hook, 0.9–1.3 mm thick (each slot is 1.6–1.9 mm wide), 3.5–5.5 mm tall in c1 and c3. The notches locate the part along and across the bin to ±0.3 mm.
- **Bearing.** Lowered 0.1 mm into the reference bin, the c1 tray bears on ≈ 615 mm² of the strip shelves, 90 of the side walls' step, 33 of the front wall's step and 24 at the front corners; c2 and c3 alike (c3 a little less: its wire notches cut the rim). The front wall's step is only 0.56 mm wide in the model (0.6–1.0 measured), so the rim bears on a strip ≈ 0.26 mm wide there (less `ledge_gap` than the step). Most of the load is on the shelves, which start at X 6, just behind mid-length.
- **Band.** Above the throat the tub flares out at 45° to the cavity less the clearance, carried straight up from a row under the curl (`bg.band_clip_z`: 188, or 191 for a part whose top is 3 mm or more above it). Cut to the curling rows above 191 it would overhang too far to print and end in a knife edge (front lip 35°, rear edge 23° from level). It does not carry the part; the ledge rim grows out of it.
- **Strip relief.** Along the rear half both side walls step in to pass the strips on the way down (`bg.strip_relief`): one plane face per side, 1.5 mm in front of a straight line that clears every pad (2.93 mm deep at X 6 to 4.50 at X 127, at most 0.4 mm in front of a pad), leaning like the side walls so the walls keep their thickness. At its front it turns out to the wall at 1 in 2 with 12 mm corners in plan (a sharp corner there made the rim fillet self-intersect). It cuts ≈ 0 mm into the tub's side at X 6, 1.7 at X 60 and 4.0 at X 120. Inside, the walls follow it at their thickness (`strip_relief(..., wall=)`).
- **Height.** `top_above_rim` sets the top from `RIM_Z` (192.5): +1.5 for c1 and c3 (was −1), so the rim over the shelf, which rises to 190.9 at the rear, stays 3 mm thick (at −1 it was 0.8 mm at the rear corners, too thin to round or to carry); +5 for c2, whose upper tray must swing over the rim crest (below). At 194.0 c1 and c3 stand 1.3 mm over the front lip's crest and under the side walls' crest (193.1–197.8). The clearance under the closed lid is not measured.
- **Bed.** Each part is capped at `bed_size` − 1 (255 mm) by trimming the rear of its rim: the rim reaches 255.0–255.6 mm, so ≤ 0.6 mm comes off.
- **Printing.** The rim overhangs the walls below it: ≈ 1.8 mm along the front and the front half of the sides (prints without support), but 5–8 mm over the strips' shelf, where the pads leave no room to chamfer it. Print with support from the build plate under that flange (it lies outside the part: easy to remove). The printing check estimates ≈ 125,000 mm³ of support region per part.
- **Frame.** Each design is modelled in the bin's frame: X = Y = 0 on the throat centre, the part's underside at `Z_BASE` above the felt. To check a part, put it at `Pos(0, 0, Z_BASE)` in an assembly with `bin_shell`, or run `tools/fit_check.py`.

| Concept | Top (above felt) | Underside | Outside at the throat | Inside at the floor | Part size |
|---|---|---|---|---|---|
| c1 drop-in tray | 194.0 (`top_above_rim` +1.5) | 123.0 | ≈ 243 × 178 | ≈ 218 × 170 | 255 × 197.6 × 71 |
| c2 lower tub | 197.5 (+5) | 151.0 | 243.3 × 178.8 | 229.9 × 172.3 | 255 × 197.6 × 49.5 |
| c3 outer frame | 194.0 (+1.5) | 129.0 | ≈ 243 × 178 | ≈ 220 × 170 | 255 × 197.6 × 65 |

Layout changes, per design:

- **c1.** `front_bay_length` 50 and `trough_length` 70 (set 2026-11-30, so the 88.5 mm row of coin rings fits). The coin rings stand against the channel wall where the relief moves it in furthest (the coin bay's rear end), and the mats follow the relieved floor. The rim fillet is capped at 0.45 × `wall_thickness` (1.08 mm). `side_reliefs` = 0 (the listing's wall reliefs have no ledge to clear).
- **c2.** The upper tray is the lower tub's outline at its top before the relief (it stays above the strips' tabs, 194.15, and never passes them): 252.1 × 180.4. The pivot is inset 12 mm from the walls at the boss top, the side wall taken where the relief has moved it in; the narrow passenger bay is 45 mm wide at the pivot's X and widens toward the front. The floor ribs end square before the relief. The tray swings over the rim: closed to its 45° stop, the highest point of the bin's top under it is the side-wall crest, 197.68 (the rear ledge, 193.9, where its corner swings back past the rear wall; the deck beyond the side walls is not measured and taken as no higher than their crest). Its underside is at 199.0, so `swing_clearance` (1.0) is met with 1.32; the script asserts it and says what `top_above_rim` would be needed. That made c2 2 mm taller in the bin than before (+5); the 29 mm the closed upper tray needs under the lid is still not measured. Two inner rim edges along the driver-side strip zone take no round and stay sharp (`bg.fillet_top` reports them).
- **c3.** The caddies are sized so that each lip recess keeps `RIM_MIN` (2.5 mm) of frame rim outside it at the top (the frame's wall and the caddy's lip are both 2.5 mm, so the rim outside a recess is only what the band adds: ≈ 0.5 mm at the front). Along the relief that narrows the rear caddy: ≈ 114 × 173 (front) and 121 × 160 (rear) at the rim, were 119 × 176 and 126 × 176. The rear caddy's end pocket is now 39.5 mm (was 45), the most that leaves its spine the folded handle's rest pads. The saddle relief, which clears the saddle top between the two recesses, is split in two halves as wide as each recess (one box as wide as the front recess left a 0.04 mm sliver of rim beside the relief). The frame's rim now takes its full 1 mm round everywhere.

**Checks (2026-12-06).**

- `tools/fit_check.py c1 c2 c3`: every part at its modelled height in the reference cavity model (step, ledge, crest, strips; the deck beyond the crest taken as no higher). No overlap with the walls or the strips, nor with what lies under the strips (pads up to their shelf, tabs up to their tops), which the part would pass through on its way down. Lowered 0.1 mm, the c1 tray, the c2 lower tub and the c3 frame bear only on the ledges (areas above), nowhere else. Planted faults (the part moved 2.5 mm back and 1 mm down; 2 mm sideways; the open upper tray 1.5 mm lower) all show up.
- `cad model interference` on every assembly, and on both poses of `bento_assembly`: no two parts share volume.
- `cad model dfm --process printing --technology fdm --build-volume 256x256x256`: every printed part passes except the c3 TPU liners, which still fail on hairline slivers of their hatch tread, as before. Warnings left: the rim's overhang over the shelf (support, above), thin raised tread (emboss height) on the mats and the c2 floor ribs, and the nylon bushing's warping risk. The hooks are the thinnest walls, 0.9 mm.

**Before printing a full part,** print its `fit_test_ring`: the top of the part from bin height 172 (under the strips) up, 22 mm tall for c1 and c3 and 25.5 for c2. It should drop in past the strips, with the tabs going into its notches and the hooks into the slots, and rest on the ledges all round, level and without rocking, its top at the height in the table. If it will not go down over the tabs, or it rocks, the strips are not where the scan has them; if it drops past the front step, the step is narrower than 0.6 mm (reduce `ledge_gap`). Correct the section table or the strip numbers, not the designs.

## 10. Scan 6: the slotted strips under the rim (2026-11-30)

**Revised by the Creality scan (section 11):** the strips are where this section puts them, but they stand 2.9–4.5 mm *proud* of the wall (not flush). Their face reaches down only to Z ≈ 177.6 (fins to 176.5), and their tops carry four tabs per side with a slot behind each. The "windows" are markings, not openings. There is no 4–8 mm flare in the front half: the side walls there run straight up to the bead. The model now follows section 11; this section is the record of how the strips were found. The scan folder and `ArmRestScan_6.zip` were deleted on 2026-12-06; the analysis scripts are in `tools/scan6/`.

A sixth capture aimed at the top of the bin, with the factory tray removed and the lid open: `ArmRestScan_6/2026_11_30_23_13_20/` (from `ArmRestScan_6.zip`). It was made in the 3D Scanner App's Photo mode on the same iPhone 17 Pro Max and contains:

- 55 photos (`IMG_*.HEIC`, 4032 × 3024, main 24 mm-equivalent lens);
- their camera poses (`poses.json`);
- a photogrammetry mesh (`textured_output.obj`, 39k vertices, ≈ 2.5 mm triangles). `download_model.zip` holds the same mesh.

**What it is good for.** The top of the bin only, and for shape and position, not size:

- **Its scale is off.** The mesh is ≈ 0.90 times the size the other five scans agree on: side-wall tops 175 mm above its felt (194), front lip 175 (196), console deck 136–140 (157), throat length ≈ 220 (245). Photo mode has no metric reference. The camera poses share the mesh's scale, so the photos still project onto it exactly.
- **Below ≈ 150 mm it is not usable.** The black walls are poorly reconstructed:
  - the floor waves by ±10 mm;
  - the rear wall reads 20–28° (17° in every other scan);
  - patches are missing;
  - the walls are warped, so no single scale fits: the end walls spread 0.24 mm per mm of height, against 0.40 in the model.

  Fitting a scale to the cavity model does not converge. **The scan changes none of the section table's numbers.**
- **The top is good.** The rim, the deck and the strips are textured, and the mesh lines up with the photos there.

**Method.**

1. The mesh was levelled on its felt (1.2° tilt) and squared to its walls in plan.
2. It was mapped into the model frame locally at the top: scale 1.10, heights anchored on the side-wall crests (= 194), X on the near-vertical front wall. This is good to ≈ ±2–3 mm near the rim.
3. Wall positions were read from the mesh in thin height bands.
4. The windows and fins were read from the photos. X and height rulers on the walls, and probe grids in a fin's own plane, were projected onto the photos through the app's camera poses.

**Findings.**

- **The slots are on the side walls.** These notes first guessed the front and rear walls. Each side wall has a slotted strip along its rear half, the same on both sides (mirrored). It is the mount of the factory sliding tray, which covers about half the opening (section 2).
- **Strip:** from X ≈ +6, just behind mid-length, back into the rear wall, and from the throat (Z 175) up to Z ≈ 191. Its face continues the side wall straight up from the throat. **Along the strip there is no rounded rim edge below 191**; the wall curls over into the rim only above it.
  - In the front half, the side walls flare out 4–8 mm between 165 and 190, as modelled.
  - Beside the strip they move 2 mm or less.
- **Windows:** four per strip, at Z ≈ 180–189 and X ≈ 11–38, 49–68, 75–97 and 111–127 (±3 mm). Their depth is not visible; they look open behind.
- **Fins:** a pair of thin fins about 8 mm apart between windows 1–2, and another between windows 3–4, at X ≈ 38/46 and 97/105. They run from the strip down to the throat line and end on it (tips at Z ≈ 174–175), so they reach no further into the bin than the strip's face.
- **Sides:** the photos place the driver-side features 5–6 mm further back than the passenger-side ones. That is within the scan's registration error, so the model uses the mean for both sides.
- Nothing else of 2–3 mm or more shows on the side walls.

**In the model.**

- `bin_geometry.py` holds the numbers (`STRIP_*`).
- `slot_strips(grow, mirror)` returns the two strips as solids: each face is the side wall at the throat carried straight up to 191, filling the rim edge's flare behind it.
- `strip_windows()` returns the window pockets, with an assumed depth of 3 mm.
- `bin_cavity` is `cavity_solid` less the strips plus the windows, `bin_shell` gains the strips, and `max_insert_envelope` subtracts the strips grown by `fit_clearance`. The cavity's volume barely moves: 7.4995 → 7.5006 L, because the windows add back about what the strips remove.
- `cavity_solid` (used by the gauges) and `bg.cavity_loft` (used by the designs) are unchanged. The gauges are unaffected: Z175's 8 mm band would differ by 0.3 mm or less.

**What it does to the designs.** `tools/fit_check.py` now also reports overlap with the strips.

- The c1 tray, the c2 lower tub and the c3 frame each run into both strips by up to **2.9 mm**, along the strips' whole length, at Z 187–191. That is their 45° collar above the throat, which follows a rounded rim edge that is not there.
- In the car each would rest on the strip tops, ≈ 3 mm higher than modelled, instead of on the rim edge. Their `fit_test_ring`s would show it.
- No other part touches the strips.
- The fix is to cut the strips, grown by `fit_clearance`, out of each collar. Each part would then hang on the rim edge along the front half and the end walls. Not done yet.
- *Superseded:* the Creality scan found no rim edge to hang on. Since 2026-12-06 the parts step in past the strips' full depth and rest on their shelf and on the wall step, the tabs in notches (section 9).

**To check with a rule:** where the strip starts (X ≈ +6, i.e. ≈ 116 mm forward of the rear wall at the throat), its top height (≈ 3 mm below the side-wall tops), the window positions, and whether the fins stand proud of the strip's face anywhere.

## 11. Creality structured-light scan (2026-12-05)

A professional scan of the empty bin (lid open, factory tray removed), made with a Creality structured-light scanner using positioning markers. It is in `OriginalScan/`: `B3D LABS.zip`, which holds all the files below, and the `.ply` extracted beside it as `B3D LABS/B3D LABS/Mesh_20261205190306/` (the other files were removed on 2026-12-06; extract the zip in place to get them back). **It sets every number in the cavity model since 2026-12-05.** Analysis scripts: `tools/creality/` (its `README.md` gives the order; caches and images go to the git-ignored `tmp/creality/`).

**Files.** One mesh, exported four ways, all identical (checked vertex by vertex):

| File | Format | Content |
|---|---|---|
| `Mesh_20261205190306.ply` | binary PLY | 492,777 vertices with normals, 987,182 triangles (the compact copy; the scripts read this one) |
| `Mesh_20261205190306.stl` | binary STL | the same triangles |
| `Mesh_20261205190306.obj` | text OBJ | the same vertices (to 0.001 mm), normals and faces |
| `Mesh_20261205190306.asc` | text point cloud | `x y z nx ny nz` per vertex, the same vertices and normals |
| `Mesh_20261205184535_B3D_LABS_1.mtl` | material | a flat colour only, from an earlier export (no texture anywhere) |

Units are mm. Triangles are 0.6 mm on average (0.1–1.5). The mesh is one surface of 986,933 faces plus 167 specks of up to 26 faces, which were dropped. It is open: the opening, the round marker spots (≈ 10 mm holes in the walls) and a few gaps were not closed, and nothing was filled in. Coverage, as the share of 0.5 mm cells on each wall that hold a surface: front 46%, right 59%, left 69%, rear 82%. The gaps are patches and marker spots spread over the walls, and the front-left floor corner is missing. Every section row below still has ≥ 60 mm of each end wall and ≥ 100 mm of each side wall. Five pentagonal blocks (≈ 30 mm across, 15–18 mm tall) stand on the felt: tracking aids for the scan, not part of the bin, and left out.

**Frame.** The scan's own axes are arbitrary.

1. The felt floor plane was fitted (0.7 mm RMS; the felt waves ±2 mm) for +Z and Z = 0.
2. The vertical was then rolled 0.38° about the bin's length. With the felt alone as level, the two side drafts differed (3.5° / 2.7°) and so did the rim crests (1.5 mm). The 0.38° roll makes both drafts 3.1° and both crests equal to within 0.3 mm, and the front lip level to 0.1 mm. So the bin is symmetric, and the felt lies 0.3° off across it.
3. Yaw squares the side walls; X = Y = 0 is the throat's centre at Z = 175.
4. The front is the end with the shallow wall, as in every earlier scan. The rotation is proper (no mirror), and the left wall is the steeper one, as in TrueDepth.

The transform from the raw scan coordinates to the model frame, `p_model = M · p_raw` (`tools/creality/raw_to_model.txt`):

```
 0.393807   0.725298  -0.564676  -148.385491
-0.919137   0.317489  -0.233211    14.234430
 0.010131   0.610855   0.791678   459.245808
```

**Method.** Exact plane sections of the mesh every 1 mm. End walls are means over |Y| < 50. Each side wall is a straight line fitted over its middle part; the residuals are 0.03–0.4 mm. Above the throat the side lines are fitted to the front half only (the strips occupy the rear half), with the throat's plan slope held. The rim, strips and corners were read from vertical sections and from maps of each wall's innermost surface on a 0.5 mm grid.

**Against the iPhone model** (section 6), lengths and mid-length widths in mm:

| Height above felt | 25 | 105 | 145 | 175 |
|---|---|---|---|---|
| Length, Creality | 188.1 | 218.9 | 234.6 | 246.7 |
| Length, iPhone model | 184.0 | 216.1 | 232.4 | 244.5 |
| Length, iPhone scan 3 (the outvoted "outlier") | 186.6 | 219.2 | 234.7 | 247.1 |
| Width, Creality | 177.8 | 180.4 | 184.6 | 188.9 |
| Width, iPhone model | 178.1 | 181.1 | 183.4 | 185.7 |

The iPhone median was 2–4 mm short at every height; scan 3 was right within 1.5 mm. Widths agree within 1 mm up to 145. At the throat the iPhone model was 3.2 mm narrow: it had taken TrueDepth's width there because the meshes smoothed the top.

**Findings.**

- **Walls.** The front wall leans 5.7° and the rear 16.2° (16.0–16.5 by method), both straight to ≈ 180. The side walls stand **upright for the bottom ≈ 50 mm**, then lean out ≈ 3°: the bin is 177.8 wide from 15 to 45 mm and 188.9 at the throat. In plan each side wall angles out 1.2–1.5° toward the front; the bin is 7 mm wider at the front end than at the rear end. The side walls also bow ≈ 1 mm (in at mid-length), and step out at a shallow ledge. The ledge also runs along the front wall, parallel to the rim crest and 7.85 mm under it: Z = 187.47 + 0.0199 X, so 185.0 at the front wall (measured 184.8–185.8) and 187.5 at X 0. It was fitted at 64 side-wall sections from X −118 to 2 (rms 0.33 mm). At it each wall steps out 0.5–0.8 mm (median 0.62; front wall 0.6–1.0). Below it the wall leans out ≈ 0.1 mm per mm of height, and above it the wall stands upright to the rim. Along the rear half the strips' pads stand in front of it, their shelf 0.3–0.6 mm above it. The rear wall has no step.
- **Rim.** There is **no rounded rim edge**. The side and front walls run straight up to ≈ 190, then curl outward in a bead a few millimetres in radius. The crest is 192.7 along the front lip (level). Along the side walls it rises steadily from 193.1 at the front end to 197.6 at X = +110 (≈ 1.2° against the felt). The rear wall rounds over from ≈ 180 (X 125 at 180, 131.6 at 191, 135 at 192.5) onto a ledge at Z 193–194 that reaches X ≈ 139. A vertical step there rises to 201.5 (X 139), and from its top the rear trim slopes up at ≈ 39°. The iPhone scans' "262 × 194–200 rim edge, 15 mm high" was that bead and ledge smoothed together. The side crests lie in one plane with the front lip, Z = 195.32 + 0.0199 X (rms 0.05 mm over X −124 to 122), and climb at the rear corners to the step's top. The section table stops at 192.5, just under the lowest crest. The cavity model goes on up to the crest (section 7).
- **Corners.** Plan corners are 7–8 mm at the front and 5–6 at the rear; the model uses 6. The floor fillet is hidden by the felt.
- **Felt.** It waves ±2 mm, its front-left corner lifts ≈ 5 mm, and it leaves a 1–4 mm gap along the right wall. It has a 6 × 12 mm notch, ≈ 5 mm deep, at the foot of the rear wall on the centre line. Z = 0 is its mean surface.
- **Slotted strips** (both sides alike: left and right agree within 0.3 mm; values ±0.3 mm). Depths below are into the bin from the side wall's line at the throat (`d` in `bin_geometry.py`); |Y| is the distance from the bin's centre line.
  - **Pads.** Three pads, at X 6–38.4, 44–93.5 and 99 to the rear wall. Their faces stand 2.93→3.08, 3.10→3.66 and 3.83→4.50 mm into the bin (each linear along its pad; deeper toward the rear, ≈ 4.5 by X 127). The pad faces are 182.5 mm apart at X 10, 178.6 at X 70 and 173.6 at X 127.
  - **Bevel.** Each pad's underside bevels from the wall line at Z 177.6 to its face at ≈ 187 (≈ 20° from vertical).
  - **Shelf.** Each pad's top is a flat shelf, from its face back to the upper wall. It rises toward the rear like the rim crest: Z = 188.06 + 0.0206 X (188.2 at X 6, 189.5 at X 70, 190.7 at X 127).
  - **Gaps and fins.** The two 5.5 mm gaps (X 38.4–44 and 93.5–99) go down to the wall surface. The pad end on each side of each gap (fins at X 36.6–38.4, 44–46.2, 91.8–93.5 and 99–101.3) reaches lower, to Z 176.5, 0.8 mm behind the pad's face. These are the "fin pairs" scan 6 saw.
  - **Tabs and slots.** Four tabs per side stand up from the shelf, 0.6–0.8 mm behind the pad's face and 2.2–2.6 mm thick. Behind each, a slot 1.6–1.9 mm wide runs down to the shelf, between the tab's back and the upper wall. These are the "high bars" of the strips' tops; the "notches" are the open shelf between them. The scanner under-reads a groove this narrow, so take the slots as ≈ 1.8 wide and their floors as the shelf, and size a hook to ≤ 1.2 mm thick.

    | Tab | X | Length | Top Z | Shelf (slot floor) Z | Tab face \|Y\| | Tab back \|Y\| | Slot back \|Y\| | Slot width |
    |---|---|---|---|---|---|---|---|---|
    | 1 | 12.7–35.2 | 22.5 | 192.45 | 188.3–188.8 | 91.95→91.40 | 94.11→93.56 | 96.12→95.32 | 1.9 |
    | 2 | 47.7–62.8 | 15.1 | 193.10 | 189.0–189.4 | 90.80→90.43 | 93.20→92.83 | 94.88→94.35 | 1.6 |
    | 3 | 73.9–88.8 | 14.9 | 193.55 | 189.6–189.9 | 89.86→89.49 | 92.05→91.68 | 93.95→93.43 | 1.8 |
    | 4 | 102.8–117.4 | 14.6 | 194.15 | 190.2–190.5 | 88.43→88.08 | 91.07→90.72 | 92.93→92.42 | 1.8 |

    |Y| values are at the tab's front → rear end (the wall tapers in toward the rear). Tab 4's slot is resolved on the right side only (on the left the scan fills it). The tabs stand 3.8–3.9 above the shelf; their tops and ends are rounded (r ≈ 1–3), which the model keeps square.
  - **Upper wall.** Above the shelf, the side wall behind the slots stands up to 1 mm further in than the section table's wall line toward the rear (the table's lines above the throat are fitted to the front half). The model carries it with the strips (`STRIP_WALL_D`), so the slots have their real width. It runs straight up to the rim crest, 195.4–197.8 along the strips, rather than curling out (`STRIP_WALL_TOP_Z`).
  - **Windows.** Scan 6's windows are low-return patches on the pad faces. Every scan point there lies on the face, with nothing behind, so they are markings or texture, not openings.

  The first reading of the strips (2026-12-05) took each pad as one 3.2 mm block up to Z 194 and missed the tabs and slots; it filled the slots solid, 2.3–4.6 mm off the scan there. `tools/creality/s_*.py` (crops, sections, height map, fit, validation) are the measurement behind this list.

**In the model.** `bin_geometry.SCANNED_SECTIONS` holds the rows (at 0, 25, 45, 65, 85, 105, 125, 145, 160, 175, 180, 185, 188, 191 and 192.5 mm), with `RIM_Z` 192.5 and `CORNER_RADIUS` 6. The rim crest above them is `CREST_LINE`/`CREST_REAR` (`crest_z(x)`), and the rear ledge is `LEDGE_Z`, `LEDGE_X` and `LEDGE_RADIUS` (`rim_rows`). The wall step is `STEP_LINE` (`step_z(x)`), modelled with `lower_rows()`, `upper_rows()` and `under_step()`. `slot_strips()` models the pads, bevels, gaps, fins, tabs, the slots behind the tabs and the upper wall behind them; `strip_shelf_z(x)`, `strip_wall_d(x)` and `strip_y(d, x, side)` place a part against them; `strip_envelope()` gives their upright envelope. The window pockets are gone. The built `bin_cavity` sits a median of 0.03 mm from the scan, 90% of points within 0.73 mm (section 7). The Z175 gauge is relieved around the strips (section 8). Since 2026-12-06 the designs rest on the strips' shelf and the wall step, the tabs in notches in their rims (section 9).

**Still worth checking in the car:** one length and one width with a rule, as a cross-check of the scanner's scale; the strips' depth (2.9–4.5 mm) and a tab slot's width (≈ 1.8 mm, a feeler gauge); and the clearance under the closed lid (checklist item 8).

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
