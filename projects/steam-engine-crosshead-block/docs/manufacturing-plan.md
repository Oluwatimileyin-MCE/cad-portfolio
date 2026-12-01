# Manufacturing Plan - Steam Engine Crosshead Block (XH-CH-001)

## 1. Part and process summary

| Item | Detail |
|---|---|
| Material | Carbon steel C45 / EN8 (CS), normalised |
| Stock | Rectangular bar, 2 mm allowance per side |
| Machine class | 3-axis VMC, HAAS VF-2 class |
| Setups | 4 (top, bottom, pin hole, tapered bore) |
| Operations | 14 |
| Estimated cycle time | about 120 min per part (Fusion estimate: 49.5 + 49.5 + 3.9 + 17.0 min) |

## 2. Why this sequence

1. **Setups 1 and 2 (Y+, then Y-).** The fork gap, cotter slot, R5 root radii and the round shank and collar are all reachable from the Y faces. Machining both sides first removes most of the material while the bar is rigid, and exposes the fork as a U-shape that a 25 mm adaptive cutter clears efficiently.
2. **Setup 3 (Z+).** The pin hole axis is along Z. Drilling and boring after the profile is complete locates the hole from the finished geometry and keeps its axis perpendicular to the prong faces (datum C).
3. **Setup 4 (X-).** The deep tapered bore is machined last with the part standing on the fork, held across the 100 mm prong width, so the bore axis (datum B) is generated in one setup with the end face (datum A).

Each later setup uses the stock remaining after the previous setup (continue machining), so toolpaths cut only the remaining material.

## 3. Operation list

| Setup | Op | Strategy | Tool | Purpose |
|---|---|---|---|---|
| 1 | OP10 | Face | D50 face mill | Clean top, establish height |
| 1 | OP20 | 3D adaptive | D25 flat endmill | Rough shank, fork, gap, slot (0.5 mm stock to leave) |
| 1 | OP30 | Adaptive (rest) | D12 flat endmill | Clear corners and the slot the D25 cutter cannot reach |
| 1 | OP40 | 3D parallel | D10 ball endmill | Finish collar, shank and transition surfaces |
| 2 | OP10-OP40 | As Setup 1 | As Setup 1 | Opposite side |
| 3 | OP10 | Face | D50 face mill | Clean prong outer face |
| 3 | OP20 | Drill | D25 drill | Pilot pin hole through both prongs |
| 3 | OP30 | Bore (helical) | D16 flat endmill | Open pin hole to D32 |
| 4 | OP10 | Face | D50 face mill | Square collar end face (datum A) |
| 4 | OP20 | Drill | D20 drill | Pilot for tapered bore, 92 mm deep |
| 4 | OP30 | Adaptive (rest) | D12 flat endmill | Generate the D25 to D20 taper (0 mm stock to leave) |

## 4. Workholding

| Setup | Method |
|---|---|
| 1 and 2 | Machinist vise on the 66 mm width of the bar, parallels under the stock, edge stop on the collar end |
| 3 | Vise across the Y faces, prong outer faces vertical, hard stop on the collar end |
| 4 | Part on the prong tips, vise across the 100 mm prong width, collar end face upward |

## 5. Quality plan

| Feature | Requirement | Method |
|---|---|---|
| Pin hole D32 H7 | +0.025 / 0, Ra 1.6, cylindricity 0.01 | Finish boring or reaming with offset adjustment; plug or air gauge |
| Pin hole position | D0.05 to A and B | CMM or height gauge on datum fixture |
| Tapered bore | D25 / D20, depth 92, Ra 1.6 | Taper plug gauge with blue check against the piston rod |
| Cotter slot | 24 x 25 +/-0.1, 32 from A | Slip gauge and calipers |
| Gap | 40 H9, parallelism 0.03 | Micrometer at three positions |
| Shank and collar | Runout 0.05 to B | Dial indicator on V-blocks or bore mandrel |
| All | ISO 2768-mK | Calipers, first-off report |

First-off inspection covers every dimension on drawing XH-CH-001; in-process checks cover the pin hole and tapered bore on every part.

## 6. Production scenarios

| Scenario | Quantity | Blank | Process changes | Notes |
|---|---|---|---|---|
| Prototype / one-off | 1-5 | Bar stock | As documented above | Lowest tooling cost; about 2 h machine time per part |
| Small batch | 10-100 | Bar stock | Soft jaws or a fixture plate for setups 3 and 4; presetter-measured tool lengths; first-off then sampling | Combine setups 1 and 2 on a fixture with a stop for a repeatable flip |
| Series | 500+ | Closed-die forged blank near net shape | Rough machining reduced to finishing passes; dedicated hydraulic fixtures; pallet pool; in-process probing on pin hole and bore | Forging removes most of the 49.5 min roughing time per side |

## 7. Safety and handling

- Use flood coolant on all steel operations and evacuate chips during the 92 mm deep drilling.
- Peck-drill the D20 and D25 holes; keep tool stick-out within the recommendation for the D50 face mill.
- Deburr and break sharp edges 0.3 mm max; clean bores before measuring.
