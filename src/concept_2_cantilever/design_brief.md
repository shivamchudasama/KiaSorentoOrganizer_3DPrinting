Use the `cad` (text-to-cad / build123d) skill to design a custom, 3D-printable **Cantilever Swing-Out Tiered Center Console Organizer** for a 2026 Indian (RHD) Kia Sorento (MQ4), based on the attached technical blueprint (`docs/references/Concept_Design_2.png`).

Note on scaling: Ignore the inconsistent illustrative numbers (`580`, `450`, `250`, etc.) printed on the reference drawing—normalize the entire assembly to the real Kia Sorento MQ4 armrest envelope (`288.0 mm × 211.0 mm` outer lip) while faithfully implementing every mechanical feature, hinge section, and compartment layout shown in the blueprint.

### 1. Project Architecture & Parametric Setup
- Write clean `build123d` Python (`import build123d as bd`), units in millimeters, `+Z` up. Save as `sorento_cantilever_organizer.py`.
- Expose all key parameters at the top via `model.param(...)`:
  - `FLANGE_LENGTH = 288.0` (outer resting lip, front-to-back, mm)
  - `FLANGE_WIDTH = 211.0` (outer resting lip, left-to-right, mm)
  - `TOTAL_HEIGHT = 72.0` (bottom of lower tray to top of upper tray rim)
  - `LOWER_TRAY_HEIGHT = 48.0` (depth of lower tub below upper swing clearance plane)
  - `UPPER_TRAY_HEIGHT = 24.0` (height of cantilever swing-out tray)
  - `FLANGE_OVERHANG = 7.5` (per-side resting flange overhang on lower tray)
  - `WALL_THICKNESS = 2.5`
  - `FLOOR_THICKNESS = 2.6`
  - `DRAFT_ANGLE_DEG = 4.0` (outward draft on lower tub exterior)
  - `CORNER_RADIUS = 14.0`
  - `MIRROR_FOR_RHD = True` (mirrors hinge corner & layout across longitudinal axis for Indian RHD console)
  - `SWING_ANGLE_DEG = 45.0` (configurable preview swing angle for open assembly check; `0.0` = closed)
  - `PIVOT_SCREW_DIA = 5.0` (M5 stainless flat/button-head pivot screw)
  - `HEATSET_INSERT_OD = 7.0` (M5 brass heat-set insert bore diameter, depth `9.0 mm`)
  - `BUSHING_CLEARANCE = 0.3` (radial running clearance for smooth FDM rotation)

### 2. Mechanical Geometry & Components

#### Part A: Lower Console Tray (`lower_console_tray`)
- **Outer Shell:** Tapered rectangular tub (`273.0 × 196.0 mm` top exterior, drafted at `DRAFT_ANGLE_DEG`) with a continuous top resting flange (`FLANGE_LENGTH × FLANGE_WIDTH`, `3.0 mm` thick) featuring a **45° underside chamfer** for support-free FDM printing right-side-up.
- **Lid-Latch Notch:** Front/side top rim U-notch (`36.0 mm` wide × `10.0 mm` deep, `R3.5 mm` bottom corners) for console latch clearance.
- **Internal Lower Layout:**
  - Large primary lower bay with longitudinal anti-slip floor ribs (`0.8 mm` tall, `4.0 mm` pitch) and a small angled corner pocket in the opposite front corner with curved coin/card separator ribs.
  - Secondary narrow side/rear bay divided by a `2.5 mm` internal partition wall stopped `4.0 mm` below the lower tray top rim.
- **Integrated 3D-Printed Base Boss (Corner Pivot Seat):**
  - Molded into one corner of the lower tray, reinforced by structural gussets down to the floor: a cylindrical boss (`22.0 mm` OD) rising to `Z = LOWER_TRAY_HEIGHT - 1.5 mm` with a stepped vertical counterbore for an M5 brass heat-set threaded insert (`HEATSET_INSERT_OD`, `9.0 mm` deep) and a `1.5 mm` raised thrust shoulder around the bore.
  - Add a subtle `1.5 mm` tall rotation hard-stop rib near the boss outer rim so the upper tray cleanly stops at `0°` (closed) and `45°` (open).

