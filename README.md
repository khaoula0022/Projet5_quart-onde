# Projet 5 — Adaptation par transformateur quart d'onde

**GSR · Guides d'ondes et dispositifs hyperfréquences**

Application Web interactive qui dimensionne une **section intermédiaire quart d'onde** permettant d'adapter deux guides rectangulaires d'impédances modales différentes, calcule ses performances avant/après adaptation et étudie sa bande passante.

## Cas par défaut (f₀ = 10 GHz)

| | Guide 1 (WR-90) | Section λ/4 | Guide 2 (WR-75) |
|---|---|---|---|
| a × b (mm) | 22,86 × 10,16 | **20,51 × 9,84** | 19,05 × 9,525 |
| f<sub>c</sub> (GHz) | 6,56 | **7,31** | 7,87 |
| Z<sub>TE</sub> à 10 GHz | 499,0 Ω | **551,9 Ω = √(Z₁·Z₂)** | 610,4 Ω |
| λ<sub>g</sub> (mm) | 39,71 | 43,92 | 48,58 |

**Longueur optimale : L = λ<sub>g,T</sub>/4 = 10,98 mm**

- Sans adaptation à 10 GHz : |S₁₁| = −19,96 dB, VSWR = 1,22
- Avec adaptation à 10 GHz : |S₁₁| → −∞ (modèle sans pertes), VSWR = 1,00
- Bande |S₁₁| ≤ −30 dB : 9,35 → 12,50 GHz (31,5 %)

## Lancer l'application

Aucune installation requise : ouvrir `index.html` dans un navigateur (fichier unique, sans dépendance externe), ou l'héberger via **GitHub Pages** / **Vercel**.

Fonctionnalités : choix des guides (normes WR ou dimensions libres), fréquence centrale réglable, dimensionnement automatique de a<sub>T</sub> et L (ou mode manuel pour l'étude de sensibilité), courbes |S₁₁|(f) et VSWR(f) avant/après, bandes passantes aux seuils −10/−15/−20/−30 dB, alertes de coupure et de régime multimode, export du résumé des résultats. Schéma 3D animé (ondes incidentes/réfléchies, champ E TE₁₀ oscillant), matrice S à f₀ avant/après, distribution du champ \|E(z)\| le long du dispositif, curseur de fréquence cliquable sur les courbes, étude de sensibilité aux tolérances et impression/PDF.

## Modèle

Mode TE₁₀, guides remplis d'air, parois parfaitement conductrices :

- f<sub>c</sub> = c/(2a)
- Z<sub>TE</sub> = η / √(1 − (f<sub>c</sub>/f)²)
- λ<sub>g</sub> = λ₀ / √(1 − (f<sub>c</sub>/f)²)
- Z<sub>T</sub> = √(Z₁·Z₂), L = λ<sub>g,T</sub>(f₀)/4
- Z<sub>in</sub>(f) = Z<sub>T</sub>[Z₂ + jZ<sub>T</sub>tan(β<sub>T</sub>L)] / [Z<sub>T</sub> + jZ₂tan(β<sub>T</sub>L)], Γ = (Z<sub>in</sub>−Z₁)/(Z<sub>in</sub>+Z₁)

Limites : modèle de ligne équivalente (impédance d'onde utilisée comme impédance caractéristique), jonctions abruptes sans diffraction ni conversion de mode, pertes négligées. Voir `RAPPORT.md` pour l'étude complète.

## Fichiers

| Fichier | Contenu |
|---|---|
| `index.html` | Application Web interactive (code + interface, fichier unique) |
| `simulateur_projet5.py` | Code source Python commenté (NumPy/Matplotlib) : calculs, optimisation de L, génération des courbes PNG |
| `courbe_S11.png`, `courbe_VSWR.png`, `optimisation_L.png` | Résultats graphiques générés par le script Python |
| `RAPPORT.md` | Rapport technique : théorie, dimensionnement, matrice S, bande passante, sensibilité, limites, conformité au cahier des charges |
| `GUIDE-GITHUB.md` | Pas à pas pour publier ce projet sur GitHub |
