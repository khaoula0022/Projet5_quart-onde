# Projet 5 — Adaptation par transformateur quart d'onde

**Filière : GSR — Guides d'ondes et dispositifs hyperfréquences**
**Application interactive : `index.html` (ce dossier)**

---

## 1. Problème et cahier des charges

Adapter, à la fréquence centrale **f₀ = 10 GHz**, deux guides rectangulaires d'impédances modales différentes par une **section intermédiaire unique de longueur λg/4** (transformateur quart d'onde), puis :

1. calculer les impédances modales des deux guides à f₀ ;
2. déterminer la largeur a<sub>T</sub> et la longueur optimale L de la section ;
3. vérifier l'adaptation à f₀ (objectif : |S₁₁| minimal, idéalement → −∞ dans le modèle) ;
4. étudier la bande passante de l'adaptation ;
5. comparer les performances avant / après adaptation.

**Choix des guides (cas par défaut de l'application)**

| Guide | a × b (mm) | Bande usuelle | Contient 10 GHz ? |
|---|---|---|---|
| Entrée : **WR-90** | 22,86 × 10,16 | 8,2 – 12,4 GHz | Oui |
| Sortie : **WR-75** | 19,05 × 9,525 | 10 – 15 GHz | Oui (borne basse) |

Les deux guides sont des standards commerciaux adjacents dont les bandes usuelles incluent f₀. L'application permet de changer de couple (WR-137, WR-112, WR-90, WR-75, WR-62, WR-42 ou dimensions libres).

## 2. Modèle et hypothèses

- Mode **TE₁₀ seul**, guides remplis d'air (εᵣ = μᵣ = 1), parois parfaitement conductrices (pertes négligées dans un premier temps, conformément à l'énoncé commun).
- Chaque guide est représenté par sa **ligne de transmission équivalente** d'impédance modale Z<sub>TE</sub> :

  \[
  f_c=\frac{c}{2a},\qquad
  Z_{TE}=\frac{\eta}{\sqrt{1-(f_c/f)^2}},\qquad
  \lambda_g=\frac{\lambda_0}{\sqrt{1-(f_c/f)^2}},\qquad
  \beta=\frac{2\pi}{\lambda_g}
  \]

  avec η = 376,73 Ω, λ₀ = c/f.

- La section intermédiaire (a<sub>T</sub>, b<sub>T</sub>, L) est un tronçon de ligne d'impédance Z<sub>T</sub>(f) terminé par Z₂(f) :

  \[
  Z_{in}(f)=Z_T\,\frac{Z_2+jZ_T\tan(\beta_T L)}{Z_T+jZ_2\tan(\beta_T L)},\qquad
  \Gamma=\frac{Z_{in}-Z_1}{Z_{in}+Z_1},\qquad
  \mathrm{VSWR}=\frac{1+|\Gamma|}{1-|\Gamma|}
  \]

  Sans adaptation, Z<sub>in</sub> = Z₂ (jonction directe).

## 3. Dimensionnement à f₀ = 10 GHz

### 3.1 Impédances modales des deux guides

| Grandeur à 10 GHz | Guide 1 — WR-90 | Guide 2 — WR-75 |
|---|---|---|
| a × b (mm) | 22,86 × 10,16 | 19,05 × 9,525 |
| f<sub>c</sub> = c/(2a) | **6,56 GHz** | **7,87 GHz** |
| Z<sub>TE</sub> = η/√(1−(f<sub>c</sub>/f₀)²) | **499,0 Ω** | **610,4 Ω** |
| λ<sub>g</sub> | **39,71 mm** | **48,58 mm** |
| β | 158,2 rad/m | 129,3 rad/m |

Rapport d'impédances : Z₂/Z₁ = 610,4/499,0 = **1,22**.

### 3.2 Section intermédiaire

Condition d'adaptation parfaite à f₀ : **Z<sub>T</sub> = √(Z₁·Z₂)** :

