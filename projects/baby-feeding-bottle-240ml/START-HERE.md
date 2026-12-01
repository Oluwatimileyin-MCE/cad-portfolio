# Start here (for contractors and reviewers)

**What this is:** a premium 240 mL borosilicate glass baby feeding bottle with a silicone grip sleeve, a one-piece steel quick-turn collar, an anti-colic silicone nipple and a snap-on travel cap. Five parts. This page tells you which file to open and what to check first.

**Units:** millimetres. **Materials:** borosilicate glass, silicone (LSR), AISI 304 stainless steel, polypropylene.

---

## 1. Which file do I open?

| I want to... | Open this |
|---|---|
| Import the model into my CAD tool | [`cad/baby-feeding-bottle-240ml.step`](cad/baby-feeding-bottle-240ml.step) |
| Edit the design in Autodesk Fusion | [`cad/baby-feeding-bottle-240ml.f3d`](cad/baby-feeding-bottle-240ml.f3d) |
| Get a single part | [`cad/parts/`](cad/parts/) |
| Get meshes for printing or review | [`cad/stl/`](cad/stl/) |
| Read the full specification and tolerances | [`docs/SPECIFICATION.md`](docs/SPECIFICATION.md) |
| See every dimension | [`data/design_parameters.csv`](data/design_parameters.csv) |
| See the bill of materials | [`data/bill_of_materials.csv`](data/bill_of_materials.csv) |
| See the capacity marks | [`data/capacity_marks.csv`](data/capacity_marks.csv) |
| See the verification numbers | [`data/verification_results.csv`](data/verification_results.csv) |
| Understand the design | [`README.md`](README.md) |
| Just look at it | [`docs/images/`](docs/images/) |

## 2. Check the import worked

The STEP assembly contains five solids: `BTL-001 Glass Bottle`, `BTL-002 Silicone Sleeve`, `BTL-003 Steel Collar`, `BTL-004 Silicone Nipple` and `BTL-005 Travel Cap`. The model is exported from Fusion with Y pointing up, the origin on the bottle axis at the underside of the sleeve, and the graduation window facing +Z. After import, check:

- Sleeve outside diameter is **70 mm** and the glass body is **64 mm**.
- Collar is **57.4 mm** in diameter and **18.4 mm** tall.
- Overall extents are **x -35 to 35, y 0 to 176, z -35 to 35 mm** with the cap; the nipple tip is at y = 170.

If these do not match, check your import unit setting (millimetres).

## 3. Key numbers at a glance

| | |
|---|---|
| Capacity | 240 mL nominal, 303.0 mL brim-full |
| Overall size | 70 mm diameter x 170 mm tall (176 mm with cap) |
| Glass | 64 mm body, 52 mm neck, 47 mm bore, 2.5 mm wall, 5.0 mm floor |
| Sleeve | 70 mm diameter, 3.0 mm wall, 14 x 84 mm graduation window |
| Collar | 57.4 mm diameter, 18.4 mm tall, 0.8 mm AISI 304 |
| Nipple | 41.5 mm tall, 54 mm flange, 0.9 mm feed hole, 2 vent slits |
| Lock | 4 lugs, 30 degree clockwise turn |
| Flange seal | 3.0 mm free, 2.4 mm locked (20 percent) |
| Mass | 271 g empty without cap, 303 g with cap |
| Interference | Only the intentional flange seal compression (556 mm3) |

## 4. What is included

- Complete 3D assembly with materials assigned, plus one STEP per part and STL meshes
- Specification with dimensions, tolerances and manufacturing process for every part
- Bill of materials, parameter table, capacity marks and verification results
- Section, exploded and detail renders from eight standard views

## 5. Questions?

**Oluwatimileyin Oluleye**, CAD Designer
[oluwatimileyinoluleye@gmail.com](mailto:oluwatimileyinoluleye@gmail.com) · [LinkedIn](https://www.linkedin.com/in/oluwatimileyinoluleye)
