# ESP32 Protective Case

Two-part, support-free 3D-printable enclosure for the 38-pin ESP32 DevKit (27.94 x 48.26 mm, 18 mm RF antenna section). Designed in Autodesk Fusion 360, delivered with STEP/STL models, a two-sheet technical drawing (PDF + DXF) and a layer-by-layer print simulation.

![Assembled case](images/closed_iso_top_right.png)

## Highlights

- Snap-fit lap joint between base and lid - no screws, no glue, repeatable open/close
- Board seated on twin support rails with 0.30 mm clearance per side
- Full-length GPIO windows over both 2.54 mm pin rows (headers or jumper leads pass through)
- Micro-USB opening, EN / BOOT button access holes and 7 vent slots over the module
- Two M3 mounting tabs for panel or wall mounting
- Base prints floor-down, lid prints top-face-down: no supports, 0.20 mm layers

## Specifications

| Item | Value |
|---|---|
| Compatible board | 38-pin ESP32 DevKit, 27.94 x 48.26 mm, antenna overhang 6.04 mm |
| Case envelope | 32.54 x 58.90 x 12.30 mm (45.54 mm across mounting tabs) |
| Internal cavity | 28.54 x 54.90 x 8.30 mm |
| Wall / floor / roof | 2.00 mm |
| Board clearance | 0.30 mm per side |
| Joint clearance | 0.15 mm radial, 0.30 mm detent |
| GPIO windows | 2 x 3.00 x 48.52 mm |
| Vent slots | 7 x 1.20 x 12.00 mm, 3.00 mm pitch |
| Button holes | 2 x O3.50 mm |
| USB opening | 12.00 x 7.20 mm |
| Mounting tabs | 2 x O3.40 mm (M3) |
| Part volume | Base 6.11 cm3, Lid 4.00 cm3 |
| Verification | Zero interference between base, lid and board in assembly |

## Renders

| | |
|---|---|
| ![Iso left](images/closed_iso_top_left.png) | ![Iso underside](images/closed_iso_bottom_right.png) |
| ![Top](images/closed_top.png) | ![Front](images/closed_front.png) |
| ![Right](images/closed_right.png) | ![Exploded](images/exploded_iso_top_right.png) |
| ![Exploded 2](images/exploded_iso_top_left.png) | ![Base with board](images/base_with_board_iso_top_right.png) |

## Technical drawing

Third-angle projection, ISO 2768-m, 2:1 scale. Sheet 1: assembly views and section A-A. Sheet 2: base, lid and section B-B with print data.

[ESP32_Case_Technical_Drawing.pdf](drawings/ESP32_Case_Technical_Drawing.pdf)

## Print settings

| Setting | Value |
|---|---|
| Material | PETG (ABS / ASA suitable) |
| Layer height / nozzle | 0.20 mm / 0.40 mm |
| Perimeters | 3 |
| Infill | 20 % |
| Top / bottom layers | 4 / 4 |
| Supports | None |
| Orientation | Base floor-down, lid top-face-down (STL files are already oriented for printing) |

## Assembly

1. Seat the ESP32 board on the base rails with the USB connector at the opening.
2. Align the lid and press down until the snap ridges click.
3. Mount with M3 screws through the base tabs.

## Files

| Path | Content |
|---|---|
| `cad/ESP32_Case_Assembly.step` | Full assembly (base, lid, reference board) |
| `cad/ESP32_Case_Base.stl` | Base, print orientation |
| `cad/ESP32_Case_Lid.stl` | Lid, print orientation |
| `drawings/` | Technical drawing PDF and DXF sheets |
| `simulation/ESP32_Case_Print_Simulation.mp4` | 0.20 mm layer-by-layer print simulation |
| `images/` | Renders from multiple angles |
