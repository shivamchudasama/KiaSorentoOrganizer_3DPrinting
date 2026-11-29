# Kia Sorento (India, 2026) — centre armrest bin: reference measurements

Research done 2026-11-26. **No source publishes the interior dimensions of the armrest bin.** That includes Kia India, Kia's global parts and owner's-manual sites, forums, and free 3D-model sites. Everything below is either confirmed context or an indirect bound. Treat the bounds as a sanity check for a tape-measure session, not as design numbers.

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
- Implication for the design: an organizer can either **replace the factory tray** (same ledges, full length or split) or be a **drop-in insert** that sits on the bin floor below/around it. The ledge height and width are the key unknowns.

## 3. Indirect size bounds (third-party, unverified)

| Source | What it describes | Stated size | Use |
|---|---|---|---|
| ECOZEN 2-pc set, 2021–2026 Sorento (Amazon) | Armrest tray + console organizer | 12.6" × 2.95" × 10.63" (≈ 320 × 75 × 270 mm) | Probably the packaging size. Upper bound only. |
| 3-pc set, 2021–2026 Sorento (Amazon) | Armrest tray + console organizer + cupholder insert | 13" × 3.5" × 11" (≈ 330 × 89 × 280 mm) | Packaging size. Upper bound only. |
| CDEFG MQ4 armrest tray (Amazon.ae) | Armrest insert tray | Package 30.48 × 17.78 × 2.54 cm | Tray footprint is under ≈ 305 × 178 mm. Tray depth is ≈ 25 mm or less. |
| Armrest **lid covers** for MQ4 (Amazon) | Outside of the padded lid | 32–35 cm × 17–22 cm (e.g. 33 × 21 cm) | The bin opening must be smaller than the lid. |
| Aftermarket MQ4 armrest tray listing (photos saved as `references/Sorento_Arm_Rest_*.jpg`; URL not recorded) | One-piece drop-in tray, flange on the rim | 11.34" × 8.31" × 2.8" (≈ 288 × 211 × 71 mm) | **The outer size all three designs use** (`flange_length`, `flange_width`). Probably the tray itself, not its packaging, but unverified. |

**Working envelope until measured** (estimate, derived from the rows above):

- Bin opening: smaller than ≈ 330 × 210 mm. The aftermarket tray footprint suggests ≈ 280–300 × 160–180 mm.
- Factory tray depth: ≈ 20–30 mm.
- Total bin depth: unknown. Team-BHP calls it "deep"; the photo suggests well over 100 mm.

Do **not** print to these numbers.

**Conflict with the designs.** All three designs use a 211 mm wide flange (from the tray listing above). With the default 7.5 mm `flange_overhang`, the tub top is 273 × 196 mm. That tub is wider than the 160–180 mm opening the CDEFG tray suggests. The flange is also about as wide as a typical lid cover (≈ 210 mm), so it may not fit under the closed lid. Check the width first: print a `fit_test_ring`, then measure items 2 and 8 below.

## 4. Measure-in-car checklist (needed before printing a final part)

Use calipers or a steel rule. Record in mm, with the car on level ground.

1. Opening length (front → rear) at the rim, and again 20 mm below the rim (wall taper).
2. Opening width (left → right) at front and rear ends (bins often taper toward the front).
3. Total depth to the felt floor, at front, centre and rear.
4. Floor length and width (taper from the opening).
5. Side ledges: height below the rim, ledge width, ledge length, and any notches or stops.
6. Factory tray: outer L × W × H, wall thickness, any locating tabs. A photo with a ruler laid across it helps.
7. Corner radii at the rim and at the floor. A paper template or a profile gauge works.
8. Lid clearance: space between the closed lid's underside and the rim, and any hinge or latch protrusion into the opening. Note which end the hinge is at.
9. Obstructions: USB ports, drain holes, latch catch, felt thickness.
10. Photos: straight down with a ruler in frame, plus one from each side.

A cheap shortcut is a cardboard mock-up of the opening, trimmed until it drops in. Then trace it, scan it, and scale it.

## 5. Measured (fill in from the car)

Numbers refer to the checklist above. Parameters are the `model.param` names in the design scripts (c1 = `concept_1_drop_in_tray`, c2 = `concept_2_cantilever`, c3 = `concept_3_bento`). Once this table is filled in, section 3's estimates can go.

| # | Measurement | Value (mm) | Sets |
|---|---|---|---|
| 1 | Opening length at rim / 20 mm below | | Tub top length = `flange_length` − 2 × `flange_overhang` must pass through it (default 273) |
| 2 | Opening width, front / rear | | Tub top width = `flange_width` − 2 × `flange_overhang` (default 196) |
| 3 | Depth to felt floor, front / centre / rear | | c1 `total_height` (71), c2 `lower_tray_height` + `upper_tray_height` (48 + 24), c3 `tray_depth` (65) |
| 4 | Floor length × width | | `draft_angle` (c1 4.5°, c2 4.0°, c3 3.5°), together with items 1–3 |
| 5 | Side ledges: height below rim, width, length | | Not modelled yet; decides whether an organizer can rest on the factory-tray ledges |
| 6 | Factory tray L × W × H, wall, tabs | | Reference only |
| 7 | Corner radius at rim / floor | | c1 `outer_corner_radius` (14), c2/c3 `corner_radius` (14 / 13) |
| 8 | Lid clearance above rim; hinge/latch intrusion, hinge end | | `flange_thickness` (c1 3.0) and whether the flange fits under the lid at all |
| 9 | Obstructions (USB, drain holes, latch catch, felt) | | Notches and cut-outs, not modelled yet |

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
