#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p donnees resultats
g++ -O2 -std=c++17 simulation.cpp -o simulation
python verifier_physique.py > resultats/verification_physique.json
for p in 0 1 2 3 4 5; do
  ./simulation "$p" .0025 .0025 > "donnees/coarse_$p.csv" &
  ./simulation "$p" .00125 .0025 > "donnees/fine_$p.csv" &
done
wait
python essais_isoles.py
python analyse.py --src donnees --out resultats
python diagnostic_pics.py
