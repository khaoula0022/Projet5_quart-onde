#!/usr/bin/env python3
"""
Projet 5 - Adaptation par transformateur quart d'onde (GSR)
============================================================
Dimensionnement d'une section intermédiaire lambda/4 entre deux guides
rectangulaires d'impedicances modales differentes, a la frequence centrale
f0 = 10 GHz par defaut.

Modele : mode TE10 uniquement, guides remplis d'air (eps_r = mu_r = 1),
parois parfaitement conductrices (pertes negligees). Chaque guide est
modele par sa ligne de transmission equivalente d'impedance modale Z_TE.

Formules utilisees :
    fc      = c / (2a)
    Z_TE    = eta / sqrt(1 - (fc/f)^2)
    lambda_g= lambda_0 / sqrt(1 - (fc/f)^2)
    beta    = 2*pi / lambda_g
    Z_T     = sqrt(Z1 * Z2)                      (adaptation a f0)
    L_opt   = lambda_gT(f0) / 4
    Z_in(f) = Z_T * (Z2 + j Z_T tan(beta_T L)) / (Z_T + j Z2 tan(beta_T L))
    Gamma   = (Z_in - Z1) / (Z_in + Z1)
    VSWR    = (1 + |Gamma|) / (1 - |Gamma|)

Usage :
    python simulateur_projet5.py
    python simulateur_projet5.py --f0 10 --guide1 WR-90 --guide2 WR-62
    python simulateur_projet5.py --a1 22.86 --a2 19.05 --f0 10

Dependances : numpy, matplotlib (les courbes sont sauvegardees en PNG ;
si matplotlib est absent, le script affiche seulement les resultats).
"""

import argparse
import math

import numpy as np

C = 299_792_458.0          # vitesse de la lumiere (m/s)
ETA = 376.730313668        # impedance d'onde du vide (ohm)

# Guides standards du cahier des charges : nom -> (a en mm, b en mm)
GUIDES_WR = {
    "WR-137": (34.85, 15.80),
    "WR-112": (28.50, 12.62),
    "WR-90":  (22.86, 10.16),
    "WR-75":  (19.05, 9.525),
    "WR-62":  (15.80, 7.90),
    "WR-42":  (10.668, 4.318),
}


def waveguide(f_hz, a_mm):
    """Caracteristiques TE10 d'un guide de largeur a (mm) a la frequence f."""
    a = a_mm / 1000.0
    fc = C / (2.0 * a)
    if f_hz <= fc:
        return None  # regime evanescent : le TE10 ne se propage pas
    s = math.sqrt(1.0 - (fc / f_hz) ** 2)
    lam_g = (C / f_hz) / s
    return {
        "fc": fc,                 # frequence de coupure (Hz)
        "Z": ETA / s,             # impedance modale TE (ohm)
        "lambda_g": lam_g,        # longueur d'onde guidee (m)
        "beta": 2.0 * math.pi / lam_g,  # constante de phase (rad/m)
    }


def gamma(f_hz, a1, a2, aT, L_mm, adapted):
    """Coefficient de reflexion vu a l'entree du guide 1.

    adapted=False : jonction directe guide1 -> guide2 (avant adaptation)
    adapted=True  : section de largeur aT et de longueur L inseree (apres)
    Retourne None si un des guides est sous sa coupure a cette frequence.
    """
    g1 = waveguide(f_hz, a1)
    g2 = waveguide(f_hz, a2)
    if g1 is None or g2 is None:
        return None
    if not adapted:
        return (g2["Z"] - g1["Z"]) / (g2["Z"] + g1["Z"])
    gt = waveguide(f_hz, aT)
    if gt is None:
        return None
    zt = gt["Z"]
    t = math.tan(gt["beta"] * (L_mm / 1000.0))
    zin = zt * (g2["Z"] + 1j * zt * t) / (zt + 1j * g2["Z"] * t)
    return (zin - g1["Z"]) / (zin + g1["Z"])


def s11_db(f_hz, a1, a2, aT, L_mm, adapted):
    g = gamma(f_hz, a1, a2, aT, L_mm, adapted)
    if g is None:
        return np.nan
    mag = abs(g)
    return -999.0 if mag < 1e-12 else 20.0 * math.log10(mag)


def vswr(f_hz, a1, a2, aT, L_mm, adapted):
    g = gamma(f_hz, a1, a2, aT, L_mm, adapted)
    if g is None or abs(g) >= 1.0:
        return np.inf
    return (1.0 + abs(g)) / (1.0 - abs(g))


def dimensionnement(f0_hz, a1, a2):
    """Calcul de Z_T requise, de aT et de L optimale a la frequence f0."""
    g1 = waveguide(f0_hz, a1)
    g2 = waveguide(f0_hz, a2)
    if g1 is None or g2 is None:
        raise ValueError("f0 est sous la coupure d'au moins un guide.")
    zt_req = math.sqrt(g1["Z"] * g2["Z"])
    s = ETA / zt_req
    fc_t = f0_hz * math.sqrt(max(0.0, 1.0 - s * s))
    a_t = C / (2.0 * fc_t) * 1000.0          # mm
    gt = waveguide(f0_hz, a_t)
    l_opt = gt["lambda_g"] * 1000.0 / 4.0    # mm
    return zt_req, a_t, l_opt, g1, g2, gt


