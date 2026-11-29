# Petrol Engine Connecting Rod — CNC Design & Manufacturing Package

A precision-machined connecting rod (rod + split cap) modelled in **Autodesk Fusion**, with a dimensioned and toleranced drawing (GD&T), a complete four-setup CAM program, post-processed G-code, and a manufacturing and inspection plan.

![Connecting rod — isometric](images/cad_01_iso_front_top_right.png)

## At a glance

| | |
|---|---|
| Part | Connecting rod body (Item 1) and split cap, I-section shank |
| Overall size | 242 × 62 × 30 mm |
| Centre distance | 195 mm (H6) |
| Big-end bore | Ø42 H7 (+0.025 / 0) |
| Small-end bore | Ø22 H7 (+0.021 / 0) |
| Big-end width / small-end width | 30 g6 / 28 g6 |
| Shank | 12 mm thick, depth 25 → 20 mm, 3 mm web recess each face |
| Lug bolt holes | 2 × Ø6.6 through (M6) |
| Oil hole | Ø4 with 0.8 × 45° countersink |
| Material | Alloy steel (42CrMo4 / AISI 4140 class) |
| Mass (rod / cap) | 628 g / 122 g |
| CAM | 4 setups, 15 operations, 9 tools, ≈ 100 min cutting time (Fusion estimate) |

## Views

| | |
|---|---|
| ![Isometric, front top left](images/cad_02_iso_front_top_left.png) | ![Isometric, rear bottom right](images/cad_03_iso_rear_bottom_right.png) |
| ![Isometric, rear top left](images/cad_04_iso_rear_top_left.png) | ![Front](images/cad_05_front.png) |
| ![Top](images/cad_06_top.png) | ![Right](images/cad_07_right.png) |
| ![Back](images/cad_08_back.png) | |

## Technical drawing

`drawings/CR-001_connecting_rod_drawing.pdf` — A3 sheet with front view, top view, section A-A, size tolerances, surface finish, notes and a geometric-tolerance table (cylindricity, perpendicularity, parallelism, flatness, position; datums A and B).

![Drawing CR-001](drawings/CR-001_connecting_rod_drawing.png)

## CAM summary

Programmed in the Fusion Manufacture workspace; every toolpath is generated and simulated, and the outer-profile finishing passes were checked in the G-code to run on the outside of the part.

| Setup | Orientation | Operations |
|---|---|---|
| **Op10** — Side A | Tool axis +Z | Face · 3D adaptive rough · web pocket · outer profile finish |
| **Op20** — Side B | Flipped about X | Face · 3D adaptive rough · web pocket · outer profile finish · bore semi-finish · ream Ø22 H7 · fine-bore Ø42 H7 |
| **Op30** — Lug holes | Tool axis −X (from split face) | Spot drill · drill Ø6.6 |
| **Op40** — Oil hole | Tool axis +Y | Spot drill · drill Ø4 |

Full tooling, feeds, speeds and rationale are in [`docs/manufacturing_plan.md`](docs/manufacturing_plan.md).

## CAM simulation

Full toolpath simulation of all four setups in the Fusion Manufacture workspace, showing the tool and holder moving over the stock through every operation until the finished part.

[![CAM simulation preview](images/cam_simulation_preview.gif)](video/cam_simulation.mp4)

▶ **[Watch the full simulation (video/cam_simulation.mp4, 2 min 13 s)](video/cam_simulation.mp4)**

| | |
|---|---|
| ![Simulation 1](images/sim_01.jpg) | ![Simulation 2](images/sim_02.jpg) |
| ![Simulation 3](images/sim_03.jpg) | ![Simulation 4](images/sim_04.jpg) |

## Repository contents

```
cad/        connecting-rod.f3d · connecting-rod-assembly.step · .stl (assembly, rod, cap)
drawings/   CR-001 drawing (PDF + PNG)
cam/nc/     14 Fanuc-post G-code programs (one per tool and setup)
docs/       specification.md · manufacturing_plan.md
images/     model renders from multiple angles, simulation stills and preview
video/      cam_simulation.mp4 (full toolpath simulation)
```

## Documents

- [`docs/specification.md`](docs/specification.md) — dimensions, fits, GD&T, surface finish, mass properties
- [`docs/manufacturing_plan.md`](docs/manufacturing_plan.md) — setups, tooling, operation sequence, production scenarios, inspection plan

## Scope

Prototype and reference model for CNC machining demonstration. Engine-service use would require separate load, fatigue and fit validation.
