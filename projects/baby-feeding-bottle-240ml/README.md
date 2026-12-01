# Premium 240 mL Glass Baby Feeding Bottle

**Complete CAD design: 3D assembly, STEP and STL models, technical drawings and specification**

| | |
|---|---|
| **Project** | Wide-neck borosilicate glass baby feeding bottle with silicone grip sleeve, steel quick-turn collar, anti-colic nipple and travel cap |
| **Size** | 70 mm diameter x 170 mm tall (176 mm with travel cap) |
| **Capacity** | 240 mL nominal, 303 mL brim-full |
| **Parts** | 5: glass bottle, silicone sleeve, steel collar, silicone nipple, travel cap |
| **Materials** | Borosilicate glass 3.3, silicone (LSR), AISI 304 stainless steel, polypropylene |
| **Mass** | 271 g empty without cap, 303 g with cap (calculated from CAD volume) |
| **Tools** | Autodesk Fusion (parametric modelling, section and interference analysis) |
| **Assistance** | Claude (Anthropic) was used for the engineering calculations and the documentation. |

**Quick links:** [Start here](START-HERE.md) · [Specification](docs/SPECIFICATION.md) · [CAD files](cad/) · [Data](data/) · [Revision history](CHANGELOG.md)

---

![Premium 240 mL glass baby feeding bottle](docs/images/01-iso-front-right.png)

## 1. Design summary

A squat, wide-neck glass bottle for the Indian market, built from five separately modelled production parts. A soft silicone sleeve is overmoulded onto the glass for grip and drop protection. A one-piece steel collar locks onto four glass neck lugs with a 30 degree clockwise turn and clamps the silicone nipple flange against the glass rim.

| Feature | Value |
|---|---|
| Glass body / neck | 64 mm / 52 mm outside diameter, 47 mm neck bore |
| Glass wall / floor | 2.5 mm / 5.0 mm |
| Silicone sleeve | 70 mm outside diameter, 3.0 mm wall, 112 mm tall |
| Collar | 57.4 mm outside diameter, 18.4 mm tall, 0.8 mm AISI 304 |
| Nipple | 41.5 mm tall, 54 mm flange, 0.9 mm feed hole, 2 vent slits |
| Travel cap | 65 mm outside diameter, 64 mm tall, snap-fits under the collar edge |
| Lock | 4 lugs (18 degrees x 3.0 x 1.5 mm), 4 L-slots, 30 degree turn |
| Flange seal | 3.0 mm free, 2.4 mm locked (20 percent compression) |

Full details: [`docs/SPECIFICATION.md`](docs/SPECIFICATION.md).

## 2. Features that make it easier for baby and parent

- **Anti-colic air valve.** Two moulded vent slits (0.4 x 3.0 mm) in the nipple bulb let air in as baby feeds, so the nipple does not collapse and less air is swallowed.
- **Wide, natural-shaped nipple.** Broad soft base tapering to a 10 mm teat shaft, with a 0.9 mm slow-flow feed hole so baby sets the pace. The wall tapers from 1.6 to 1.0 mm.
- **Secure nipple retention.** A moulded retention ring locks the nipple into the collar aperture; the 20 percent flange compression seals against the glass rim.
- **Easy to fill and clean.** 47 mm neck bore and a one-piece, seamless steel collar.
- **Quick-turn collar.** A 30 degree clockwise turn locks it, so it closes one-handed. The dot on the collar meets the locked mark on the sleeve; the dash mark shows the open position.
- **Secure grip.** Four ergonomic finger grooves on the sleeve and a recessed foot ring on the base that grips smooth surfaces.
- **Read the feed at a glance.** A clear window in the sleeve exposes etched marks at 60, 120, 180 and 240 mL, placed from CAD-verified volumes.
- **Feeding-temperature indicator.** A recessed 14 mm pad on the rear of the sleeve for a thermochromic temperature indicator.
- **Protected glass.** The sleeve wraps the base and shoulder and is overmoulded onto the bottle to cushion drops and bumps.
- **Travel cap.** A domed polypropylene cap snaps under the collar edge and keeps the nipple clean in a bag.

## 3. Model views

| Isometric, front right | Isometric, front left | Isometric, underside |
|---|---|---|
| ![Isometric front right](docs/images/01-iso-front-right.png) | ![Isometric front left](docs/images/02-iso-front-left.png) | ![Isometric underside](docs/images/03-iso-underside.png) |

| Front (graduation window) | Back (temperature pad) | Top |
|---|---|---|
| ![Front view](docs/images/04-front.png) | ![Back view](docs/images/05-back.png) | ![Top view](docs/images/08-top.png) |

| Left | Right | With travel cap |
|---|---|---|
| ![Left view](docs/images/06-left.png) | ![Right view](docs/images/07-right.png) | ![With travel cap](docs/images/13-with-travel-cap-iso.png) |

## 4. Section and exploded views