def bande_passante(f0_hz, a1, a2, aT, L_mm, seuil_db, fmin, fmax, n=4000):
    """Bande contigue contenant f0 ou |S11| <= seuil_db (avec adaptation)."""
    freqs = np.linspace(fmin, fmax, n)
    vals = np.array([s11_db(f, a1, a2, aT, L_mm, True) for f in freqs])
    if s11_db(f0_hz, a1, a2, aT, L_mm, True) > seuil_db:
        return None
    i0 = int(np.argmin(np.abs(freqs - f0_hz)))
    i_lo = i0
    while i_lo > 0 and vals[i_lo - 1] <= seuil_db:
        i_lo -= 1
    i_hi = i0
    while i_hi < n - 1 and vals[i_hi + 1] <= seuil_db:
        i_hi += 1
    return freqs[i_lo] / 1e9, freqs[i_hi] / 1e9  # en GHz


def optimisation_L(f0_hz, a1, a2, aT, l_opt):
    """Balayage de L autour de l'optimum : realise la recherche du minimum
    de |S11(f0)| (etude d'optimisation demandee au paragraphe 5.2)."""
    longueurs = np.linspace(0.5 * l_opt, 1.5 * l_opt, 401)
    s11 = np.array([abs(gamma(f0_hz, a1, a2, aT, L, True)) for L in longueurs])
    i = int(np.argmin(s11))
    return longueurs, s11, longueurs[i], s11[i]


