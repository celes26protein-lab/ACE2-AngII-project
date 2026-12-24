# ACE2–Angiotensin MD Simulation

GROMACS molecular dynamics simulations of the human ACE2–Angiotensin I and
ACE2–Angiotensin II complexes, as described in our published paper
(see [Citation](#citation)).

This repository is part of a linked series:

1. [ACE2-AngII-structures](https://github.com/celes26protein-lab/ACE2-AngII-structures) — receptor/ligand structures
2. [ACE2-AngII-smina-docking](https://github.com/celes26protein-lab/ACE2-AngII-smina-docking) — docking runs and results
3. **ACE2-AngII-GROMACS** (this repository) — MD simulation
4. [ACE2-AngII-analysis](https://github.com/celes26protein-lab/ACE2-AngII-analysis) — trajectory analysis

## Contents

```
MD_AngI/      # topology files (topol.top and .itp) for the ACE2–Ang I complex
MD_AngII/     # topology files for the ACE2–Ang II complex
Topology/     # structures at each stage (processed, solvated, ions, em, nvt, npt, md)
mdp_files/    # GROMACS parameter files: ions, em, nvt, npt, md
Script/       # MD_script.sh — the full pipeline from box setup to production MD
```

Trajectory files (`.xtc`, `.trr`) are not included because of file size
limits. The analysis output derived from them is in
[ACE2-AngII-analysis](https://github.com/celes26protein-lab/ACE2-AngII-analysis).

## Method

Starting structures came from the SMINA docking poses in
[ACE2-AngII-smina-docking](https://github.com/celes26protein-lab/ACE2-AngII-smina-docking).
Topologies were generated with `gmx pdb2gmx` using the AMBER99SB-ILDN force
field and the TIP3P water model. Each complex was placed in a cubic box with
a minimum solute–edge distance of 1.0 nm, solvated, and neutralised with
Na⁺/Cl⁻ ions.

| Stage | Settings |
|---|---|
| Energy minimisation | steepest descent, up to 50,000 steps, emtol 1000 kJ/mol/nm |
| NVT equilibration | 100 ps, 300 K, V-rescale thermostat |
| NPT equilibration | 100 ps, 300 K, 1 bar, Parrinello-Rahman barostat |
| Production MD | 1 ns, 2 fs time step, frames written every 10 ps |

PME electrostatics, 1.0 nm cut-offs, LINCS constraints on bonds involving
hydrogen. One trajectory per complex; no replicates were run.

GROMACS version: 2019.6

## Reproduce

```bash
cd Script
./MD_script.sh AngI     # or AngII
```

The script expects the topology and parameter files in the layout described
in its header. Adjust the paths if you run it from a different directory.

## Citation

Suzuki YJ, Tamazawa Y, Bablu FE, Gonzales ES, Ghafoor TS, Chung CS,
Suzuki AM, Mickelson AR, Murphy EJ, Hao J, Teramoto T. Structural and
functional significance of arginine at position 2 of angiotensin II:
Implications for oxidant-mediated amino acid residue conversions.
*Free Radical Biology and Medicine* (2026).
DOI: [10.1016/j.freeradbiomed.2026.09.015](https://doi.org/10.1016/j.freeradbiomed.2026.09.015)

## License

MIT
