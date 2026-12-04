#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
S1 v2 - Modele de couts reproductible du projet d'enceintes home-cinema DIY.

Execution : python3 modele_couts_v2.py [dossier_sortie]
Sorties   : S1v2-modele-couts.csv          (grille config x gamme x variante x format x conception)
            S1v2-leviers-evolution-commerce.csv (leviers, chemin d'evolution, comparaison commerce)
            stdout : tableaux Markdown repris dans le rapport S1v2.

Prix en euros TTC, marche France/UE, releves du 04/12/2026 (sources dans le rapport et dans
01-recherches/R5, R8, C1-C5). Toute valeur marquee  # EST  est une estimation.
Le temps de fabrication n'est jamais valorise (decision D19).
Aucune orientation finale n'est recommandee par ce modele.
"""
import csv, math, os, sys
from collections import OrderedDict

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
TOL = 0.05  # tolerance des controles (euros)

# =============================================================================
# 1. PRIX ET HYPOTHESES (tout est ici)
# =============================================================================
GAMMES = ["eco", "med", "amb"]
CONFIGS = OrderedDict([  # nS = surround + arrieres, nH = hauteurs, nSub = caissons
    ("5.1",   dict(nS=2, nH=0, nSub=1)),
    ("7.1",   dict(nS=4, nH=0, nSub=1)),
    ("7.2",   dict(nS=4, nH=0, nSub=2)),
    ("5.1.2", dict(nS=2, nH=2, nSub=1)),
    ("5.1.4", dict(nS=2, nH=4, nSub=1)),
    ("7.1.4", dict(nS=4, nH=4, nSub=1)),
    ("7.2.4", dict(nS=4, nH=4, nSub=2)),
])
def n_canaux(cfg):  # canaux amplifies hors caisson
    c = CONFIGS[cfg]; return 3 + c["nS"] + c["nH"]

# --- 1.1 Archetypes "conception propre" (S1 v1 + corrections C1/C4) ---------
# hp, filtre (EUR/enceinte), panel (m2 de panneau, renforts et chutes de forme inclus),
# ext (m2 de surface exterieure, base des finitions, C3), voies (canaux d'ampli en actif),
# extra (EUR : chambre de medium, event...)
PROPRE = {
 # Frontales bibliotheque 2 voies ~15 L (S1 v1 ; amb : nouvelle bibliotheque 2 voies Satori)
 ("F","bib","eco"): dict(hp=49.40, filtre=25, panel=0.72, ext=0.50, voies=2, desc="SB16PFC25-4 + ND25FA-4, clos 15 L"),
 ("F","bib","med"): dict(hp=107.90, filtre=50, panel=0.72, ext=0.50, voies=2, desc="SB17NRXC35-8 + SB26STC-C000-4, clos 15 L"),
 ("F","bib","amb"): dict(hp=354.90, filtre=120, panel=0.85, ext=0.60, voies=2, desc="Satori MW19P-8 + TW29DN-8, ~20 L"),
 # Frontales colonne : 2,5 voies 50 L (C1 par.3.2) en eco/med ; 3 voies 90 L (S1 v1) en amb
 ("F","col","eco"): dict(hp=82.85, filtre=30, panel=1.56, ext=1.30, voies=3, desc="2 x SB16PFC25-8 + ND25FA-4, 2,5 voies 50 L"),
 ("F","col","med"): dict(hp=180.85, filtre=60, panel=1.56, ext=1.30, voies=3, desc="2 x SB17NRXC35-8 + SB26STC, 2,5 voies 50 L"),
 ("F","col","amb"): dict(hp=764.80, filtre=250, panel=2.23, ext=1.51, voies=3, desc="2 x Revelator 18W/8531G00 + MR13P-8 + TW29DN-8, 3 voies 90 L"),
 # Centrale horizontale basse sous TV (D4) : 3 voies a medium vertical (C4 par.3.2), sans lobing
 ("C","-","eco"): dict(hp=103.80, filtre=70, panel=0.95, ext=0.70, voies=3, extra=10,
                       desc="2 x SB13PFCR25-8 + medium FSL-0512R01-08 + ND25FA-4, 3 voies"),
 ("C","-","med"): dict(hp=234.80, filtre=125, panel=1.05, ext=0.75, voies=3, extra=10,
                       desc="2 x SB15NRXC30-8 + RS52FN-8 + SB26STC, 3 voies (Zmin ~3,15 ohms : limite)"),
 ("C","-","amb"): dict(hp=684.80, filtre=250, panel=1.19, ext=0.85, voies=3,
                       desc="2 x Satori MW16P-8 + MR13P-8 + TW29DN-8, 3 voies 35 L"),
 # Surround / arrieres
 ("S","-","eco"): dict(hp=44.40, filtre=12, panel=0.45, ext=0.36, voies=2, desc="SB13PFC25-4 + ND25FA-4, 7 L"),
 ("S","-","med"): dict(hp=103.40, filtre=50, panel=0.50, ext=0.36, voies=2, desc="SB15NRXC30-8 + SB26STC, 9 L"),
 ("S","-","amb"): dict(hp=329.90, filtre=120, panel=0.60, ext=0.42, voies=2, desc="Satori MW16P-8 + TW29DN-8, 10 L"),
 # Hauteurs : coaxial en clos 5 L
 ("H","-","eco"): dict(hp=41.95, filtre=6, panel=0.34, ext=0.28, voies=1, desc="Dayton CX120-8 (couper >= 150 Hz)"),
 ("H","-","med"): dict(hp=56.95, filtre=15, panel=0.34, ext=0.28, voies=1, desc="SB16PFC25-4-COAX"),
 ("H","-","amb"): dict(hp=199.95, filtre=60, panel=0.40, ext=0.30, voies=1, desc="Seas L12RE/XFC"),
}
# Centrale MTM couchee de S1 v1 (lobing non traite ; eco cablee en SERIE, ~6,8 ohms, C4) : levier
MTM = {
 "eco": dict(hp=72.85, filtre=30, panel=0.86, ext=0.64, voies=2, desc="2 x SB13PFC25-4 en serie + ND25FA-4 (MTM couchee)"),
 "med": dict(hp=171.85, filtre=60, panel=0.86, ext=0.64, voies=2, desc="2 x SB15NRXC30-8 + SB26STC (MTM couchee)"),
 "amb": PROPRE[("C","-","amb")],
}
# Caissons (C4 : base niveau salon -10 dB -> reflex 150 L en eco et med ; clos 100 L suffit en amb)
SUB = {
 "eco": dict(hp=66.95, plaque=149.95, panel=2.60, ext=1.96, event=20, desc="PCS12-4, reflex 150 L, SPA100-D (~108 dB a 25 Hz)"),
 "med": dict(hp=299.95, plaque=249.95, panel=2.60, ext=1.96, event=20, desc="RSS315HF-4, reflex 150 L, SAM-300D (~110 dB a 25 Hz)"),
 "amb": dict(hp=379.95, plaque=499.95, panel=2.30, ext=1.75, event=0, desc="UMII15-22, clos 100 L, Hypex FA501 (~106 dB a 25 Hz)"),
}
SUB_REF_AMB = dict(hp=379.95, plaque=499.95, panel=3.60, ext=2.80, event=20,
                   desc="UMII15-22, reflex 300 L, FA501 (~113 dB a 25 Hz)")  # EST surfaces
SUB_V1 = {  # caissons clos de S1 v1 (pour la comparaison v1 -> v2)
 "eco": dict(hp=66.95, plaque=149.95, panel=1.52, ext=1.30, event=0),
 "med": dict(hp=299.95, plaque=249.95, panel=1.60, ext=1.30, event=0),
}

# --- 1.2 Conceptions publiees (C1, kits Lautsprechershop "LS" et Troels/Jantzen "TG") ---
# LS : prix du kit (HP + filtre + amortissant + bornier + vis), reparti 40 % HP / 60 % filtre et
#      accessoires (EST, C1 : 55-65 % pour la Cinema Basic R1) ; TG : HP Soundimports + kit Jantzen
#      (filtre + amortissant + accessoires, sans bornier). Surfaces = cotes publiees, ext x 1,2.
def _ls(kit, panel, ext, desc, voies=2):
    return dict(hp=round(kit*0.4, 2), filtre=round(kit*0.6, 2), panel=panel, ext=ext, kit="LS", voies=voies, desc=desc)
def _tg(hp, filtre, panel, ext, desc, voies=2):
    return dict(hp=hp, filtre=filtre, panel=panel, ext=ext, kit="TG", voies=voies, desc=desc)
PUBLIEE = {
 ("F","bib","eco"): _ls(143.00, 0.564, 0.470, "Mini-Monitor Basic MK3 (Hobby HiFi), kit LS"),
 ("F","bib","med"): _tg(125.40, 141.0, 0.624, 0.520, "Troels SBA 61-MFC Level 2"),
 ("F","bib","amb"): _tg(374.90, 273.0, 0.858, 0.715, "Troels SBA MW19 Monitor Level 2 (cotes estimees)"),
 ("F","col","eco"): _ls(256.00, 1.163, 0.969, "CT 304 (Klang+Ton), 2,5 voies, kit LS", voies=3),
 ("F","col","med"): _tg(131.35, 102.0, 1.503, 1.253, "Troels SBA 861 PFCR Level 2, 3 voies", voies=3),
 ("F","col","amb"): _tg(549.85, 242.0, 1.384, 1.153, "Troels SBA 761, 2,5 voies Satori", voies=3),
 ("C","-","eco"):   _ls(314.00, 0.329, 0.274, "Yamuna (Klang+Ton), 2 voies verticale, 81 dB"),
 ("C","-","med"):   _tg(350.30, 191.0, 1.211, 1.009, "Troels Discovery Center Level 2, 3 voies", voies=3),
 ("C","-","amb"):   _ls(1566.00, 1.278, 1.065, "El Centro (Klang+Ton), 3 voies Seas", voies=3),
 ("S","-","eco"):   _ls(122.00, 0.337, 0.281, "MiniSat Basic (Hobby HiFi), kit LS"),
 ("S","-","med"):   _tg(125.40, 141.0, 0.624, 0.520, "Troels SBA 61-MFC Level 2"),
 ("S","-","amb"):   _tg(374.90, 273.0, 0.858, 0.715, "Troels SBA MW19 Monitor Level 2"),
 ("H","-","eco"):   dict(hp=40.0, filtre=30.0, panel=0.25, ext=0.20, kit="NS", voies=1,
                         desc="Visaton Nano Sat MK II (pack 139,95 EUR/paire, contenu non verifie, EST)"),
 ("H","-","med"):   _ls(140.00, 0.360, 0.297, "Cinema Basic R1 (Klang+Ton), kit LS", voies=1),
 ("H","-","amb"):   _ls(408.00, 0.870, 0.728, "Mirach (Klang+Ton), version murale, kit LS", voies=1),
}

# --- 1.3 Taux par gamme ------------------------------------------------------
BOIS = {"eco": 20.9, "med": 26.0, "amb": 54.5}   # EUR/m2 effectif (MDF plaque 16,74 x 1,25 ; MDF predecoupe 22,6 x 1,15 ;
                                                  # contreplaque de FEUILLUS 43,6 x 1,25 - et non bouleau)
BOIS_SUB = 29.5 * 1.25                            # MDF 25 mm Castorama 87,90 EUR / 2,98 m2, chutes 25 % (C3)
BOIS_OPT = {"mdf_plaque": 20.9, "mdf_decoupe": 26.0, "feuillus": 54.5,
            "bouleau": 60.0 * 1.25}               # bouleau en plaque de negoce 55-65 EUR/m2 (EST, C3)
FINITION = {"peinture": 14.0, "vinyle": 15.0, "placage": 75.0}   # EUR/m2 de surface EXTERIEURE (C3 : 9-19 / 7-22 / 61-90)
FIN_OUTIL = {"peinture": 11.0, "vinyle": 20.0, "placage": 33.0}  # outillage specifique une fois (C3)
FIN_BASE = {"eco": "peinture", "med": "vinyle", "amb": "placage"}
AMORT = {"F": {"eco": 2, "med": 5, "amb": 15}, "C": {"eco": 2, "med": 5, "amb": 10}, "S": {"eco": 2, "med": 5, "amb": 10},
         "H": {"eco": 1, "med": 2, "amb": 5}, "SUB": {"eco": 8, "med": 15, "amb": 25}}
COLLE = {"F": {"eco": 4, "med": 6, "amb": 10}, "H": {"eco": 3, "med": 5, "amb": 8}, "SUB": {"eco": 8, "med": 10, "amb": 15}}
COLLE["C"] = COLLE["S"] = COLLE["F"]
BORNIER = {"sat": {"eco": 2.95, "med": 10.45, "amb": 20.95}, "H": {"eco": 1.45, "med": 2.95, "amb": 10.45}}
GRILLE = {"sat": {"eco": 0, "med": 8, "amb": 20}, "H": {"eco": 12.95, "med": 15, "amb": 30}, "SUB": {"eco": 0, "med": 10, "amb": 20}}
SUPPORT = {"Fbib": {"eco": 5, "med": 20, "amb": 20}, "Fcol": {"eco": 5, "med": 10, "amb": 20},
           "C": {"eco": 3, "med": 5, "amb": 10}, "S": {"eco": 6, "med": 12, "amb": 20},
           "H": {"eco": 6, "med": 33, "amb": 33},    # NOUVEAU (C3) : support DIY 3 + chevilles 3 ; Vogel's 30 + chevilles 3
           "SUB": {"eco": 10, "med": 15, "amb": 40}}
CABLE_M = {"eco": 0.41, "med": 1.66, "amb": 3.09}   # EUR/m (Sonero, sssnake SPK225, Cordial FRNC)
FICHE = {"eco": 0, "med": 2, "amb": 5}              # fiches banane par enceinte passive
LONG = {"F": 5, "C": 5, "S": 9, "H": 10}            # m de cable par enceinte
CABLE_SUB = {"eco": 15, "med": 20, "amb": 30}       # cable RCA 10 m par caisson
ATELIER = {"eco": 30, "med": 50, "amb": 80}         # consommables d'atelier, EST
ESSAI_DESIGN = 50.0                                  # composants d'essai par design en conception propre (C1 : 30-80, EST)
PORT = {"eco": (20, 2), "med": (25, 2), "amb": (40, 3)}  # forfait + par enceinte, EST
ALEAS = 0.05                                         # 5 % du materiel DIY (enceintes + electronique DIY)
# Mesure (D12 : equipement complet inclus) : UMIK-1 109 (Audiophonics) + DATS V3 159,90 (Audiophonics,
# 04/12/2026) + LCR-metre 30 (EST) + pied de micro 20 (EST) ; VituixCAD, REW gratuits
MESURE = {"complete": 109 + 159.90 + 30 + 20, "reduite": 109.0, "aucune": 0.0}

# --- 1.4 AVR (C2 : prix courants du 04/12/2026 ; occasion = prix CONCLU estime = demande x 0,90) ---
AVR_NEUF = {  # classe -> gamme -> (modele, prix)
 5:  {"eco": ("Denon AVC-S670H", 499), "med": ("Denon AVR-X1800H", 649), "amb": ("Denon AVC-X4800H", 2049)},
 7:  {"eco": ("Denon AVR-X1800H", 649), "med": ("Denon AVR-X2900H", 990), "amb": ("Denon AVC-X4800H", 2049)},
 9:  {"eco": ("Onkyo TX-NR7100 (Dirac inclus)", 990), "med": ("Onkyo TX-RZ30 (Dirac inclus)", 1390), "amb": ("Denon AVC-X4800H", 2049)},
 11: {"eco": ("Denon AVC-X3900H + ampli stereo 149", 1499 + 149), "med": ("Denon AVC-X4800H + ampli stereo 149", 2049 + 149),
      "amb": ("Denon AVC-X6800H (rupture au 04/12/2026)", 3700)},
}
OCC = 0.90  # prix conclu = prix demande x 0,90 (C2 : -5 a -15 %, EST)
AVR_OCC = {
 5:  {"eco": ("X1500H occ.", 230*OCC), "med": ("X2700H occ.", 475*OCC), "amb": ("AVC-X4700H occ.", 1150*OCC)},
 7:  {"eco": ("X2700H occ.", 400*OCC), "med": ("X2700H occ.", 475*OCC), "amb": ("AVC-X4700H occ.", 1150*OCC)},
 9:  {"eco": ("AVC-X3700H occ.", 640), "med": ("AVR-X4500H occ.", 660), "amb": ("AVC-X4700H occ.", 1150*OCC)},
 11: {"eco": ("AVC-X3700H occ. + ampli stereo occ. 60", 640 + 60), "med": ("AVR-X4500H occ. + ampli stereo neuf 149", 660 + 149),
      "amb": ("AVC-X6700H occ.", 1900*OCC)},
}
def classe_avr(cfg):
    n = n_canaux(cfg)
    return 5 if n <= 5 else 7 if n <= 7 else 9 if n <= 9 else 11
PROMO_AVR = 0.15  # Black Friday (C2 : -12 a -21 %)
DIRAC = {"corr": 319.0, "corr_bc": 628.95}  # Hifiklubben, Videosell (C2)
RESALE_NEUF, RESALE_OCC = 0.65, 0.85          # valeur de revente d'un AVR remplace (EST ; R7 : -20 a -40 %)

# --- 1.5 Branche A (decodeur du commerce a pre-sorties + DSP/amplis DIY) ---------
def decodeur_A(cfg, g):
    n = n_canaux(cfg)
    if g == "eco":   # occasion, prix conclus (C2) ; X3300W/X3400H limites a 7 canaux
        return ("Denon X3400H/X3300W occ. (processeur 7 canaux)", 360.0) if n <= 7 else ("Denon AVC-X3700H occ. (mode Pre Amplifier, 11.2)", 640.0)
    if g == "med":   # Flex HT+ : 8 sorties (7.2 : 2e caisson en Y, meme signal) ; au-dela Tonewinner AT-200 13 canaux
        return ("miniDSP Flex HT+ (8 sorties)", 1099.0) if (n + 1) <= 8 else ("Tonewinner AT-200 (7.2.4, HDMI 2.0)", 1190.0)
    return ("Denon AVC-X3900H neuf en processeur (11.4)", 1499.0)
E = dict(  # electronique DIY de A (S1 v1, R8)
    jab5=69.90, jab6=124.90, icp5=24.75, ab34181=69.90, tpa3255_2ch=49.90,
    lrs36=49.90, lrs48=39.90, embase=12.0, tempo=12.90, nc252=259.95, cdsp=594.15)
A_ALIM_SANS230 = {"eco": 50.0, "med": 150.0, "amb": 0.0}   # C5 par.3.2 : +47-52 / +103-193 EUR (5.1), EST au-dela
# Niveau reference : ampli externe DIY n canaux (3 x Wondom AAM8 89 EUR pour 5 canaux, C4 par.5.3)
def ampli_ext(n): return math.ceil(n/2)*89.0 + math.ceil(n/4)*39.90 + 100.0

# --- 1.6 A-PC bureau en champ proche (C5 par.1.7) -------------------------------
BUREAU = {
 "sat":  {"eco": 14+5.65+4+2.95+4, "med": 37+6+6+5+8+5, "amb": 99+13+8+10+15+10},     # 30,6 / 67 / 155
 "sub":  {"eco": 59.95+0+40, "med": 92.90+39.90+55, "amb": 259.95+349.95+80},
 "elec": {"eco": 79+26.90+30+0+20, "med": 57.90+107.60+46.90+50+30, "amb": 169+499.60+39.90+12+100+60},
 "desc": {"eco": "5-7 x large bande Visaton FRS 8 M + caisson PCS10-4 + Wondom GAB8 + bloc 24 V (sans 230 V)",
          "med": "large bande Dayton ND91-4 / RS75-4 + caisson DCS205-4 reflex + UCM-D2A + 4 x AA-AB32178",
          "amb": "Markaudio Alpair 5 + RSS265HF-4 / FA251 + UMC1820 + 4 x 3E Audio TPA3255 (230 V)"},
}

# --- 1.7 Hauteurs (D2, C3) -----------------------------------------------------
H_ENCASTRE_HP = {"eco": ("Visaton DL 18/2 T", 58.0), "med": ("Dayton ME620C", 98.0), "amb": ("Q Acoustics Qi65CP", 199.0)}
H_ENC_POSE = dict(backbox=18.0, gaine=5.90, plaque=6.45, reprise=7.5)
H_FRNC_10M = {"eco": 21.5, "med": 21.5, "amb": 31.0}
H_OUTIL_ENC = 35.0          # scie a guichet, detecteur (C3 : 10-60, EST)
GOULOTTE_10M = 35.0         # C3 (longueur de barre non relevee, EST)
UP_COMMERCE = {"eco": 124.5, "med": 195.0, "amb": 345.0}   # Eltax Atmos Neo, Klipsch R-40SA, RP-500SA II (par piece)

# --- 1.8 Niveau reference 105 dB crete / LFE 115 dB (D5, C4 par.5) --------------
REF_SAT = {  # ajout par enceinte : HP, panneau m2, filtre, colle (2e boomer) - EST
 "eco": dict(F=(33.45, 0.25, 20, 4), S=(33.45, 0.25, 20, 4), H=(20, 0.10, 10, 2)),
 "med": dict(F=(72.95, 0.25, 30, 5), S=(72.95, 0.25, 30, 5), H=(30, 0.10, 15, 3)),
 "amb": dict(F=(0, 0, 0, 0), S=(0, 0, 0, 0), H=(0, 0, 0, 0)),
}
REF_NSUB = {"eco": 3, "med": 2, "amb": 2}
REF_AVR_PREOUT = {"neuf": ("Denon AVC-X3900H (pre-sorties 11.4)", 1499.0), "occ": ("AVC-X3700H occ. (Pre Amplifier)", 640.0)}
REF_A_ALIM = 120.0

# --- 1.9 Hors UE (D11, C5 par.2) ---------------------------------------------------
HUE_PETITE_FOURNITURE = 0.40   # -40 % borniers, fiches (EST, C5 : -30 a -60 %)
HUE_MODULES = 0.30             # -30 % cartes ampli/DSP chinoises en A eco/med (C5 : -20 a -35 %)
HUE_FRAIS_CAT = 5.0            # 3 EUR de droit forfaitaire + 2 EUR de frais par categorie (douane.gouv.fr, C5)
HUE_NCAT = {"B": 3, "A": 5}

# --- 1.10 Commerce (R5 par.2.3 et 8.2, C1 par.6.1) ---------------------------------
COMMERCE = {  # col (paire), bib (paire), C (piece), S (paire), Sback (paire), H (paire), sub (piece), AVR de gamme
 "E1": dict(nom="Polk Monitor XT", g="eco", col=449, bib=239, C=150, S=180, Sb=180, H=200, sub=330),
 "E2": dict(nom="Klipsch Reference R", g="eco", col=990, bib=349, C=269, S=299, Sb=299, H=390, sub=299),
 "M1": dict(nom="KEF Q Meta", g="med", col=1598, bib=698, C=779, S=549, Sb=549, H=698, sub=749),
 "M2": dict(nom="Klipsch RP II", g="med", col=1490, bib=690, C=490, S=690, Sb=690, H=690, sub=590),
 "H2": dict(nom="Focal Aria Evo X", g="amb", col=3399, bib=1490, C=799, S=1490, Sb=1190, H=438, sub=999),
 "H1": dict(nom="KEF R Meta", g="amb", col=5249, bib=2390, C=1890, S=2390, Sb=2390, H=1690, sub=1499),
}
COMMERCE_ACC = 0.05           # cables, supports (R5 : 3-8 %, EST)
COMMERCE_OCC_ENC = 0.60       # enceintes du commerce d'occasion = 60 % du neuf (EST non sourcee)

# =============================================================================
# 2. MOTEUR DE CALCUL
# =============================================================================
POSTES = ["HP", "filtres", "plaques_caisson", "bois", "amortissant", "colle_vis_cablage_int", "borniers",
          "finitions", "grilles", "supports", "pose_hauteurs", "cable_HP", "cable_caisson", "atelier",
          "essais_conception", "aleas_5pc", "port", "mesure"]

def default_opts(**kw):
    o = dict(fmt="bib", conc="propre", hauteur="applique", finition=None, bois=None, sat_g=None, sub_g=None,
             mixte=False, niveau="salon", avr_g=None, promo=False, hors_ue=False, mesure="complete",
             dirac=None, plaque_diy=False, centrale="3v", cable_frnc=False, n_sub=None, sans230=False,
             sub_v1=False)
    o.update(kw); return o

def archetype(role, fmt, ga, conc):
    key = (role, fmt if role == "F" else "-", ga)
    return (PUBLIEE if conc == "publiee" else PROPRE)[key]

def speaker_cost(role, g, ga, o, branch):
    """Cout d'une enceinte satellite. g = gamme du systeme (taux, accessoires), ga = gamme de l'archetype."""
    if role == "C" and o["centrale"] == "mtm":
        a = MTM[ga]
    else:
        a = archetype(role, o["fmt"], ga, o["conc"])
    d = dict.fromkeys(POSTES, 0.0)
    kit = a.get("kit")
    hp, filtre, panel = a["hp"], a["filtre"], a["panel"]
    colle_add = 0.0
    if o["niveau"] == "reference" and role in ("F", "S", "H"):
        if not (role == "F" and o["fmt"] == "col"):          # la colonne a deja 2 boomers
            dh, dp, df, dc = REF_SAT[ga][role]; hp += dh; panel += dp; filtre += df; colle_add = dc
    d["HP"] = hp
    passive_filter = (branch == "B") or role == "H"
    if not passive_filter:
        filtre = 0.0          # branche A : filtrage par DSP, pas de filtre passif sur F, C, S
    d["filtres"] = filtre
    wood = BOIS_OPT[o["bois"]] if o["bois"] else BOIS[g]
    d["bois"] = panel * wood
    fin = o["finition"] or FIN_BASE[g]
    d["finitions"] = a["ext"] * FINITION[fin]
    sat = "H" if role == "H" else "sat"
    if kit in ("LS",):
        d["amortissant"] = 0.0; d["colle_vis_cablage_int"] = 3.0 + colle_add; d["borniers"] = 0.0
    elif kit == "TG":
        d["amortissant"] = 0.0; d["colle_vis_cablage_int"] = 3.0 + colle_add; d["borniers"] = BORNIER[sat][g]
    else:
        d["amortissant"] = AMORT[role][g]; d["colle_vis_cablage_int"] = COLLE[role][g] + a.get("extra", 0) + colle_add
        d["borniers"] = BORNIER[sat][g]
    d["grilles"] = GRILLE[sat][g]
    skey = ("F" + o["fmt"]) if role == "F" else role
    d["supports"] = SUPPORT[skey][g]
    voies = a["voies"]
    if branch == "A" and role != "H":
        d["borniers"] *= 1.5
    lg = LONG[role]
    mult = voies if (branch == "A" and role != "H") else 1
    cm = CABLE_M["amb"] if o["cable_frnc"] else CABLE_M[g]
    d["cable_HP"] = lg * cm * mult + FICHE[g]
    return d, voies

def height_cost(g, o, branch):
    """Cout complet d'une enceinte de hauteur selon le mode de pose (D2)."""
    t = o["hauteur"]
    ga = o["sat_g"] or ("eco" if o["mixte"] else g)
    if t in ("applique", "applique_goulotte", "murale", "upfiring_diy"):
        oo = dict(o)
        if t == "upfiring_diy":
            oo["conc"] = "propre"
        d, v = speaker_cost("H", g, ga, oo, branch)
        if t == "applique_goulotte":
            d["pose_hauteurs"] += GOULOTTE_10M
        if t == "murale":
            d["supports"] = 1.0 if g == "eco" else 30.0
            d["cable_HP"] = 8 * (CABLE_M["amb"] if o["cable_frnc"] else CABLE_M[g]) + FICHE[g]
        if t == "upfiring_diy":   # module 2-5 L incline, filtre pic 7 kHz / creux 12 kHz (C3) ; pose sur la frontale
            d["HP"] = 41.95; d["bois"] = 0.22 * 23.5
            d["filtres"] = 27.5 if branch == "B" else 0.0
            d["amortissant"] = 0; d["colle_vis_cablage_int"] = 4.0; d["borniers"] = 0
            d["finitions"] = 0.20 * FINITION[o["finition"] or FIN_BASE[g]]
            d["grilles"] = 0; d["supports"] = 0
        return d, v
    d = dict.fromkeys(POSTES, 0.0)
    cm = CABLE_M["amb"] if o["cable_frnc"] else CABLE_M[g]
    if t == "encastre":
        d["HP"] = H_ENCASTRE_HP[ga][1]
        d["pose_hauteurs"] = H_ENC_POSE["backbox"] + H_ENC_POSE["gaine"] + H_ENC_POSE["plaque"] + H_ENC_POSE["reprise"]
        d["cable_HP"] = H_FRNC_10M[g]
    elif t == "upfiring_commerce":
        d["HP"] = UP_COMMERCE[ga]
        d["cable_HP"] = 10 * cm + FICHE[g]
    else:
        raise ValueError(t)
    return d, 1

def sub_cost(g, o, ref_amb=False):
    sg = o["sub_g"] or g
    s = SUB_REF_AMB if ref_amb else (SUB_V1[sg] if o["sub_v1"] else SUB[sg])
    d = dict.fromkeys(POSTES, 0.0)
    d["HP"] = s["hp"]
    d["plaques_caisson"] = 150.0 if (o["plaque_diy"] and sg == "med") else s["plaque"]
    d["bois"] = s["panel"] * (BOIS[g] if o["sub_v1"] else BOIS_SUB)
    d["finitions"] = s["ext"] * FINITION[o["finition"] or FIN_BASE[g]]
    d["amortissant"] = AMORT["SUB"][g]; d["colle_vis_cablage_int"] = COLLE["SUB"][g] + s["event"]
    d["grilles"] = GRILLE["SUB"][g]; d["supports"] = SUPPORT["SUB"][g]
    d["cable_caisson"] = CABLE_SUB[g]
    return d

def add(a, b, k=1.0):
    for p in POSTES: a[p] += b[p] * k

def electronics_A(cfg, g, voies, nH, o):
    """voies : liste du nombre de voies des enceintes F, C, S (actives)."""
    det = OrderedDict()
    if g in ("eco", "med"):
        n2 = sum(1 for v in voies if v == 2); n3 = sum(1 for v in voies if v >= 3)
        cards = math.ceil(n2 / 2) + n3
        card = E["jab5"] if g == "eco" else E["jab6"]
        det["cartes DSP+ampli (%d)" % cards] = cards * card
        det["programmateur ICP5"] = E["icp5"]
        hcards = 0
        if nH:
            if g == "eco": det["ampli hauteurs AA-AB34181"] = E["ab34181"]; hcards = 1
            else: hcards = math.ceil(nH / 2); det["ampli hauteurs TPA3255 x%d" % hcards] = hcards * E["tpa3255_2ch"]
        allc = cards + hcards
        per = 3 if g == "eco" else 2
        nal = math.ceil(allc / per)
        alim = (E["lrs36"] if g == "eco" else E["lrs48"])
        if o["sans230"]:
            det["alimentations (blocs externes, sans 230 V)"] = nal * (alim + E["embase"]) + A_ALIM_SANS230[g]
        else:
            det["alimentations Mean Well + embases"] = nal * (alim + E["embase"])
        det["temporisations"] = cards * E["tempo"]
        det["boitier"] = (30 + 10 * allc) if g == "eco" else (60 + 15 * allc)
        det["interconnexions"] = 40.0 if g == "eco" else 60.0
        if o["hors_ue"]:
            k = det["cartes DSP+ampli (%d)" % cards] + sum(v for kk, v in det.items() if kk.startswith("ampli hauteurs")) + det["temporisations"]
            det["remise hors UE (-30 % cartes)"] = -HUE_MODULES * k + HUE_FRAIS_CAT * HUE_NCAT["A"]
    else:
        ch = sum(voies) + nH
        mods = math.ceil(ch / 2)
        ndsp = math.ceil(sum(voies) / 12)
        det["Hypex NC252MP x%d" % mods] = mods * E["nc252"]
        det["miniDSP C-DSP 8x12 V2 x%d" % ndsp] = ndsp * E["cdsp"]
        det["boitiers"] = 150 * ndsp + 20 * mods
        det["interconnexions symetriques"] = 100.0
    if o["niveau"] == "reference":
        det["alimentations renforcees (reference)"] = REF_A_ALIM
    return sum(det.values()), det

def compute(cfg, g, variante, **kw):
    o = default_opts(**kw)
    c = CONFIGS[cfg]
    branch = "A" if variante == "A" else "B"
    d = dict.fromkeys(POSTES, 0.0)
    n_enc = 0; voies = []; designs = set()
    sat_g = o["sat_g"] or g
    sec_g = "eco" if o["mixte"] else sat_g
    roles = [("F", 2, sat_g), ("C", 1, sat_g), ("S", c["nS"], sec_g)]
    for role, n, ga in roles:
        sd, v = speaker_cost(role, g, ga, o, branch)
        add(d, sd, n); n_enc += n; voies += [v] * n; designs.add(role)
    nH = c["nH"]
    if nH:
        hd, _ = height_cost(g, o, branch); add(d, hd, nH); n_enc += nH
        if o["hauteur"] in ("applique", "applique_goulotte", "murale", "upfiring_diy"): designs.add("H")
        if o["hauteur"] == "encastre": d["pose_hauteurs"] += H_OUTIL_ENC
    nsub = o["n_sub"] or c["nSub"]
    ref_amb = False
    if o["niveau"] == "reference":
        nsub = max(nsub, REF_NSUB[g]); ref_amb = (o["sub_g"] or g) == "amb"
    add(d, sub_cost(g, o, ref_amb), nsub); n_enc += nsub
    fin = o["finition"] or FIN_BASE[g]
    d["atelier"] = ATELIER[g] + FIN_OUTIL[fin]
    # conception propre : composants d'essai par design passif (en A : seulement les hauteurs passives)
    if o["conc"] == "propre":
        nd = len(designs) if branch == "B" else (1 if "H" in designs else 0)
        d["essais_conception"] = ESSAI_DESIGN * nd
    if o["hors_ue"] and branch == "B":
        d["borniers"] *= (1 - HUE_PETITE_FOURNITURE)
        d["atelier"] += HUE_FRAIS_CAT * HUE_NCAT["B"]
    elec, edet = (0.0, {})
    if branch == "A":
        elec, edet = electronics_A(cfg, g, voies, nH if o["hauteur"] != "upfiring_commerce" else nH, o)
    base_aleas = sum(d[p] for p in POSTES if p not in ("aleas_5pc", "port", "mesure")) + elec
    d["aleas_5pc"] = ALEAS * base_aleas
    pf, pe = PORT[g]; d["port"] = pf + pe * n_enc
    d["mesure"] = MESURE[o["mesure"]]
    sous_total = sum(d[p] for p in POSTES)
    # AVR / decodeur
    avr_g = o["avr_g"] or g
    if variante in ("B_kit",):
        avr = ("", 0.0)
    elif variante == "A":
        avr = decodeur_A(cfg, avr_g)
    else:
        cl = classe_avr(cfg)
        tab = AVR_NEUF if variante == "B_neuf" else AVR_OCC
        avr = tab[cl][avr_g]
        if o["niveau"] == "reference":
            n = n_canaux(cfg)
            if avr_g == "amb":
                base_m, base_p = tab[cl][avr_g]   # meme AVR (pre-sorties 11.4 / 13.4) + ampli externe
                avr = (base_m + " + ampli externe DIY %d canaux" % n, base_p + ampli_ext(n))
            else:
                m, p = REF_AVR_PREOUT["neuf" if variante == "B_neuf" else "occ"]
                avr = (m + " + ampli externe DIY %d canaux" % n, p + ampli_ext(n))
        if o["promo"] and variante == "B_neuf":
            avr = (avr[0] + " (promotion -15 %)", avr[1] * (1 - PROMO_AVR))
    avr_p = avr[1]
    if o["dirac"] and variante != "B_kit":
        if not avr[0].startswith("Onkyo"):
            avr_p += DIRAC[o["dirac"]]
    total = sous_total + elec + avr_p
    # controles
    assert abs(sum(d[p] for p in POSTES) - sous_total) < TOL
    assert abs(d["aleas_5pc"] - ALEAS * base_aleas) < TOL
    assert abs(total - (sous_total + elec + avr_p)) < TOL
    assert all(v >= -TOL for k, v in d.items()), d
    return dict(postes=d, sous_total=sous_total, elec=elec, elec_det=edet, avr_modele=avr[0], avr=avr_p,
                total=total, n_enc=n_enc, nsub=nsub)

def bureau(cfg, g):
    nsat = 5 if cfg == "5.1" else 7
    mat = nsat * BUREAU["sat"][g] + BUREAU["sub"][g] + BUREAU["elec"][g]
    aleas = ALEAS * mat
    pf, pe = PORT[g]; port = pf + pe * (nsat + 1)
    mes = MESURE["reduite"]   # pas de filtre passif a concevoir (large bande) : UMIK-1 seul
    return dict(sat=nsat * BUREAU["sat"][g], sub=BUREAU["sub"][g], elec=BUREAU["elec"][g], mat=mat,
                aleas=aleas, port=port, mesure=mes, total=mat + aleas + port + mes)

# =============================================================================
# 3. CONTROLES DE COHERENCE AVEC LES SOURCES
# =============================================================================
# C5 : 5.1 bureau = 411 / 817 / 2 345 EUR hors micro, aleas et port
for g, ref in (("eco", 411), ("med", 817), ("amb", 2345)):
    b = bureau("5.1", g); assert abs(b["mat"] - ref) / ref < 0.01, (g, b["mat"])  # C5 arrondit chaque bloc
# C4 par.4.4 : couts unitaires des caissons (+/- 10 %)
o0 = default_opts()
for g, ref in (("eco", 376), ("med", 769), ("amb", 1193)):
    s = sum(sub_cost(g, o0).values()) - CABLE_SUB[g]
    assert abs(s - ref) / ref < 0.10, (g, s)
# R5 par.8.3 : enceintes du commerce en colonnes
def commerce_enc(code, cfg, fmt="col", nsub=None):
    L = COMMERCE[code]; c = CONFIGS[cfg]
    v = L[fmt] + L["C"] + L["S"] + (L["Sb"] if c["nS"] == 4 else 0) + L["H"] * c["nH"] / 2 + L["sub"] * (nsub or c["nSub"])
    return v
for code, cfg, ref in (("M1", "5.1", 3675), ("M2", "5.1", 3260), ("E2", "5.1", 1857), ("H2", "5.1", 6687),
                       ("H1", "5.1", 11028), ("M1", "7.2.4", 6369), ("M2", "7.2.4", 5920), ("H2", "7.2.4", 9752),
                       ("H1", "7.2.4", 18297), ("E2", "7.2.4", 3235)):
    assert abs(commerce_enc(code, cfg) - ref) < 0.5, (code, cfg)
# A : electronique 5.1 eco de S1 v1 retrouvee (3 x JAB5 ... = 435,05 EUR) avec des enceintes 2 voies
assert abs(electronics_A("5.1", "eco", [2, 2, 2, 2, 2], 0, default_opts())[0] - 435.05) < TOL
assert abs(electronics_A("5.1", "med", [2, 2, 2, 2, 2], 0, default_opts())[0] - 706.95) < TOL
assert abs(electronics_A("5.1", "amb", [3, 3, 3, 2, 2], 0, default_opts())[0] - 3547.95) < TOL

# =============================================================================
# 4. GRILLE PRINCIPALE -> S1v2-modele-couts.csv
# =============================================================================
rows = []
GRID = {}
for cfg in CONFIGS:
    for g in GAMMES:
        for var in ["B_kit", "B_neuf", "B_occ", "A"]:
            for fmt in ["bib", "col"]:
                for conc in (["propre", "publiee"] if var != "A" else ["propre"]):
                    r = compute(cfg, g, var, fmt=fmt, conc=conc)
                    GRID[(cfg, g, var, fmt, conc)] = r
                    row = OrderedDict(config=cfg, gamme=g, variante=var, format_frontales=fmt, conception=conc,
                                      hauteurs="applique" if CONFIGS[cfg]["nH"] else "-", niveau="salon (-10 dB)")
                    for p in POSTES: row[p] = round(r["postes"][p], 2)
                    row["sous_total_kit"] = round(r["sous_total"], 2)
                    row["electronique_DIY"] = round(r["elec"], 2)
                    row["AVR_decodeur"] = round(r["avr"], 2)
                    row["AVR_decodeur_modele"] = r["avr_modele"]
                    row["TOTAL"] = round(r["total"], 2)
                    rows.append(row)
        if cfg in ("5.1", "7.1"):
            b = bureau(cfg, g)
            row = OrderedDict(config=cfg, gamme=g, variante="A_PC_bureau", format_frontales="-", conception="propre",
                              hauteurs="-", niveau="bureau 0,6-1 m")
            for p in POSTES: row[p] = 0.0
            row["HP"] = round(b["sat"] + b["sub"], 2)   # satellites + caisson complets (C5)
            row["aleas_5pc"] = round(b["aleas"], 2); row["port"] = b["port"]; row["mesure"] = b["mesure"]
            st = b["sat"] + b["sub"] + b["aleas"] + b["port"] + b["mesure"]
            row["sous_total_kit"] = round(st, 2); row["electronique_DIY"] = round(b["elec"], 2)
            row["AVR_decodeur"] = 0.0; row["AVR_decodeur_modele"] = "PC (decodage logiciel, LPCM 7.1 max, pas d'Atmos)"
            row["TOTAL"] = round(b["total"], 2)
            assert abs(st + b["elec"] - b["total"]) < TOL
            GRID[(cfg, g, "A_PC_bureau", "-", "propre")] = dict(total=b["total"], sous_total=st, elec=b["elec"], avr=0)
            rows.append(row)
# controle CSV : somme des postes arrondis = sous-total a 0,15 EUR pres ; total = st + elec + avr
for r in rows:
    if r["variante"] != "A_PC_bureau":
        assert abs(sum(r[p] for p in POSTES) - r["sous_total_kit"]) < 0.15, r
    assert abs(r["sous_total_kit"] + r["electronique_DIY"] + r["AVR_decodeur"] - r["TOTAL"]) < 0.05, r
with open(os.path.join(OUT, "S1v2-modele-couts.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter=";"); w.writeheader(); w.writerows(rows)

def T(cfg, g, var="B_neuf", fmt="bib", conc="propre"): return GRID[(cfg, g, var, fmt, conc)]["total"]

# =============================================================================
# 5. LEVIERS (sensibilite, un parametre a la fois)
# =============================================================================
REFS = [("5.1.2", "med"), ("7.2.4", "med")]
LEVIERS = [  # (code, libelle, variante, kwargs)
 ("sat_amb", "Gamme des HP de tous les satellites -> ambitieux (archetypes)", "B_neuf", dict(sat_g="amb")),
 ("sat_eco", "Gamme des HP de tous les satellites -> economique", "B_neuf", dict(sat_g="eco")),
 ("ref", "Niveau reference 105 dB / LFE 115 dB au lieu du niveau salon (D5)", "B_neuf", dict(niveau="reference")),
 ("pub", "Conception publiee (kits Troels/Lautsprechershop) au lieu de propre (D7)", "B_neuf", dict(conc="publiee")),
 ("pub_col", "Conception publiee + frontales colonnes", "B_neuf", dict(conc="publiee", fmt="col")),
 ("col", "Frontales colonnes 2,5 voies au lieu de bibliotheques (D6)", "B_neuf", dict(fmt="col")),
 ("mixte", "Design mixte : LCR median, surround et hauteurs economiques (D8)", "B_neuf", dict(mixte=True)),
 ("avr_occ", "AVR d'occasion (prix conclus estimes) au lieu de neuf (D10)", "B_occ", dict()),
 ("avr_amb", "Gamme d'AVR -> ambitieuse", "B_neuf", dict(avr_g="amb")),
 ("avr_eco", "Gamme d'AVR -> economique", "B_neuf", dict(avr_g="eco")),
 ("promo", "AVR neuf en promotion de fin d'annee (-15 %)", "B_neuf", dict(promo=True)),
 ("dirac", "Dirac Live payant (correction 319 EUR ; +Bass Control 629 EUR si X3900H+) (D16)", "B_neuf", dict(dirac="auto")),
 ("A", "Branche A active (DSP + amplis DIY + decodeur) au lieu de B + AVR neuf", "A", dict()),
 ("sub_amb", "Gamme des caissons -> ambitieuse", "B_neuf", dict(sub_g="amb")),
 ("sub_eco", "Gamme des caissons -> economique", "B_neuf", dict(sub_g="eco")),
 ("sub_plus", "Un caisson de plus (D17)", "B_neuf", dict(n_sub="+1")),
 ("sub_moins", "Un caisson de moins", "B_neuf", dict(n_sub="-1")),
 ("h_enc", "Hauteurs encastrees au plafond (D2)", "B_neuf", dict(hauteur="encastre")),
 ("h_gou", "Hauteurs en applique + goulotte (D2)", "B_neuf", dict(hauteur="applique_goulotte")),
 ("h_mur", "Hauteurs murales hautes (D2)", "B_neuf", dict(hauteur="murale")),
 ("h_updiy", "Hauteurs up-firing DIY, non certifiables (D2)", "B_neuf", dict(hauteur="upfiring_diy")),
 ("h_upcom", "Hauteurs up-firing du commerce (D2)", "B_neuf", dict(hauteur="upfiring_commerce")),
 ("placage", "Finition placage chene au lieu du vinyle (D14)", "B_neuf", dict(finition="placage")),
 ("peinture", "Finition peinture au lieu du vinyle (D14)", "B_neuf", dict(finition="peinture")),
 ("bouleau", "Bois : contreplaque bouleau (negoce)", "B_neuf", dict(bois="bouleau")),
 ("mdf_plaque", "Bois : MDF en plaque entiere", "B_neuf", dict(bois="mdf_plaque")),
 ("hors_ue", "Sourcing hors UE pour la petite fourniture (D11)", "B_neuf", dict(hors_ue=True)),
 ("mes_red", "Mesure reduite (UMIK-1 seul, sans DATS ni LCR-metre) (D12)", "B_neuf", dict(mesure="reduite")),
 ("plaque_diy", "Plaques de caisson DIY (150 EUR au lieu de 250 EUR)", "B_neuf", dict(plaque_diy=True)),
 ("mtm", "Centrale MTM couchee (lobing non traite) au lieu de 3 voies (D4)", "B_neuf", dict(centrale="mtm")),
 ("frnc", "Cable HP encastrable FRNC partout", "B_neuf", dict(cable_frnc=True)),
]
def run_lever(cfg, g, var, kw):
    kw = dict(kw)
    if kw.get("n_sub") in ("+1", "-1"):
        kw["n_sub"] = CONFIGS[cfg]["nSub"] + (1 if kw["n_sub"] == "+1" else -1)
        if kw["n_sub"] == 0: return None
    if kw.get("dirac") == "auto":
        kw["dirac"] = "corr_bc" if classe_avr(cfg) == 11 else "corr"
    return compute(cfg, g, var, **kw)["total"]

lev_rows = []
LEV = {}
for cfg, g in REFS:
    base = T(cfg, g)
    for code, lib, var, kw in LEVIERS:
        v = run_lever(cfg, g, var, kw)
        if v is None: continue
        LEV[(cfg, code)] = (v - base, (v - base) / base)
        lev_rows.append(OrderedDict(bloc="levier", ref="%s %s B+AVR neuf bib propre" % (cfg, g), code=code, libelle=lib,
                                    base=round(base, 2), valeur=round(v, 2), delta_eur=round(v - base, 2),
                                    delta_pct=round(100 * (v - base) / base, 1)))
# leviers hors references : nombre de canaux
for g in GAMMES:
    b51 = T("5.1", g)
    for cfg in CONFIGS:
        v = T(cfg, g)
        lev_rows.append(OrderedDict(bloc="canaux", ref="5.1 %s B+AVR neuf" % g, code=cfg, libelle="structure %s" % cfg,
                                    base=round(b51, 2), valeur=round(v, 2), delta_eur=round(v - b51, 2),
                                    delta_pct=round(100 * (v - b51) / b51, 1)))
# traitement acoustique (option D18, hors totaux)
TRAITEMENT = {"minimal (6 panneaux)": 250.0, "standard (10 panneaux + 4 coins)": 815.0, "etendu (14 panneaux + 4 superchunks)": 1400.0}

# =============================================================================
# 6. SCENARIO OPTIMISE ET COMPARAISON AU COMMERCE A FORMAT EGAL
# =============================================================================
OPT = dict(mixte=True, bois="mdf_plaque", finition="peinture", plaque_diy=True)
def optimise(cfg, conc="propre", fmt="bib"):
    return compute(cfg, "med", "B_occ", conc=conc, fmt=fmt, **OPT)
def commerce_sys(code, cfg, fmt, avr):
    return commerce_enc(code, cfg, fmt) * (1 + COMMERCE_ACC) + avr

cmp_rows = []
for cfg in ["5.1", "7.1", "5.1.2", "5.1.4", "7.1.4", "7.2.4", "7.2"]:
    for g in GAMMES:
        for fmt in ["bib", "col"]:
            for conc in ["propre", "publiee"]:
                kit = GRID[(cfg, g, "B_kit", fmt, conc)]["total"]
                kit_hm = kit - MESURE["complete"]
                for code, L in COMMERCE.items():
                    if L["g"] != g: continue
                    ce = commerce_enc(code, cfg, fmt) * (1 + COMMERCE_ACC)
                    avr_n = AVR_NEUF[classe_avr(cfg)][g][1]; avr_o = AVR_OCC[classe_avr(cfg)][g][1]
                    cmp_rows.append(OrderedDict(
                        bloc="commerce", config=cfg, gamme=g, format_frontales=fmt, conception=conc, ligne=code + " " + L["nom"],
                        DIY_kit=round(kit, 2), DIY_kit_hors_mesure=round(kit_hm, 2), commerce_enceintes_5pc=round(ce, 2),
                        ecart_enceintes_pct=round(100 * (kit - ce) / ce, 1),
                        DIY_AVR_neuf=round(kit + avr_n, 2), commerce_AVR_neuf=round(ce + avr_n, 2),
                        ecart_systeme_neuf_pct=round(100 * (kit + avr_n - ce - avr_n) / (ce + avr_n), 1),
                        DIY_AVR_occ=round(kit + avr_o, 2), commerce_AVR_occ=round(ce + avr_o, 2),
                        ecart_systeme_occ_pct=round(100 * (kit - ce) / (ce + avr_o), 1),
                        commerce_tout_occasion=round(ce * COMMERCE_OCC_ENC + avr_o, 2),
                        ecart_vs_commerce_tout_occ_pct=round(100 * (kit + avr_o - (ce * COMMERCE_OCC_ENC + avr_o)) / (ce * COMMERCE_OCC_ENC + avr_o), 1)))
CMP = {(r["config"], r["gamme"], r["format_frontales"], r["conception"], r["ligne"][:2]): r for r in cmp_rows}

# scenario optimise : DIY (AVR occasion) face au commerce avec LE MEME AVR d'occasion
opt_rows = []
for cfg in ["5.1", "5.1.2", "7.2.4"]:
    for fmt in ["bib", "col"]:
        for conc in ["propre", "publiee"]:
            r = optimise(cfg, conc, fmt)
            avr_o = AVR_OCC[classe_avr(cfg)]["med"][1]; avr_n = AVR_NEUF[classe_avr(cfg)]["med"][1]
            ref_med = T(cfg, "med", "B_neuf", fmt, conc)
            for code in ("M1", "M2"):
                c_occ = commerce_sys(code, cfg, fmt, avr_o)
                c_neuf = commerce_sys(code, cfg, fmt, avr_n)
                opt_rows.append(OrderedDict(bloc="optimise", config=cfg, format_frontales=fmt, conception=conc, ligne=code,
                                            DIY_optimise=round(r["total"], 2), DIY_median_neuf=round(ref_med, 2),
                                            gain_vs_median_neuf_pct=round(100 * (r["total"] - ref_med) / ref_med, 1),
                                            commerce_meme_AVR_occ=round(c_occ, 2),
                                            ecart_regles_egales_pct=round(100 * (r["total"] - c_occ) / c_occ, 1),
                                            commerce_AVR_neuf=round(c_neuf, 2),
                                            ecart_asymetrique_v1_pct=round(100 * (r["total"] - c_neuf) / c_neuf, 1)))

# =============================================================================
# 7. CHEMIN D'EVOLUTION 5.1 -> 5.1.2 -> 7.2.4 (D15)
# =============================================================================
PATH_AVR = {  # strategie -> gamme -> liste (etape, modele, prix, neuf?)
 "au_plus_juste": {
   "eco": [("5.1", "Denon AVC-S670H", 499, True), ("5.1.2", "Denon AVR-X1800H", 649, True), ("7.2.4", "Denon AVC-X3900H + ampli stereo", 1648, True)],
   "med": [("5.1", "Denon AVR-X1800H", 649, True), ("7.2.4", "Denon AVC-X4800H + ampli stereo", 2198, True)],
   "amb": [("5.1", "Denon AVC-X4800H", 2049, True), ("7.2.4", "Denon AVC-X6800H", 3700, True)]},
 "7_canaux_puis_11": {
   "eco": [("5.1", "Denon AVR-X1800H", 649, True), ("7.2.4", "Denon AVC-X3900H + ampli stereo", 1648, True)],
   "med": [("5.1", "Denon AVR-X2900H", 990, True), ("7.2.4", "Denon AVC-X4800H + ampli stereo", 2198, True)],
   "amb": [("5.1", "Denon AVC-X4800H", 2049, True), ("7.2.4", "+ ampli stereo 2 canaux (X4800H traite 11.4)", 149, None)]},
 "11_canaux_d_emblee": {
   "eco": [("5.1", "Denon AVC-X3900H", 1499, True), ("7.2.4", "+ ampli stereo 2 canaux", 149, None)],
   "med": [("5.1", "Denon AVC-X4800H", 2049, True), ("7.2.4", "+ ampli stereo 2 canaux", 149, None)],
   "amb": [("5.1", "Denon AVC-X6800H", 3700, True)]},
 "11_canaux_occasion_d_emblee": {
   "eco": [("5.1", "AVC-X3700H occ.", 640, False), ("7.2.4", "+ ampli stereo occ.", 60, None)],
   "med": [("5.1", "AVR-X4500H occ.", 660, False), ("7.2.4", "+ ampli stereo neuf", 149, None)],
   "amb": [("5.1", "AVC-X6700H occ.", 1710, False)]},
}
evo_rows = []
EVO = {}
STEPS = ["5.1", "5.1.2", "7.2.4"]
for g in GAMMES:
    kits = {s: GRID[(s, g, "B_kit", "bib", "propre")]["total"] for s in STEPS}
    pf = PORT[g][0]
    enc_steps = {"5.1": kits["5.1"], "5.1.2": kits["5.1.2"] - kits["5.1"] + pf, "7.2.4": kits["7.2.4"] - kits["5.1.2"] + pf}
    for strat, tab in PATH_AVR.items():
        seq = tab[g]; held = None; cum = 0.0; detail = []
        for s in STEPS:
            spend = enc_steps[s]; resale = 0.0; avr_buy = 0.0; lab = ""
            for (st, m, p, neuf) in seq:
                if st != s: continue
                if neuf is not None and held is not None:
                    resale = held[1] * (RESALE_NEUF if held[2] else RESALE_OCC)
                    lab += "revente %s ; " % held[0]
                avr_buy += p; lab += "achat " + m
                if neuf is not None: held = (m, p, neuf)
            cum += spend + avr_buy - resale
            detail.append((s, spend, avr_buy, resale, cum, lab))
            evo_rows.append(OrderedDict(bloc="evolution", gamme=g, strategie=strat, etape=s, enceintes_etape=round(spend, 2),
                                        AVR_achete=round(avr_buy, 2), revente_AVR=round(resale, 2), cumul_net=round(cum, 2),
                                        detail=lab))
        EVO[(g, strat)] = detail
    EVO[(g, "direct")] = T("7.2.4", g)

with open(os.path.join(OUT, "S1v2-leviers-evolution-commerce.csv"), "w", newline="", encoding="utf-8") as f:
    for block in (lev_rows, cmp_rows, opt_rows, evo_rows):
        w = csv.DictWriter(f, fieldnames=list(block[0].keys()), delimiter=";"); w.writeheader(); w.writerows(block); f.write("\n")

# =============================================================================
# 8. SORTIE MARKDOWN (tableaux du rapport)
# =============================================================================
def e(x): return ("{:,.0f}".format(x)).replace(",", " ") + " €"
def pct(x): return ("{:+.0f} %".format(100 * x)).replace("-", "−")
def pr(*a): print(*a)

pr("## TABLEAUX GRILLE (bib, propre)")
for g in GAMMES:
    pr("\n### %s" % g)
    pr("| Config. | B kit seul | B + AVR neuf | B + AVR occasion | A actif | A-PC bureau |")
    pr("|---|---|---|---|---|---|")
    for cfg in CONFIGS:
        bu = e(GRID[(cfg, g, "A_PC_bureau", "-", "propre")]["total"]) if cfg in ("5.1", "7.1") else "n/a"
        pr("| %s | %s | %s | %s | %s | %s |" % (cfg, e(T(cfg, g, "B_kit")), e(T(cfg, g, "B_neuf")), e(T(cfg, g, "B_occ")), e(T(cfg, g, "A")), bu))
pr("\n## B kit seul : format x conception")
pr("| Config. | Gamme | bib propre | bib publiée | col propre | col publiée |")
pr("|---|---|---|---|---|---|")
for cfg in CONFIGS:
    for g in GAMMES:
        pr("| %s | %s | %s | %s | %s | %s |" % (cfg, g, e(T(cfg, g, "B_kit", "bib", "propre")), e(T(cfg, g, "B_kit", "bib", "publiee")),
                                             e(T(cfg, g, "B_kit", "col", "propre")), e(T(cfg, g, "B_kit", "col", "publiee"))))
pr("\n## Detail postes B + AVR neuf (bib propre)")
cases = [("5.1", "eco"), ("5.1", "med"), ("5.1", "amb"), ("7.2.4", "eco"), ("7.2.4", "med"), ("7.2.4", "amb")]
pr("| Poste | " + " | ".join("%s %s" % c for c in cases) + " |")
pr("|---" * (len(cases) + 1) + "|")
for p in POSTES:
    pr("| %s | " % p + " | ".join(e(GRID[(c[0], c[1], "B_neuf", "bib", "propre")]["postes"][p]) for c in cases) + " |")
pr("| sous-total kit | " + " | ".join(e(GRID[(c[0], c[1], "B_neuf", "bib", "propre")]["sous_total"]) for c in cases) + " |")
pr("| AVR | " + " | ".join(e(GRID[(c[0], c[1], "B_neuf", "bib", "propre")]["avr"]) for c in cases) + " |")
pr("| TOTAL | " + " | ".join(e(T(c[0], c[1])) for c in cases) + " |")

pr("\n## Unitaires (bib propre, B, taux de la gamme)")
for g in GAMMES:
    o = default_opts()
    out = []
    for role, fmt in (("F", "bib"), ("F", "col"), ("C", "-"), ("S", "-")):
        oo = default_opts(fmt=fmt if fmt != "-" else "bib")
        d, _ = speaker_cost(role, g, g, oo, "B"); out.append("%s%s %s" % (role, fmt if role == "F" else "", e(sum(d.values()) - d["cable_HP"])))
        d2, _ = speaker_cost(role, g, g, default_opts(fmt=fmt if fmt != "-" else "bib", conc="publiee"), "B")
        out.append("%s%s pub %s" % (role, fmt if role == "F" else "", e(sum(d2.values()) - d2["cable_HP"])))
    for t in ("applique", "encastre", "murale", "upfiring_diy", "upfiring_commerce"):
        d, _ = height_cost(g, default_opts(hauteur=t), "B"); out.append("H-%s %s" % (t, e(sum(d.values()))))
    s = sub_cost(g, o); out.append("SUB %s" % e(sum(s.values()) - s["cable_caisson"]))
    pr(g, " ; ".join(out))

pr("\n## AVR occasion : economie vs neuf (bib propre)")
eco_occ = []
for cfg in CONFIGS:
    for g in GAMMES:
        n, oc = T(cfg, g, "B_neuf"), T(cfg, g, "B_occ"); eco_occ.append((n - oc, (n - oc) / n, cfg, g))
pr("min", min(eco_occ), "max", max(eco_occ), "pct min", min(eco_occ, key=lambda x: x[1]), "pct max", max(eco_occ, key=lambda x: x[1]))
pr("\n## A - B neuf")
for cfg in CONFIGS:
    pr(cfg, " ; ".join("%s %s (%s)" % (g, e(T(cfg, g, "A") - T(cfg, g)), pct((T(cfg, g, "A") - T(cfg, g)) / T(cfg, g))) for g in GAMMES),
       " | vs B occ :", " ; ".join("%s %s" % (g, e(T(cfg, g, "A") - T(cfg, g, "B_occ"))) for g in GAMMES))
pr("\n## A electronique detail")
for cfg, g in (("5.1", "eco"), ("5.1", "med"), ("5.1", "amb"), ("7.2.4", "eco"), ("7.2.4", "med"), ("7.2.4", "amb")):
    r = GRID[(cfg, g, "A", "bib", "propre")]
    pr(cfg, g, e(r["elec"]), r["avr_modele"], e(r["avr"]), "kit", e(r["sous_total"]), "total", e(r["total"]))
pr("\n## Bureau")
for cfg in ("5.1", "7.1"):
    for g in GAMMES:
        b = bureau(cfg, g); pr(cfg, g, {k: round(v, 1) for k, v in b.items()})

pr("\n## LEVIERS (tornado)")
for cfg, g in REFS:
    base = T(cfg, g)
    pr("\n### Ref %s %s = %s" % (cfg, g, e(base)))
    items = sorted([(LEV[(cfg, c)], c, l) for c, l, _, _ in LEVIERS if (cfg, c) in LEV], key=lambda x: -abs(x[0][0]))
    for (de, dp), c, l in items:
        pr("| %s | %s | %s | %s |" % (c, l, e(de), pct(dp)))
pr("\n## Canaux")
for g in GAMMES:
    pr(g, " ; ".join("%s %s (%s)" % (cfg, e(T(cfg, g) - T("5.1", g)), pct((T(cfg, g) - T("5.1", g)) / T("5.1", g))) for cfg in CONFIGS))
    pr("  kit:", " ; ".join("%s %s" % (cfg, pct((T(cfg, g, "B_kit") - T("5.1", g, "B_kit")) / T("5.1", g, "B_kit"))) for cfg in CONFIGS))
pr("\n## Niveau reference par config (B neuf, bib propre) et A")
for cfg in ("5.1", "5.1.2", "7.2.4"):
    for g in GAMMES:
        b = T(cfg, g); r = compute(cfg, g, "B_neuf", niveau="reference")["total"]
        a = T(cfg, g, "A"); ra = compute(cfg, g, "A", niveau="reference")["total"]
        rc = compute(cfg, g, "B_neuf", niveau="reference", fmt="col")["total"]
        pr(cfg, g, "B", e(b), "->", e(r), pct((r - b) / b), "| col ref", e(rc), "| A", e(a), "->", e(ra), pct((ra - a) / a))
pr("\n## Hauteurs par 4 (7.1.4 med) et par 2 (5.1.2 med) : delta vs applique")
for t in ("applique_goulotte", "encastre", "murale", "upfiring_diy", "upfiring_commerce"):
    pr(t, " ; ".join("%s %s %s" % (cfg, g, e(compute(cfg, g, "B_neuf", hauteur=t)["total"] - T(cfg, g))) for cfg in ("5.1.2", "7.2.4") for g in GAMMES))
pr("\n## Finitions 7.2.4 med (peinture / vinyle / placage) et 5.1 med")
for cfg in ("5.1", "7.2.4"):
    for g in GAMMES:
        pr(cfg, g, " ; ".join("%s %s" % (f, e(compute(cfg, g, "B_kit", finition=f)["postes"]["finitions"])) for f in FINITION),
           " totals:", " ; ".join("%s %s" % (f, e(compute(cfg, g, "B_neuf", finition=f)["total"])) for f in FINITION))
pr("\n## Hors UE / A sans 230 V / A hors UE")
for cfg in ("5.1", "7.2.4"):
    for g in GAMMES:
        pr(cfg, g, "B hors UE", e(compute(cfg, g, "B_neuf", hors_ue=True)["total"] - T(cfg, g)),
           "| A hors UE", e(compute(cfg, g, "A", hors_ue=True)["total"] - T(cfg, g, "A")),
           "| A sans 230V", e(compute(cfg, g, "A", sans230=True)["total"] - T(cfg, g, "A")))
pr("\n## Correction de piece (Dirac) par config, med")
for cfg in CONFIGS:
    pr(cfg, AVR_NEUF[classe_avr(cfg)]["med"][0], e(run_lever(cfg, "med", "B_neuf", dict(dirac="auto")) - T(cfg, "med")))
pr("\n## COMMERCE (format egal)")
for cfg in ("5.1", "5.1.2", "7.1.4", "7.2.4"):
    for g in GAMMES:
        for fmt in ("bib", "col"):
            line = []
            for conc in ("propre", "publiee"):
                for code, L in COMMERCE.items():
                    if L["g"] != g: continue
                    r = CMP[(cfg, g, fmt, conc, code)]
                    line.append("%s/%s: DIY %s vs %s (%+.0f %%) sys neuf %+.0f %% occ %+.0f %% toutocc %+.0f %%" % (
                        conc[:3], code, e(r["DIY_kit"]), e(r["commerce_enceintes_5pc"]), r["ecart_enceintes_pct"],
                        r["ecart_systeme_neuf_pct"], r["ecart_systeme_occ_pct"], r["ecart_vs_commerce_tout_occ_pct"]))
            pr(cfg, g, fmt, " || ".join(line))
pr("\n## OPTIMISE")
for r in opt_rows:
    pr(dict(r))
pr("\n## EVOLUTION")
for g in GAMMES:
    pr("\n", g, "direct 7.2.4 neuf:", e(EVO[(g, "direct")]), " direct occ:", e(T("7.2.4", g, "B_occ")))
    for strat in PATH_AVR:
        pr("  ", strat, " | ".join("%s: enc %s AVR %s rev %s cum %s" % (s, e(sp), e(ab), e(rs), e(cu)) for s, sp, ab, rs, cu, _ in EVO[(g, strat)]))
pr("\n## v1 -> v2 (5.1 med B neuf) : effet caisson v1")
pr("v2", e(T("5.1", "med")), " caisson clos 18 mm v1:", e(compute("5.1", "med", "B_neuf", sub_v1=True)["total"]))

pr("\n## TABLE COMMERCE (enceintes seules ; commerce + 5 %)")
pr("| Config. | Gamme | Format | DIY propre | DIY publiée | Ligne 1 | Écart propre / publiée | Ligne 2 | Écart propre / publiée |")
pr("|---|---|---|---|---|---|---|---|---|")
for cfg in ("5.1", "5.1.2", "7.1.4", "7.2.4"):
    for g in GAMMES:
        for fmt in ("bib", "col"):
            codes = [c for c, L in COMMERCE.items() if L["g"] == g]
            cells = []
            for code in codes:
                a = CMP[(cfg, g, fmt, "propre", code)]; b = CMP[(cfg, g, fmt, "publiee", code)]
                cells.append("%s %s" % (code, e(a["commerce_enceintes_5pc"])))
                cells.append("%+.0f %% / %+.0f %%" % (a["ecart_enceintes_pct"], b["ecart_enceintes_pct"]))
            a0 = CMP[(cfg, g, fmt, "propre", codes[0])]; b0 = CMP[(cfg, g, fmt, "publiee", codes[0])]
            pr("| %s | %s | %s | %s | %s | %s |" % (cfg, g, fmt, e(a0["DIY_kit"]), e(b0["DIY_kit"]), " | ".join(cells)))
pr("\n## TORNADO texte")
for cfg, g in REFS:
    base = T(cfg, g)
    items = sorted([(LEV[(cfg, c)], c, l) for c, l, _, _ in LEVIERS if (cfg, c) in LEV], key=lambda x: -abs(x[0][0]))
    mx = max(abs(x[0][0]) for x in items)
    pr("\nRef %s %s = %s" % (cfg, g, e(base)))
    for (de, dp), c, l in items:
        n = int(round(20 * abs(de) / mx))
        bar = ("-" * n).rjust(20) + "|" if de < 0 else " " * 20 + "|" + "+" * n
        pr("%s %-10s %9s %6s" % (bar.ljust(41), c, e(de), pct(dp)))
pr("\nOK - toutes les assertions sont passees ; lignes grille :", len(rows))