def tracer_courbes(freqs_ghz, a1, a2, aT, L_mm, l_opt, f0_hz):
    """Sauvegarde 3 figures PNG (si matplotlib est disponible)."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("[info] matplotlib absent : courbes non generees (pip install matplotlib).")
        return

    f_hz = freqs_ghz * 1e9
    s_avant = np.array([s11_db(f, a1, a2, aT, L_mm, False) for f in f_hz])
    s_apres = np.array([s11_db(f, a1, a2, aT, L_mm, True) for f in f_hz])
    v_avant = np.array([vswr(f, a1, a2, aT, L_mm, False) for f in f_hz])
    v_apres = np.array([vswr(f, a1, a2, aT, L_mm, True) for f in f_hz])

    # Figure 1 : |S11| avant/apres (exemple 1 du paragraphe 6)
    plt.figure(figsize=(9, 5))
    plt.plot(freqs_ghz, np.clip(s_avant, -60, 0), "--", color="#e63946",
             label="Sans adaptation (jonction directe)")
    plt.plot(freqs_ghz, np.clip(s_apres, -60, 0), color="#fb8500", lw=2,
             label="Avec section quart d'onde (L = %.2f mm)" % L_mm)
    plt.axhline(-20, color="#4cc9f0", ls=":", label="Seuil -20 dB")
    plt.axvline(f0_hz / 1e9, color="gray", ls="--", lw=1, label="f0")
    plt.ylim(-60, 0); plt.xlabel("Frequence (GHz)"); plt.ylabel("|S11| (dB)")
    plt.title("Projet 5 - |S11| avant / apres adaptation"); plt.grid(alpha=.3); plt.legend()
    plt.tight_layout(); plt.savefig("courbe_S11.png", dpi=150); plt.close()

    # Figure 2 : VSWR avant/apres
    plt.figure(figsize=(9, 5))
    plt.plot(freqs_ghz, np.clip(v_avant, 1, 4), "--", color="#e63946",
             label="Sans adaptation")
    plt.plot(freqs_ghz, np.clip(v_apres, 1, 4), color="#fb8500", lw=2,
             label="Avec section quart d'onde")
    plt.axvline(f0_hz / 1e9, color="gray", ls="--", lw=1, label="f0")
    plt.ylim(1, 4); plt.xlabel("Frequence (GHz)"); plt.ylabel("VSWR")
    plt.title("Projet 5 - VSWR avant / apres adaptation"); plt.grid(alpha=.3); plt.legend()
    plt.tight_layout(); plt.savefig("courbe_VSWR.png", dpi=150); plt.close()

    # Figure 3 : reflexion a f0 en fonction de L (optimisation)
    longueurs, s11_lin, l_best, _ = optimisation_L(f0_hz, a1, a2, aT, l_opt)
    s11_db_vals = 20 * np.log10(np.maximum(s11_lin, 1e-6))
    plt.figure(figsize=(9, 5))
    plt.plot(longueurs, np.clip(s11_db_vals, -60, 0), color="#fb8500", lw=2)
    plt.axvline(l_opt, color="gray", ls="--", label="L optimale theorique = %.2f mm" % l_opt)
    plt.ylim(-60, 0); plt.xlabel("Longueur L de la section (mm)")
    plt.ylabel("|S11| a f0 (dB)")
    plt.title("Projet 5 - Optimisation : |S11|(f0) en fonction de L")
    plt.grid(alpha=.3); plt.legend()
    plt.tight_layout(); plt.savefig("optimisation_L.png", dpi=150); plt.close()
    print("[courbes] courbe_S11.png, courbe_VSWR.png, optimisation_L.png generees.")


def main():
    ap = argparse.ArgumentParser(description="Projet 5 - Transformateur quart d'onde")
    ap.add_argument("--guide1", default="WR-90", choices=list(GUIDES_WR) + ["custom"],
                    help="guide d'entree (defaut : WR-90)")
    ap.add_argument("--guide2", default="WR-75", choices=list(GUIDES_WR) + ["custom"],
                    help="guide de sortie (defaut : WR-75)")
    ap.add_argument("--a1", type=float, default=None, help="largeur a1 en mm (prioritaire sur --guide1)")
    ap.add_argument("--a2", type=float, default=None, help="largeur a2 en mm (prioritaire sur --guide2)")
    ap.add_argument("--f0", type=float, default=10.0, help="frequence centrale en GHz (defaut : 10)")
    args = ap.parse_args()

    a1 = args.a1 if args.a1 is not None else GUIDES_WR[args.guide1][0]
    a2 = args.a2 if args.a2 is not None else GUIDES_WR[args.guide2][0]
    f0 = args.f0 * 1e9

    zt_req, a_t, l_opt, g1, g2, gt = dimensionnement(f0, a1, a2)

    print("=" * 68)
    print("PROJET 5 - ADAPTATION PAR TRANSFORMATEUR QUART D'ONDE")
    print("=" * 68)
    print("Frequence centrale : f0 = %.2f GHz" % args.f0)
    print("Guide 1 : a1 = %.2f mm | fc = %.3f GHz | Z1 = %.1f ohm | lambda_g1 = %.2f mm"
          % (a1, g1["fc"] / 1e9, g1["Z"], g1["lambda_g"] * 1000))
    print("Guide 2 : a2 = %.2f mm | fc = %.3f GHz | Z2 = %.1f ohm | lambda_g2 = %.2f mm"
          % (a2, g2["fc"] / 1e9, g2["Z"], g2["lambda_g"] * 1000))
    print("-" * 68)
    print("Section intermediaire : Z_T = sqrt(Z1*Z2) = %.1f ohm" % zt_req)
    print("  -> aT = %.2f mm (coupure %.3f GHz), lambda_gT = %.2f mm"
          % (a_t, gt["fc"] / 1e9, gt["lambda_g"] * 1000))
    print("  -> L optimale = lambda_gT/4 = %.2f mm" % l_opt)
    print("-" * 68)

    g_avant = gamma(f0, a1, a2, a_t, l_opt, False)
    g_apres = gamma(f0, a1, a2, a_t, l_opt, True)
    print("A f0, SANS adaptation : Gamma = %+.4f | |S11| = %.2f dB | VSWR = %.3f | "
          "Pr = %.2f %%"
          % (g_avant.real, 20 * math.log10(abs(g_avant)),
             (1 + abs(g_avant)) / (1 - abs(g_avant)), abs(g_avant) ** 2 * 100))
    print("A f0, AVEC section   : |Gamma| = %.2e | |S11| -> -infini (ideal) | VSWR = 1.000"
          % abs(g_apres))
    print("Matrice S (module) a f0, sans adaptation : "
          "[[%.3f, %.3f], [%.3f, %.3f]]" % (
              abs(g_avant), math.sqrt(max(0.0, 1 - abs(g_avant) ** 2)),
              math.sqrt(max(0.0, 1 - abs(g_avant) ** 2)), abs(g_avant)))
    print("Matrice S (module) a f0, avec adaptation : [[0, 1], [1, 0]] (ideal)")
    print("-" * 68)

    fmin, fmax = f0 * 0.7, f0 * 1.3
    for seuil in (-20, -30):
        bande = bande_passante(f0, a1, a2, a_t, l_opt, seuil, fmin, fmax)
        if bande is None:
            print("Bande |S11| <= %d dB : critere non atteint a f0" % seuil)
        else:
            print("Bande |S11| <= %d dB : %.2f -> %.2f GHz (largeur %.2f GHz, %.1f %%)"
                  % (seuil, bande[0], bande[1], bande[1] - bande[0],
                     (bande[1] - bande[0]) / args.f0 * 100))

    _, _, l_best, _ = optimisation_L(f0, a1, a2, a_t, l_opt)
    print("Optimisation : |S11(f0)| minimal pour L = %.2f mm (theorie : %.2f mm)"
          % (l_best, l_opt))
    print("=" * 68)

    freqs = np.linspace(fmin / 1e9, fmax / 1e9, 401)
    tracer_courbes(freqs, a1, a2, a_t, l_opt, l_opt, f0)


if __name__ == "__main__":
    main()