| Full section | Exploded |
|---|---|
| ![Full section](docs/images/09-section-front.png) | ![Exploded front](docs/images/11-exploded-front.png) |
| ![Section isometric](docs/images/10-section-iso.png) | ![Exploded isometric](docs/images/12-exploded-iso.png) |

| Collar, lug slots and nipple flange | Graduation window with etched marks |
|---|---|
| ![Collar and neck detail](docs/images/15-detail-collar-neck.png) | ![Graduation window detail](docs/images/16-detail-graduation-window.png) |

## 5. Capacity marks

Heights come from the CAD volume of the bottle interior (59 mm bore, 5 mm floor). Each level was solved against CAD volume to within 0.01 mL.

| Mark | Height above inner floor | Height above base |
|---|---|---|
| 60 mL | 22.30 mm | 27.30 mm |
| 120 mL | 44.24 mm | 49.24 mm |
| 180 mL | 66.19 mm | 71.19 mm |
| 240 mL | 88.13 mm | 93.13 mm |
| 303.0 mL (brim-full) | 120.50 mm | 125.50 mm |

## 6. Locking mechanism

The glass neck carries four lugs at 0, 90, 180 and 270 degrees. The collar skirt has four L-shaped slots: a 21 degree axial entry, then a 51 degree circumferential run whose closed end holds the lug with 1.5 degrees clearance. The slot is 3.4 mm high for a 3.0 mm lug. Turning the collar 30 degrees clockwise (viewed from above) moves each lug to the closed end, pulls the collar plate down onto the nipple flange (2.4 mm gap) and seals the bottle.

## 7. Bill of materials

| Item | Part no. | Part | Qty | Material | Volume (cm3) | Mass (g) |
|---|---|---|---|---|---|---|
| 1 | BTL-001 | Glass bottle | 1 | Borosilicate glass 3.3 (ISO 3585) | 71.12 | 158.6 |
| 2 | BTL-002 | Silicone sleeve, overmoulded | 1 | LSR, Shore A 50, translucent teal | 70.01 | 80.5 |
| 3 | BTL-003 | Steel collar | 1 | AISI 304, 0.8 mm sheet, satin | 3.08 | 24.5 |
| 4 | BTL-004 | Silicone nipple | 1 | Platinum-cured LSR, Shore A 40, food contact | 7.04 | 7.9 |
| 5 | BTL-005 | Travel cap | 1 | Polypropylene, food contact | 34.58 | 31.3 |
| | | Total | 5 | | 186.2 | 302.8 |

Masses are CAD volume multiplied by nominal material density. Full table: [`data/bill_of_materials.csv`](data/bill_of_materials.csv).

## 8. Checks done in the CAD model

- Interior volume of the glass to the rim: **303.03 mL**.
- Graduation levels solved against CAD volume: 60.00, 120.00, 180.00 and 240.00 mL.
- Interference analysis of all five parts: the only overlap is the intentional nipple-flange seal compression (556 mm3) between the collar plate and the nipple flange. All other parts are clear.
- Overall envelope: 70 mm diameter x 170 mm (176 mm with cap).

Results table: [`data/verification_results.csv`](data/verification_results.csv).

## 9. Design for manufacture

| Part | Process | Key drawing tolerances |
|---|---|---|
| Glass bottle | Press-and-blow forming, annealed, fire-polished rim, etched graduations | Body 64 +/-0.6, height 125.5 +/-0.8, neck 52 / 47 +/-0.3, wall min 2.0, lugs +/-0.2 and +/-1.5 degrees |
| Silicone sleeve | LSR overmoulding onto the primed glass, window and pad recess moulded in | Wall 3.0 +/-0.3, diameter 70 +/-0.5, height 112 +/-0.5, window 14 x 84 +/-0.4 |
| Steel collar | Deep-drawn 0.8 mm AISI 304, laser-cut L-slots, satin finish | Diameter 57.4 +/-0.15, height 18.4 +/-0.15, slot 3.4 +0.1/0, slot angle +/-0.5 degrees |
| Silicone nipple | LSR injection moulding, post-cured | Flange 3.0 +/-0.2, neck 40 +/-0.3, walls +/-0.15, feed hole 0.9 +/-0.05 |
| Travel cap | Polypropylene injection moulding | Height 64 +/-0.3, wall 2.5 +/-0.2, snap bead 55.6 +/-0.1 |

The materials specified suit boiling and steam sterilisation: borosilicate glass, platinum-cured silicone and AISI 304 stainless steel.

## 11. Files

```
baby-feeding-bottle-240ml/
├── START-HERE.md
├── README.md
├── CHANGELOG.md
├── cad/
│   ├── baby-feeding-bottle-240ml.f3d     native Fusion model (editable)
│   ├── baby-feeding-bottle-240ml.step    complete assembly
│   ├── parts/                            one STEP per part (BTL-001 to BTL-005)
│   └── stl/                              high-resolution mesh of every part and the assembly
├── data/                                 bill of materials, parameters, capacity marks, verification
└── docs/                                 specification, drawings and images
```
