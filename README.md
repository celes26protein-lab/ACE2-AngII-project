# ACE2–Angiotensin: Docking and Molecular Dynamics

Docking and molecular dynamics of human ACE2 with Angiotensin I and
Angiotensin II, supporting a 2026 paper in *Free Radical Biology and
Medicine* (see [Citation](#citation)).

The four stages of the work were previously kept in separate repositories.
They are now folders of this one.

| Stage | Folder | What is in it |
|---|---|---|
| 1. Structures | [`structures/`](structures/) | ACE2 receptor (PDB [1R42](https://www.rcsb.org/structure/1R42)) and the energy-minimised Ang I / Ang II peptides |
| 2. Docking | [`smina-docking/`](smina-docking/) | SMINA runs, configuration files, poses and the docking log |
| 3. MD | [`gromacs/`](gromacs/) | Topologies, `.mdp` parameter files, structures at each stage and the run script |
| 4. Analysis | [`analysis/`](analysis/) | `.xvg` output, Python analysis scripts and the result figures |

Trajectory files (`.xtc`, `.trr`) are not included because of their size.
Everything needed to repeat the analysis from the saved `.xvg` output is here.

## Results

<p align="center">
  <img width="48%" src="analysis/Result_pdf/Zn_peptide%20distance_time.png" alt="Zn–peptide distance over time"/>
  <img width="48%" src="analysis/Result_pdf/contacts_ace2_AngI_II.png" alt="ACE2–peptide contacts"/>
</p>

| Metric | Ang I | Ang II |
|---|---|---|
| Docking score | −8.5 kcal/mol | −7.4 kcal/mol |
| Zn²⁺ distance in the docked pose | 4.1 Å | 2.3 Å |
| Minimum Zn²⁺–peptide distance (MD) | 26.27 ± 0.51 Å | 24.62 ± 0.50 Å |
| ACE2 contacts (mean) | 3059 | 2670 |
| Hydrogen bonds (mean) | 5.57 ± 0.90 | 5.15 ± 0.88 |

Ang I forms the broader interface: a better docking score, more contacts
and slightly more hydrogen bonds. Ang II instead stays closer to the
catalytic Zn²⁺, both in the docked pose and throughout the trajectory.
This matches the competition assay, where Ang II reduced ACE2 activity
more effectively than Ang I at the same concentration.

Contact number measures how *broadly* a peptide sits on the surface, not
how catalytically relevant that contact is, so the larger Ang I interface
should not be read as stronger binding at the active site.

Full tables, statistics and the discussion are in
[`analysis/README.md`](analysis/README.md).

## Method

```
structures/  →  smina-docking/  →  gromacs/  →  analysis/
   1R42.pdb       SMINA poses       1 ns MD      .xvg → figures
```

The receptor came from PDB 1R42 with non-essential ligands removed and the
catalytic Zn²⁺ retained. The peptides were built with NeuroSnap and
energy-minimised. The best docked poses were solvated in TIP3P water with
the AMBER99SB-ILDN force field, neutralised, minimised, equilibrated
(NVT then NPT at 300 K) and run for 1 ns in GROMACS 2019.6. One trajectory
per complex; no replicates were run.

## Reproduce

```bash
git clone https://github.com/celes26protein-lab/ACE2-AngII-project.git
cd ACE2-AngII-project
pip install numpy pandas matplotlib
python analysis/scripts/AngI_II_dist_Zn.py
```

The analysis scripts read the `.xvg` files in `analysis/xvg/`, so they run
without repeating the simulation. To repeat the MD itself, see
[`gromacs/README.md`](gromacs/README.md).

## Repos
1. [structures](../structures/) — receptor/ligand structures
2. [smina-docking](../smina-docking/) — docking runs and results
3. [gromacs](../gromacs/) — MD simulation
4. [analysis](../analysis/) — trajectory analysis

## Citation

Suzuki YJ, Tamazawa Y, Bablu FE, Gonzales ES, Ghafoor TS, Chung CS,
Suzuki AM, Mickelson AR, Murphy EJ, Hao J, Teramoto T. Structural and
functional significance of arginine at position 2 of angiotensin II:
Implications for oxidant-mediated amino acid residue conversions.
*Free Radical Biology and Medicine* (2026).
DOI: [10.1016/j.freeradbiomed.2026.09.015](https://doi.org/10.1016/j.freeradbiomed.2026.09.015)

## License

[MIT License](LICENSE)
