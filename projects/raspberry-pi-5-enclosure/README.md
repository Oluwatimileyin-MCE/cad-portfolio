# Raspberry Pi 5 Enclosure

A two-part, screw-together enclosure for the Raspberry Pi 5, designed in Autodesk Fusion 360 and engineered for FDM 3D printing without supports. Every port, the GPIO header, the camera/display connectors and the microSD slot are directly accessible, and the vented lid keeps air moving over the board.

![Assembled enclosure, front-right isometric](images/case_iso_front_right.png)

## Product Details

| | |
|---|---|
| **Product** | Raspberry Pi 5 enclosure (base + lid) |
| **Designed for** | Raspberry Pi 5, 85 × 56 mm board with 58 × 49 mm mounting-hole pattern |
| **Design software** | Autodesk Fusion 360 (parametric) |
| **Manufacturing process** | FDM 3D printing, support-free |
| **Recommended material** | PETG or ABS |
| **Assembly** | 4 × M2.5 × 12 mm self-tapping screws, no adhesive |

### Features

- **Full port access:** USB-C power, 2 × micro-HDMI, 2 × USB 3.0, 2 × USB 2.0, Gigabit Ethernet, 2 × CSI/DSI camera/display connectors, 40-pin GPIO header and microSD card.
- **Screw-through board mounting:** the PCB seats on four Ø6 mm standoffs and is clamped by four lid posts through the board's M2.5 mounting holes.
- **Self-aligning joint:** a 1.0 mm tongue on the base locates in a 1.2 mm groove in the lid, closing the seam evenly.
- **Ventilation:** six 2 mm slots in the lid above the SoC and six slots in the base floor create a through-flow path.
- **Wall-mountable:** two keyhole slots in the base floor (Ø7 mm head, 3.6 mm shank).
- **Recessed fasteners:** the four base screws sit flush in Ø5.0 × 1.5 mm counterbores.
- **Finished edges:** R5.5 mm vertical corners and an R1.0 mm fillet around the lid top edge.
- **Print-optimised:** the base prints floor-down and the lid prints top-down, so no supports are needed on either part.

## Specifications

### Enclosure

| Parameter | Value |
|---|---|
| Overall size (L × W × H) | 90.0 × 61.0 × 26.7 mm |
| Base height | 8.0 mm (9.0 mm including alignment tongue) |
| Lid height | 18.7 mm |
| Wall thickness | 2.0 mm |
| Base floor thickness | 2.5 mm |
| Lid top thickness | 2.0 mm |
| Clearance around board | 0.5 mm per side |
| Internal height above PCB | 16.8 mm |
| Outer corner radius | R5.5 mm |
| Part volume | Base 15.7 cm³, Lid 18.3 cm³ |

### Mounting

| Parameter | Value |
|---|---|
| Mounting-hole pattern | 58.0 × 49.0 mm, 3.5 mm from board edges |
| Standoffs | 4 × Ø6.0 mm, 4.0 mm tall (PCB underside at z = 6.5 mm) |
| Base screw holes | 4 × Ø2.7 mm through, Ø5.0 × 1.5 mm counterbore |
| Lid posts | 4 × Ø6.0 mm with Ø2.2 × 9.0 mm pilot holes |
| Fasteners | 4 × M2.5 × 12 mm self-tapping screws (head ≤ Ø4.5 mm) |
| Wall-mount keyholes | 2 × Ø7.0 mm with 3.6 mm slot, 62 mm apart |

### Opening Schedule

Coordinates use the PCB bottom-left corner as origin (x along the 85 mm edge, y along the 56 mm edge).

| Opening | Wall | Position (mm) | Size W × H (mm) |
|---|---|---|---|
| USB-C power | Front | x 5.2 – 17.2 | 12.0 × 7.0 |
| micro-HDMI 0 | Front | x 20.3 – 31.3 | 11.0 × 6.5 |
| micro-HDMI 1 | Front | x 33.7 – 44.7 | 11.0 × 6.5 |
| CSI / DSI | Front | x 45.0 – 58.5 | 13.5 × 4.5 |
| Gigabit Ethernet | Right | y 1.7 – 18.7 | 17.0 × 14.8 |
| USB 3.0 (×2) | Right | y 22.05 – 36.15 | 14.1 × 16.9 |
| USB 2.0 (×2) | Right | y 39.95 – 54.05 | 14.1 × 16.9 |
| GPIO header | Rear | x 6.0 – 59.0 | 53.0 × 10.6 |
| microSD | Left | y 21.0 – 35.0 | 14.0 × 3.0 |