\[
Z_T=\sqrt{499{,}0\times610{,}4}= \mathbf{551{,}9\ \Omega}
\]

On en déduit la coupure de la section : √(1−(f<sub>c,T</sub>/f₀)²) = η/Z<sub>T</sub> = 0,6826, soit
f<sub>c,T</sub> = f₀·√(1−0,6826²) = **7,31 GHz**, puis :

\[
a_T=\frac{c}{2f_{c,T}}=\mathbf{20{,}51\ mm}
\]

La largeur a<sub>T</sub> est bien comprise entre a₂ et a₁ (transition monotone 22,86 → 20,51 → 19,05 mm).
La hauteur b<sub>T</sub> n'intervient pas dans Z<sub>TE</sub> ni λ<sub>g</sub> du TE₁₀ ; on la prend égale à la moyenne de b₁ et b₂ : **b<sub>T</sub> = 9,84 mm**.

Longueur d'onde guidée dans la section à f₀ : λ<sub>g,T</sub> = λ₀/0,6826 = 30/0,6826 = **43,92 mm**.
Longueur optimale (quart d'onde) :

\[
\boxed{L=\lambda_{g,T}/4 = 43{,}92/4 = \mathbf{10{,}98\ mm}}
\]

**Vérification à f₀ :** β<sub>T</sub>L = π/2 ⇒ tan(β<sub>T</sub>L) → ∞ ⇒ Z<sub>in</sub> = Z<sub>T</sub>²/Z₂ = Z₁ = 499,0 Ω ⇒ Γ = 0. L'adaptation est parfaite dans le modèle.

### 3.3 Récapitulatif du dimensionnement

| Élément | a (mm) | b (mm) | f<sub>c</sub> (GHz) | Z<sub>TE</sub> à 10 GHz (Ω) | λ<sub>g</sub> (mm) |
|---|---|---|---|---|---|
| Guide 1 (WR-90) | 22,86 | 10,16 | 6,56 | 499,0 | 39,71 |
| **Section quart d'onde** | **20,51** | **9,84** | **7,31** | **551,9** | **43,92** |
| Guide 2 (WR-75) | 19,05 | 9,525 | 7,87 | 610,4 | 48,58 |

Longueur de la section : **L = 10,98 mm** (≈ λ<sub>g,T</sub>/4).

## 4. Performances avant / après adaptation à f₀

| Critère à 10 GHz | Sans adaptation | Avec transformateur λ/4 |
|---|---|---|
| Γ | +0,1005 | 0 (idéal) |
| \|S₁₁\| | **−19,96 dB** | **−∞ (modèle sans pertes)** |
| VSWR | 1,22 | 1,00 |
| Puissance réfléchie | 1,01 % | 0 % |
| Puissance transmise | 98,99 % | 100 % |

Le désaccord initial est modéré (rapport 1,22) : les 3/4 du gain sont conceptuels (annulation exacte de la réflexion à f₀) plutôt que spectaculaires en coefficient — la valeur pédagogique est dans le dimensionnement et la bande.

## 5. Bande passante de l'adaptation

Hors de f₀, tan(β<sub>T</sub>L) s'écarte de ∞ et les impédances Z₁(f), Z₂(f) dispersent : |S₁₁| remonte. Résultats du modèle (balayage 7–13 GHz, cf. courbes de l'application) :

| f (GHz) | \|S₁₁\| sans (dB) | \|S₁₁\| avec (dB) |
|---|---|---|
| 8,0 | −5,7 | −7,3 ⚠ |
| 9,0 | −15,4 | −24,1 |
| 9,5 | −17,9 | −33,0 |
| **10,0** | **−20,0** | **−∞** |
| 10,5 | −21,7 | −37,3 |
| 11,0 | −23,2 | −33,1 |
| 12,0 | −25,7 | −30,4 |

Bandes contiguës contenant f₀ où le critère est satisfait :

