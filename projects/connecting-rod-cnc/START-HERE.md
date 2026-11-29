# Start here: Petrol Engine Connecting Rod (CR-001)

**One-page guide for contractors and reviewers**

## Which file to open

| You want to | Open |
|---|---|
| Edit the design in Fusion | `cad/connecting-rod.f3d` |
| Open it in any other CAD tool | `cad/connecting-rod-assembly.step` |
| View or print the mesh | `cad/` (assembly STL, rod STL, cap STL) |
| Read the drawing with GD&T | `drawings/CR-001_connecting_rod_drawing.pdf` |
| See every dimension, fit and tolerance | `docs/specification.md` |
| See setups, tooling, feeds and inspection plan | `docs/manufacturing_plan.md` |
| Run the machine programs | `cam/nc/` (14 Fanuc programs, one per tool) |
| Watch the CAM simulation | `video/cam_simulation.mp4` |

## Import check

After importing the STEP file you should see **2 bodies** in one coordinate frame (big-end bore axis on the Z axis through the origin, rod along +X):

| Body | Volume | Bounding box (X x Y x Z) |
|---|---|---|
| Connecting rod | 81.24 cm3 | 217.0 x 62.0 x 30.0 mm (x 0 to 217) |
| Rod cap | 15.74 cm3 | 25.0 x 62.0 x 30.0 mm (x -25 to 0) |

Rod and cap meet at the split face on the x = 0 plane.

## Status

Complete design release, Rev A: two-body 3D model, A3 drawing with size tolerances and geometric tolerances, specification, manufacturing and inspection plan, four-setup Fusion Manufacture program with simulation video, and 14 posted NC programs.

## Key facts

- 242 x 62 x 30 mm overall, centre distance 195 mm (H6)
- Big-end bore 42 H7, small-end bore 22 H7, widths 30 g6 and 28 g6
- 2 x 6.6 mm lug bolt holes (M6) and a 4 mm oil hole with countersink
- Alloy steel (42CrMo4 class); rod 628 g, cap 122 g
- CAM: 4 setups, 15 operations, 9 tools, about 100 min cutting time (Fusion estimate)

## Questions?

**Oluwatimileyin Oluleye**, CAD Designer: oluwatimileyinoluleye@gmail.com
