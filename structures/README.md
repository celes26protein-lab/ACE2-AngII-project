# ACE2–Angiotensin Structures

Receptor and ligand structures used for SMINA docking of the human ACE2 –
Angiotensin I/II system, as described in our published paper 


## Contents

| File | Description |
|---|---|
| `receptor_ACE2/1R42.pdb` | Human ACE2, PDB ID [1R42](https://www.rcsb.org/structure/1R42), non-essential ligands removed, catalytic Zn²⁺ retained |
| `ligands_Angiotensin/AngI.pdb` | Angiotensin I (DRVYIHPFHL), energy-minimized |
| `ligands_Angiotensin/AngII.pdb` | Angiotensin II (DRVYIHPF), energy-minimized |
| `ACE2-AngII-neurosnap_structure/` | Raw NeuroSnap output (`AngI.sdf`, `AngII.sdf`) |

## Sequences

| Peptide | Sequence |
|---|---|
| Ang I | Asp-Arg-Val-Tyr-Ile-His-Pro-Phe-His-Leu (DRVYIHPFHL) |
| Ang II (WT) | Asp-Arg-Val-Tyr-Ile-His-Pro-Phe (DRVYIHPF) |

## Methods

Ang II and Ang I were generated using the [NeuroSnap platform](https://neurosnap.ai)
(raw output in `ACE2-AngII-neurosnap_structure/`) and subjected to energy
minimization prior to docking.

## Citation

Suzuki YJ, Tamazawa Y, Bablu FE, Gonzales ES, Ghafoor TS, Chung CS,
Suzuki AM, Mickelson AR, Murphy EJ, Hao J, Teramoto T. Structural and
functional significance of arginine at position 2 of angiotensin II:
Implications for oxidant-mediated amino acid residue conversions.
*Free Radical Biology and Medicine* (2026).
DOI: [10.1016/j.freeradbiomed.2026.09.015](https://doi.org/10.1016/j.freeradbiomed.2026.09.015)

## License

[MIT License](LICENSE)

## Publications

Please cite these papers when you publish results created on the ClusPro server.

- R. Ashizawa, S. Kotelnikov, O. Khan, et al., "Modeling Protein–Protein and Protein–Ligand Interactions by the ClusPro Team in CASP16," *Proteins: Structure, Function, and Bioinformatics* 94, no. 1 (2026): 183–191.
- Jones G, Jindal A, Ghani U, Kotelnikov S, Egbert M, Hashemi N, Vajda S, Padhorny D, Kozakov D. Elucidation of protein function using computational docking and hotspot analysis by ClusPro and FTMap. *Acta Crystallogr D Struct Biol.* 2022 Jun 1;78(Pt 6):690-697.
- Desta IT, Porter KA, Xia B, Kozakov D, Vajda S. Performance and Its Limits in Rigid Body Protein-Protein Docking. *Structure.* 2020 Sep;28(9):1071-1081.
- Vajda S, Yueh C, Beglov D, Bohnuud T, Mottarella SE, Xia B, Hall DR, Kozakov D. New additions to the ClusPro server motivated by CAPRI. *Proteins: Structure, Function, and Bioinformatics.* 2017 Mar;85(3):435-444.
- Kozakov D, Hall DR, Xia B, Porter KA, Padhorny D, Yueh C, Beglov D, Vajda S. The ClusPro web server for protein-protein docking. *Nature Protocols.* 2017 Feb;12(2):255-278.
- Kozakov D, Beglov D, Bohnuud T, Mottarella S, Xia B, Hall DR, Vajda, S. How good is automated protein docking? *Proteins: Structure, Function, and Bioinformatics.* 2013 Dec;81(12):2159-66.