### Design Verification

- Assembly checked against a dimensioned Raspberry Pi 5 reference model (included in the STEP assembly and Fusion file): **zero interference** between board, base and lid.
- All timeline features healthy in the Fusion design.

## Recommended Print Settings

| Setting | Base | Lid |
|---|---|---|
| File | `RPi5_Case_Base.stl` | `RPi5_Case_Lid_print_orientation.stl` |
| Orientation | Floor on bed (as supplied) | Top face on bed (as supplied) |
| Supports | None | None |
| Layer height | 0.2 mm | 0.2 mm |
| Perimeters | 3 | 3 |
| Infill | 20 % | 20 % |
| Nozzle | 0.4 mm | 0.4 mm |

## Gallery

| | |
|---|---|
| ![Rear-left isometric](images/case_iso_rear_left.png) | ![Underside isometric](images/case_iso_underside.png) |
| Rear-left isometric: GPIO opening and microSD slot | Underside isometric: floor vents and wall-mount keyholes |
| ![Exploded view, front](images/case_iso_exploded.png) | ![Exploded view, rear](images/case_iso_exploded_rear.png) |
| Exploded assembly with board, front | Exploded assembly with board, rear |

### Orthographic Views

| | |
|---|---|
| ![Top](images/case_top.png) | ![Bottom](images/case_bottom.png) |
| Top | Bottom |
| ![Front](images/case_front.png) | ![Rear](images/case_rear.png) |
| Front (USB-C, micro-HDMI, CSI/DSI) | Rear (GPIO) |
| ![Right](images/case_right.png) | ![Left](images/case_left.png) |
| Right (Ethernet, USB) | Left (microSD) |

## Print Simulation

Layer-by-layer print simulation of the base and lid: [`simulation/RPi5_Case_Print_Simulation.mp4`](simulation/RPi5_Case_Print_Simulation.mp4).

## Technical Drawings

Third-angle projection, scale 1:1, A3 landscape, millimetres.

- [`RPi5_Case_Technical_Drawing.pdf`](drawings/RPi5_Case_Technical_Drawing.pdf): two sheets covering general arrangement, base and lid plan views, all elevations and the full opening schedule.
- [`RPi5_Case_Sheet1_General_Arrangement.dxf`](drawings/RPi5_Case_Sheet1_General_Arrangement.dxf) and [`RPi5_Case_Sheet2_Details.dxf`](drawings/RPi5_Case_Sheet2_Details.dxf): 2D vector drawings for CAD and laser/CNC workflows.

![Technical drawing, sheet 1](drawings/RPi5_Case_Technical_Drawing_Sheet1.png)
![Technical drawing, sheet 2](drawings/RPi5_Case_Technical_Drawing_Sheet2.png)

## Repository Contents

```
raspberry-pi-5-enclosure/
├── README.md
├── START-HERE.md
├── cad/
│   ├── RPi5_Case.f3d                          Fusion 360 parametric source
│   ├── RPi5_Case_Assembly.step                Base + lid + board reference
│   ├── RPi5_Case_Base.step                    Base, manufacturing model
│   ├── RPi5_Case_Lid.step                     Lid, manufacturing model
│   ├── RPi5_Case_Base.stl                     Base, print-ready mesh
│   └── RPi5_Case_Lid_print_orientation.stl    Lid, print-ready mesh
├── drawings/
│   ├── RPi5_Case_Technical_Drawing.pdf
│   ├── RPi5_Case_Technical_Drawing_Sheet1.png
│   ├── RPi5_Case_Technical_Drawing_Sheet2.png
│   ├── RPi5_Case_Sheet1_General_Arrangement.dxf
│   └── RPi5_Case_Sheet2_Details.dxf
├── images/                                    Renders from all angles
└── simulation/
    └── RPi5_Case_Print_Simulation.mp4         Layer-by-layer print simulation
```

## Assembly

1. Print the base and lid.
2. Seat the Raspberry Pi 5 on the four base standoffs, with the USB and Ethernet ports toward the right wall.
3. Lower the lid onto the base so the tongue enters the groove and the lid posts pass through the board's mounting holes.
4. Turn the assembly over and drive four M2.5 × 12 mm screws up through the base counterbores into the lid posts.
