# Start here: Jetson Orin NX Case

**One-page guide for contractors and reviewers**

## Which file to open

| You want to | Open |
|---|---|
| Edit the design in Fusion | `cad/Jetson_Orin_NX_Case.f3d` |
| Open it in any other CAD tool | `cad/Jetson_Orin_NX_Case.step` |
| Print it | `print/` (2 STL files) |
| Use the 2D geometry | `drawings/*.dxf` |
| See renders from every angle | `docs/images/` |
| See every dimension and spec | `README.md` |

## Import check

After importing the STEP file you should see **2 bodies** in the same coordinate frame:

| Body | Volume | Bounding box (X x Y x Z) |
|---|---|---|
| Case base | 20.98 cm3 | 82.8 x 57.2 x 20 mm (z 0 to 20) |
| Case lid | 9.97 cm3 | 82.8 x 57.2 x 2.4 mm (z 20 to 22.4) |

## Status

Design release, Rev A: parametric 3D model, STEP and STL files, DXF plans and renders.

## Key facts

- Overall size 82.8 x 57.2 x 22.4 mm, two parts (base and lid)
- Fits the 69.6 x 45 mm Jetson Orin NX module on four standoffs
- PETG or ABS; 4 x M2.5 self-tapping corner screws