#### Part B: Cantilever Swing-Out Upper Tray (`swing_out_upper_tray`)
- **Footprint & Clearance:** Rectangular rounded tray (~`264.0 × 188.0 mm`, `UPPER_TRAY_HEIGHT = 24.0 mm`) seated directly above the lower tray's rim with a `1.5 mm` axial clearance gap (provided by the rotational bushing shoulder) so it swings cleanly across the entire `45°` arc with zero wall interference.
- **Corner Pivot Lug (Matches Section A-A):** Extended reinforced corner lug aligned concentrically over the lower tray's base boss, featuring a through-bore (`12.0 mm` ID) to house the flanged rotational bushing and a top counterbore (`16.0 mm` OD × `3.5 mm` deep) so the pivot bolt head sits completely flush below the top rim.
- **Internal Compartments (Matching Blueprint Top-Down & Isometric Views):**
  1. **3 Integrated Coin Cylinders:** Along the pivot-side edge, three cylindrical recessed coin wells sized for Indian INR coins (`23.5 mm`, `26.0 mm`, `28.5 mm` ID; `16.0 mm` deep) with subtle crescent thumb cutouts on their inner edge for easy coin removal.
  2. **Angled Card Slots:** Directly adjacent to the coin cylinders at the rear corner, 3 stepped/slotted vertical-angled card dividers (`3.2 mm` slot width, `58.0 mm` slot length) for FASTag, parking, and toll cards.
  3. **Pen Groove:** Running along the top/long edge opposite the hinge, a `16.0 mm` wide × `140.0 mm` long concave U-channel trough for a pen/stylus.
  4. **Main Flat Storage Pad:** Large central recessed area for phone/wallet with low internal separator rails (`2.2 mm` thick) and two narrow cable/strap pass-through slots along the left divider wall.
  5. **Finger Handle:** Along the outer edge opposite the pivot, a recessed D-shaped finger grab cutout (`44.0 mm` × `14.0 mm`, filleted `R4.0 mm` with rounded inner lip) to comfortably pull the tray outward.

#### Part C: Rotational Bushing & Hardware (`pivot_bushing`)
- **Flanged Rotational Bushing:** Printable in PETG/Nylon/POM (or low-friction filament), matching Section A-A:
  - Inner bore: `PIVOT_SCREW_DIA + 0.3 mm` (`5.3 mm`)
  - Sleeve OD: `12.0 mm - BUSHING_CLEARANCE` (`11.7 mm`), height matching the upper tray lug thickness (`+0.4 mm` axial play so clamping the screw never binds the swing)
  - Bottom integral thrust flange: `19.0 mm` OD × `1.5 mm` thick separating the upper tray underside from the lower tray boss.

### 3. Multi-Part Entry Points, Verification & Exports
Create these `@model` entry points in `sorento_cantilever_organizer.py`:
1. `fit_test_ring()`: `4.0 mm`-tall slice of only the lower tray's top flange and upper perimeter wall for a 15-minute physical fit test in the car.
2. `lower_console_tray()`: Lower tub with base boss and floor ribs (color `#2B2D30`).
3. `swing_out_upper_tray()`: Upper cantilever tray with coin cylinders, card slots, pen groove, and finger handle (color `#3A3D42`).
4. `pivot_bushing()`: Standalone flanged rotational bushing (color `#D97706` for visual contrast).
5. `cantilever_assembly_closed()`: Full assembled compound at `0°` closed position.
6. `cantilever_assembly_open()`: Full assembled compound swung open to `SWING_ANGLE_DEG` (`45°`).

After generating the script:
1. Run `cad model inspect` to verify outer bounding box (`288 × 211 × 72 mm` closed).
2. Run `cad model interference` on BOTH `cantilever_assembly_closed` AND `cantilever_assembly_open` to confirm zero solid collision in closed and swung positions.
3. Run `cad model dfm` for FDM 3D printing (confirm wall thicknesses >= 2.2 mm and support-free overhangs <= 45°).
4. Generate `cad model snapshot` PNGs: `isometric` (closed & 45° open), `top` (45° open to verify swing arc), and a **cross-section view through the corner pivot axis (Section A-A)** to visually verify the base boss, heat-set insert bore, rotational bushing, and flush screw clearance. Fix any geometry issues found.
5. Export STEP and 3MF/STL files to `exports/concept_2_cantilever/`:
   - `fit_test_ring.stl` & `.step`
   - `lower_console_tray.step` & `.3mf`
   - `swing_out_upper_tray.step` & `.3mf`
   - `pivot_bushing.step` & `.3mf`
