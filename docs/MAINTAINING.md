# Maintaining this repository

Notes for the repository owner. Clients do not need this page.

## How the repository is organised

```
cad-portfolio/
+-- README.md                  # public index
+-- docs/MAINTAINING.md        # this page
+-- projects/
|   +-- <project-name>/        # one folder per design, lower-case-with-hyphens
|       +-- START-HERE.md      # one-page guide: which file to open, status, open items
|       +-- README.md          # case study: brief, process, verification, status
|       +-- CHANGELOG.md       # revision history
|       +-- cad/               # .f3d / .step / .stl model exports
|       +-- cam/, video/       # CNC projects: NC programs and simulation video
|       +-- print/             # STL print files (where applicable)
|       +-- data/              # parameter tables, test results (CSV)
|       +-- drawings/, docs/, images/   # drawings, specs and renders
+-- templates/
|   +-- project-template/      # copy this to start a new project
+-- .gitattributes             # Git LFS rules for large CAD/binary files
+-- .gitignore
```

## Adding a new project

1. Copy `templates/project-template/` to `projects/<new-project-name>/`.
2. Fill in its `START-HERE.md` first, then `README.md` and `CHANGELOG.md`.
3. Export the model from Fusion into `cad/`: **File > Export** as `.f3d` (editable in Fusion) and `.step` (opens in any CAD tool).
4. Put drawings and images in `drawings/`, `docs/` and `images/`, and parameter tables and test results in `data/`.
5. Add a row to the matching group table in the root `README.md`. Keep the newest project at the top of its group.
6. Commit and push:

```bash
git add projects/<new-project-name> README.md
git commit -m "Add <new-project-name>"
git push
```

## One-time setup on a new machine

```bash
git lfs install
git clone https://github.com/Oluwatimileyin-MCE/cad-portfolio.git
```

## Notes

- **Git LFS:** CAD files (`.f3d`, `.step`, `.stl` and similar), PDFs and videos are tracked with Git LFS (see `.gitattributes`). Screenshots (`.png`, `.jpg`) are normal files so they show in READMEs. GitHub's free LFS allowance is limited, so check the current limits. If you outgrow it, keep only `.step` files and drawings in the repo.
- **Licence:** no licence file is set, so all rights are reserved. The public README states that designs are portfolio samples available to commission or license.
- **Honesty about status:** every project README states what was verified and what was not. Keep that habit.
