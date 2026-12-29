# Figures préparées, pas illustrations décoratives
Exécution effective Python matplotlib 3.10.8, NumPy 2.3.5; SVG/PDF/PNG générés, inspection visuelle des PNG et correction de Fig3. Source des figures 1/2/4 : équations qualifiées 33847a6, données théoriques. Fig3 : deux fichiers historiques à 09c3ba2, SHA Git 7067a531722d4fb93a2066ee96a854e0df2aacab et 21c43ea4f33c5d26e32b396b40adde96fc99695b.

- Fig01 (construction) : pair-wise separating geometry in coordinates u=x−mᵢ and Qᵢ. Common suffix |Qᵢ|≤1/8. Colored subsets satisfy respective historical lower constraint; other historic constraints can only shrink them. Dots selected witnesses. Analytical illustration, not data.
- Fig02 (thresholds) : family-specific exact critical relaxation, historical M,L, T=1–64. Below curve separation holds; at/above threshold common witness. Dimensionless quantities, not measurement.
- Fig03 (observation) : historical computation only. 286 decreases disappear under common promise; 225 accompanied by removed histories, remaining 61 by promised-cell changes. Matched diagnostic 48 cases per horizon, no memory cap. Archive includes external storage and reads; approximate failures not all information insufficiency.
- Fig04 (memory) : theoretical T-bit lower bound compared with one explicit grid encoding ceil(log₂N)+ceil(log₂N²) bits, not minimal memory nor arbitrary witness precision.

Reproduce: `MPLCONFIGDIR=/tmp/mslab-mpl python render_figures.py sources figures`. No new physical data.
