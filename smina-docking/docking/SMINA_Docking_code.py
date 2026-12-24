#!/bin/bash
# =============================================================
# ACE2 vs Ang I / Ang II — SMINA docking pipeline
# =============================================================
# Requirements:
#   - smina        (https://sourceforge.net/projects/smina/)
#   - Open Babel    (for PDB -> PDBQT conversion; `brew install open-babel` on Mac)
#
# Usage:
#   ./run_docking.sh
#
# Expected input files (edit paths if needed):
#   structures/ACE2.pdb
#   structures/AngI.pdb
#   structures/AngII.pdb
# =============================================================

set -e  # stop the script if any command fails

# ---- paths -----------------------------------------------------
STRUCT_DIR="structures"
OUT_DIR="docking_results"
mkdir -p "$OUT_DIR"

# ---- 1. Convert receptor and ligands: PDB -> PDBQT -------------
# -xr : treat the receptor as rigid
# -h  : add polar hydrogens (required for docking)
obabel "$STRUCT_DIR/ACE2.pdb"  -O "$OUT_DIR/ACE2.pdbqt"  -xr -h
obabel "$STRUCT_DIR/AngI.pdb"  -O "$OUT_DIR/AngI.pdbqt"  -h
obabel "$STRUCT_DIR/AngII.pdb" -O "$OUT_DIR/AngII.pdbqt" -h

# ---- 2. Docking box (shared by both runs) -----------------------
CENTER_X=53.141
CENTER_Y=68.638
CENTER_Z=31.204
SIZE_X=25
SIZE_Y=25
SIZE_Z=25
EXHAUSTIVENESS=8

# ---- 3. Run SMINA: ACE2 vs Ang I --------------------------------
smina \
  --receptor "$OUT_DIR/ACE2.pdbqt" \
  --ligand   "$OUT_DIR/AngI.pdbqt" \
  --center_x $CENTER_X --center_y $CENTER_Y --center_z $CENTER_Z \
  --size_x   $SIZE_X   --size_y   $SIZE_Y   --size_z   $SIZE_Z \
  --exhaustiveness $EXHAUSTIVENESS \
  --out "$OUT_DIR/AngI_docked.pdbqt" \
  --log "$OUT_DIR/log_AngI.txt"

# ---- 4. Run SMINA: ACE2 vs Ang II -------------------------------
smina \
  --receptor "$OUT_DIR/ACE2.pdbqt" \
  --ligand   "$OUT_DIR/AngII.pdbqt" \
  --center_x $CENTER_X --center_y $CENTER_Y --center_z $CENTER_Z \
  --size_x   $SIZE_X   --size_y   $SIZE_Y   --size_z   $SIZE_Z \
  --exhaustiveness $EXHAUSTIVENESS \
  --out "$OUT_DIR/AngII_docked.pdbqt" \
  --log "$OUT_DIR/log_AngII.txt"

echo "Done. Results in $OUT_DIR/"
echo "  - AngI_docked.pdbqt  / log_AngI.txt"
echo "  - AngII_docked.pdbqt / log_AngII.txt"