- **|S₁₁| ≤ −30 dB : 9,35 → 12,50 GHz**, soit **3,15 GHz de large (31,5 %)** — bande d'« excellente adaptation » ;
- **|S₁₁| ≤ −20 dB : dès 8,72 GHz** et jusqu'au-delà de la fenêtre étudiée (12 GHz+) : aux hautes fréquences Z₁, Z₂ et Z<sub>T</sub> convergent toutes vers η, donc le désaccord naturel diminue et le critère reste satisfait. Il faut donc citer la borne basse (8,72 GHz) et préciser la fenêtre, plutôt qu'une bande symétrique autour de f₀ ;
- à 8 GHz, la section **dégrade** légèrement le résultat (−7,3 dB contre −5,7 dB) : le transformateur n'est efficace qu'autour de sa fréquence de dimensionnement.

**Lecture physique :** le quart d'onde est une adaptation **mono-fréquence** (inverseur d'impédance à βL = π/2). Sa bande utile s'élargit quand le rapport Z₂/Z₁ est faible, et se resserre quand il est élevé.

### 5.1 Cas à contraste fort (option WR-90 → WR-62 dans l'application)

Pour illustrer ce compromis, l'application propose WR-90 → WR-62 (bouton « contraste fort ») :

- Z₂ = 1191,6 Ω à 10 GHz, rapport Z₂/Z₁ = **2,39** ; sans adaptation : |S₁₁| = **−7,8 dB**, VSWR = 2,39 (20 % de puissance réfléchie) ;
- dimensionnement : Z<sub>T</sub> = **771 Ω**, a<sub>T</sub> = **17,18 mm**, λ<sub>g,T</sub> = 61,37 mm, **L = 15,34 mm** ;
- bande |S₁₁| ≤ −20 dB : **9,78 → 10,51 GHz seulement (0,73 GHz, 7,3 %)**.

Le gain à f₀ est spectaculaire mais la bande est ~4 fois plus étroite qu'à −30 dB dans le cas WR-75. De plus, WR-62 à 10 GHz est proche de sa coupure (f<sub>c</sub> = 9,49 GHz) et hors de sa bande usuelle (12,4–18 GHz) : dispersion forte, sensibilité accrue. C'est pourquoi le cas par défaut retenu est WR-90 → WR-75.

## 6. Sensibilité paramétrique (tolérances)

À f₀, autour du dimensionnement optimal :

- erreur de longueur L de **±5 %** → |S₁₁| ≈ **−42 dB** (encore excellent) ;
- erreur de largeur a<sub>T</sub> de **±2 %** (L inchangée) → |S₁₁| ≈ **−33 dB**.

La largeur est le paramètre critique : elle fixe à la fois Z<sub>T</sub> et λ<sub>g,T</sub> (donc la longueur électrique). L'application permet de le vérifier en décochant « Calcul automatique ».

## 7. Limites du modèle et pistes d'amélioration

1. **Modèle de ligne équivalente** : l'impédance d'onde TE est utilisée comme impédance caractéristique. Cohérent pour les rapports d'impédances, mais une analyse pleine onde (raccordement modal, HFSS/CST) est nécessaire pour quantifier diffraction aux jonctions et conversion de mode.
2. **Pertes négligées** : en pratique le creux à f₀ sera moins profond (−25 à −35 dB typiques) et |S₂₁| < 0 dB.
3. **Monomode vérifié** pour le cas par défaut : les coupures des modes supérieurs sont à 13,11 GHz (TE₂₀, WR-90) et 15,74 GHz (WR-75), donc au-dessus de f₀ ; l'application signale automatiquement tout passage en multimode ou sous la coupure.
4. **Élargissement de bande** : transformateur multi-sections (paliers intermédiaires), transition progressive (taper), ou section compensée par plots/screw réglables.

## 8. Utilisation de l'application (`index.html`)

