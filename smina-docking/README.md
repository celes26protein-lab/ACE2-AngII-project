# ACE2–Angiotensin SMINA Docking

SMINA molecular docking of Ang I and Ang II onto human ACE2, as described
in our published paper.

## Hypothesis

Molecular docking predicted stronger overall interaction of Ang I with
ACE2, likely reflecting the larger contact surface provided by the
decapeptide structure. However, functional competition experiments
demonstrated that Ang II was substantially more effective at inhibiting
cleavage of the fluorogenic ACE2 substrate. These findings suggest that
overall docking score does not necessarily reflect occupation of the
catalytically relevant substrate-binding mode. Ang II may engage the
active-site groove in a manner that more effectively excludes the
fluorogenic substrate, whereas Ang I may establish extensive contacts
outside the critical catalytic recognition geometry. Thus, substrate
competition appears to be determined more by productive active-site
engagement than by overall predicted binding energy.

## Contents

```
docking/
├── config_AngI.txt        # SMINA config for the AngI run
├── config_AngII.txt       # SMINA config for the AngII run
├── SMINA_Docking_code      # SMINA docking code
├── ace2.pdbqt              # Receptor, before docking
├── AngI.pdbqt              # Ligand, before docking
├── AngII.pdbqt             # Ligand, before docking
├── AngI_out.pdbqt          # Ligand poses, after docking
├── AngII_out.pdbqt         # Ligand poses, after docking
├── AngI.log                # Raw SMINA console output (AngI run)
└── AngII.log               # Raw SMINA console output (AngII run)
```

Receptor (`ace2.pdbqt`) and ligand (`AngI.pdbqt`, `AngII.pdbqt`) files are
included in `docking/`. The receptor was prepared from `1R42.pdb` in
[ACE2-AngII-structures](https://github.com/celes26protein-lab/ACE2-AngII-structures),
retaining the catalytic Zn²⁺ ion.

## Method

Molecular docking was performed using the [SMINA](https://sourceforge.net/projects/smina/)
docking tool with the parameters below. The best-scoring docking poses
were selected for subsequent MD analysis.

```bash
smina --receptor ace2.pdbqt --ligand AngI.pdbqt \
      --center_x 53.141 --center_y 68.638 --center_z 31.204 \
      --size_x 25 --size_y 25 --size_z 25 \
      --exhaustiveness 8 \
      --out AngI_out.pdbqt --log AngI.log

smina --receptor ace2.pdbqt --ligand AngII.pdbqt \
      --center_x 53.141 --center_y 68.638 --center_z 31.204 \
      --size_x 25 --size_y 25 --size_z 25 \
      --exhaustiveness 8 \
      --out AngII_out.pdbqt --log AngII.log
```

`num_modes` was left at its SMINA default (9), which matches the 9 poses
reported in both logs.

## Results

| Ligand | Best Affinity (kcal/mol) | Binding | Zn²⁺ Distance |
|--------|---------------------------|---------|----------------|
| Ang II | -7.4                      | Middle  | 2.3 Å          |
| Ang I  | -8.5                      | Strong  | 4.1 Å          |

## Interpretation

**Binding-strength rule of thumb** (SMINA/Vina-scale affinity):

| Affinity (kcal/mol) | Interpretation |
|---|---|
| > -6 | weak / no binding |
| -7 to -9 | plausible biological interaction |
| < -9 | strong binding |

Both Ang I (-8.5) and Ang II (-7.4) fall in the "plausible biological
interaction" range, with Ang I scoring somewhat more favorably overall.

**Pose stability:** for both ligands, the top poses cluster tightly
(Ang I: -8.5 to -8.0 kcal/mol across modes 1–9; Ang II: -7.4 to -7.1
kcal/mol), with RMSD differences indicating the same binding pocket with
only minor orientation changes between modes. This suggests each peptide
consistently finds a defined, stable binding site on ACE2 rather than
binding at random surface locations.

**Biological meaning:** a defined, reproducible binding pocket is
consistent with a genuine interaction site rather than nonspecific
surface adhesion — for both peptides.

**Limitation:** SMINA docking scores are not a direct measure of true
biochemical affinity — the calculation does not include solvent or
dynamics, and (as the [Hypothesis](#hypothesis) above illustrates) a
better overall docking score does not guarantee more effective
occupation of the catalytically relevant binding mode. This is why the
docking results here are followed up with MD simulation
([ACE2-AngII-GROMACS](https://github.com/celes26protein-lab/ACE2-AngII-GROMACS))
and trajectory analysis
([ACE2-AngII-analysis](https://github.com/celes26protein-lab/ACE2-AngII-analysis)).

## Citation

Suzuki YJ, Tamazawa Y, Bablu FE, Gonzales ES, Ghafoor TS, Chung CS,
Suzuki AM, Mickelson AR, Murphy EJ, Hao J, Teramoto T. Structural and
functional significance of arginine at position 2 of angiotensin II:
Implications for oxidant-mediated amino acid residue conversions.
*Free Radical Biology and Medicine* (2026).
DOI: [10.1016/j.freeradbiomed.2026.09.015](https://doi.org/10.1016/j.freeradbiomed.2026.09.015)

## License

[MIT License](LICENSE)