- **Paramètres** : normes WR des deux guides (ou dimensions libres a, b), fréquence centrale f₀, fenêtre de balayage ±20/30/50 %.
- **Dimensionnement automatique** : a<sub>T</sub> et L calculés à chaque changement ; décochez pour une étude manuelle (sensibilité).
- **Résultats** : schéma, tableau à f₀, comparaison avant/après, courbes |S₁₁|(f) et VSWR(f), bandes passantes pour les seuils −10/−15/−20/−30 dB, tableau paramétrique à 0,9 f₀ … 1,1 f₀.
- **Export** : boutons « Copier le résumé » et « Télécharger (.txt) » pour coller les résultats dans le rapport.

**Correspondance avec les livrables attendus (§5 et §8 de l'énoncé)** : étude théorique et modèle mathématique (§2–3 ci-dessus), modélisation numérique (fonctions `wg`, `evalGamma` dans le code source commenté), interface Web interactive (ce simulateur), étude paramétrique et bande passante (§5–6), comparaison avant/après optimisation (§4).

---

## 9. Matrice S à f₀ = 10 GHz (valeurs en module)

Matrice des paramètres S en ondes de puissance (normées), en module |Sᵢⱼ| :

| | Sans adaptation | Avec section quart d'onde (idéal) |
|---|---|---|
| **\|S₁₁\|** | 0,1005 (−19,96 dB) | 0 (−∞ dB) |
| **\|S₂₁\|** | 0,9949 (−0,04 dB) | 1 (0 dB) |
| **\|S₁₂\|** | 0,9949 | 1 |
| **\|S₂₂\|** | 0,1005 | 0 |

La matrice est symétrique en module (dispositif réciproque et sans pertes : |S₁₁|² + |S₂₁|² = 1 des deux côtés). Les phases dépendent des plans de référence choisis aux extrémités de la section ; en module, l'adaptation parfaite à f₀ donne la matrice d'un « court-circuit » de transmission : [[0, 1], [1, 0]].

## 10. Code source Python (§5.2 et §7 de l'énoncé)

Le fichier **`simulateur_projet5.py`** (inclus dans le dépôt) reproduit tous les calculs du présent rapport et de l'application Web :

- fonctions `waveguide()` (f<sub>c</sub>, Z<sub>TE</sub>, λ<sub>g</sub>, β) et `gamma()` (Z<sub>in</sub> d'un tronçon terminé, coefficient Γ) ;
- `dimensionnement()` : Z<sub>T</sub> = √(Z₁Z₂), largeur a<sub>T</sub>, longueur optimale L = λ<sub>g,T</sub>/4 ;
- `bande_passante()` : bandes contiguës à −20 dB et −30 dB ;
- `optimisation_L()` : balayage de L autour de l'optimum et recherche du minimum de |S₁₁(f₀)| — le minimum numérique retrouve L = 10,98 mm, en accord avec la théorie λ<sub>g,T</sub>/4 ;
- génération de 3 figures (`courbe_S11.png`, `courbe_VSWR.png`, `optimisation_L.png`).

Utilisation :

```bash
pip install numpy matplotlib
python simulateur_projet5.py                              # WR-90 -> WR-75 a 10 GHz
python simulateur_projet5.py --guide2 WR-62               # cas a contraste fort
python simulateur_projet5.py --a1 22.86 --a2 19.05 --f0 10
```

Résultats vérifiés pour le cas par défaut : Z₁ = 499,0 Ω, Z₂ = 610,4 Ω, Z<sub>T</sub> = 551,9 Ω, a<sub>T</sub> = 20,51 mm, L = 10,98 mm ; bandes −20 dB (8,72769 GHz → bord de fenêtre) et −30 dB (9,36 → 12,50 GHz) ; pour WR-90 → WR-62 : Z<sub>T</sub> = 771,1 Ω, a<sub>T</sub> = 17,18 mm, L = 15,34 mm, bande −20 dB de 9,79 à 10,51 GHz.

## 11. Correspondance avec le cahier des charges

| Exigence de l'énoncé | Où elle est couverte |
|---|---|
| §5.1 Principe, applications, modes, coupures, constantes, impédances, modèle, Γ et matrice S | §1–3 et §9 du présent rapport |
| §5.2 Modélisation numérique Python + études paramétriques + optimisation | `simulateur_projet5.py` (§10) ; balayage de L (figure `optimisation_L.png`) |
| §5.3 Interface Web interactive (curseurs, boutons, champs ; mise à jour automatique) | `index.html` : curseurs a₁, a₂, f₀, a<sub>T</sub>, L ; presets WR ; calcul automatique ou manuel |
| §6 Paramètres S et Γ en fonction de la fréquence | Courbes \|S₁₁\|(f) avant/après dans l'application et `courbe_S11.png` |
| §6 Coupures, λ<sub>g</sub>, impédances modales | Tableau de dimensionnement §3.3 et cartes de l'application |
| §6 Répartition des puissances | Puissances réfléchie/transmise avant/après (§4) |
| §6 Performances avant et après adaptation/optimisation | §4 (à f₀) et §5 (hors bande) ; sensibilité §6 |
| §6 Distributions des champs électriques | Enveloppe \|E(z)\| le long du dispositif dans l'application Web (modèle de ligne équivalente à f₀) ; analyse pleine onde des conversions modales hors périmètre (voir limites §7) |
| §8 Rapport scientifique et technique | Le présent fichier `RAPPORT.md` |
| §8 Code source complet et commenté | `index.html` (interface + calcul, commenté) et `simulateur_projet5.py` |
| §8 Application Web fonctionnelle | `index.html`, hébergeable via GitHub Pages |
| §8 Résultats de simulations + étude paramétrique + optimisation | §5–6 du rapport, figures PNG générées par le script Python |
| §8 Comparaison résultats / cahier des charges | §4–5 : adaptation parfaite à f₀ dans le modèle, bande −30 dB de 31,5 %, limites discutées au §7 |
| §9 Hypothèses et limites justifiées | §2 (hypothèses) et §7 (limites) |

## 12. Plan de présentation orale (~10 minutes)

1. **Contexte** : à quoi sert une adaptation d'impédance en hyperfréquences (radar, satellite, faisceaux hertziens) — §1.
2. **Problème** : jonction directe WR-90/WR-75 → réflexion Γ = +0,10, |S₁₁| = −19,96 dB à 10 GHz.
3. **Principe** : un tronçon λ/4 inverse l'impédance (Z<sub>in</sub> = Z<sub>T</sub>²/Z₂) — schéma de l'application.
4. **Dimensionnement** : Z₁ = 499 Ω, Z₂ = 610 Ω ⇒ Z<sub>T</sub> = √(Z₁Z₂) = 552 Ω ⇒ a<sub>T</sub> = 20,51 mm, L = λ<sub>g,T</sub>/4 = 10,98 mm.
5. **Résultat clé** : à f₀, |S₁₁| → −∞ (modèle), VSWR = 1 ; matrice S = [[0,1],[1,0]].
6. **Bande passante** : courbe |S₁₁|(f) avant/après ; −30 dB sur 9,36–12,50 GHz ; dégradation à 8 GHz.
7. **Démonstration en direct** : changer la fréquence, passer en manuel, décaler L de ±5 % (sensibilité).
8. **Compromis** : cas WR-62, rapport 2,39 → bande −20 dB de seulement 7,2 % : une section unique ne peut pas tout adapter large bande.
9. **Limites et améliorations** : modèle sans pertes, jonctions abruptes, validation pleine onde ; multi-sections pour élargir la bande.
10. **Conclusion** : cahier des charges tenu à f₀ dans le modèle, bande utile quantifiée, outil interactif livré (Web + Python).
