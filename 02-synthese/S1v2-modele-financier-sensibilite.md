# S1 v2 — Modèle financier et analyse de sensibilité (mise à jour après S2, C1-C5 et décisions D1-D20)

*Synthèse S1 v2 de l'étude de faisabilité « Système d'enceintes home-cinéma DIY ». Rédigée le 4 décembre 2026. Prix en euros TTC, marché France/UE, relevés du 04/12/2026 dans R5, R8 et les compléments C1 à C5. Toute valeur sans relevé est marquée **estimation**. Le modèle est le script reproductible `02-synthese/modele_couts_v2.py` : tous les prix et toutes les hypothèses sont en tête de fichier, et les totaux sont contrôlés par assertions. Il produit `S1v2-modele-couts.csv` (300 lignes : 7 configurations × 3 gammes × 4 variantes × 2 formats × 2 conceptions, plus 6 lignes A-PC bureau) et `S1v2-leviers-evolution-commerce.csv` (leviers, comparaison au commerce, scénario optimisé, chemin d'évolution). Le temps de fabrication n'est jamais valorisé (D19). Aucune des trois orientations finales n'est recommandée.*

---

## Résumé (≤ 10 lignes)

1. **Kit passif seul** (base : frontales bibliothèques, conception propre, mesure complète D12, niveau salon) : **1 636 € (5.1 éco) à 10 355 € (7.2.4 ambitieux)** ; en médian **2 862 € (5.1) → 4 893 € (7.2.4)**. C'est +17 à +52 % de plus que la v1, à cause des corrections : mesure complète, centrale 3 voies sans lobing (D4), caissons reflex en MDF 25 mm, composants d'essai et supports des hauteurs.
2. **Kit + AVR neuf** : 5.1 **2 135 / 3 511 / 7 933 €** (éco / médian / ambitieux) ; 7.2.4 **4 327 / 7 091 / 14 055 €**. Un **AVR d'occasion** (prix conclus estimés) fait économiser **222 € (5.1 médian, −6 %) à 1 990 € (7.1.4 ambitieux, −16 %)**. Le maximum relatif est de **−24 %** (7.1.4 éco).
3. **Branche A active** : de la parité à +22 % face à B + AVR neuf en 5.x (éco ≈ +1-2 %, médian +7 à +22 %, ambitieux +17 à +28 %). En 7.x.4, elle est moins chère en éco et en médian (−5 à −15 %), mais seulement parce que son décodeur est d'occasion (éco) ou chinois (médian). Face à B + AVR d'occasion, A coûte toujours plus cher, de **+320 à +3 566 €**.
4. **A-PC bureau en champ proche** (D13, 5.1 / 7.1, sans Atmos) : **570 / 1 002 / 2 630 €** en 5.1 et **639 / 1 147 / 2 961 €** en 7.1, micro compris.
5. **Paramètres dominants** : (i) **le nombre de canaux et la classe d'AVR qu'il impose** : du 5.1 au 7.2.4, **+2 192 à +6 122 € (+77 à +103 %)** ; (ii) **la gamme des HP des satellites** : +47 à +54 % vers l'ambitieux, −13 à −15 % vers l'éco ; (iii) **le niveau d'écoute (D5)** : la référence coûte **+57 % en 5.1.2 médian** et +14 % en 7.2.4 médian. Viennent ensuite le poste AVR (gamme, neuf ou occasion : −20 à +25 %) et la conception publiée (+13 %).
6. **Face au commerce à format égal** (gamme médiane, enceintes seules) : en **bibliothèques**, le DIY va de **−18 à +11 %** en conception propre et de **−3 à +29 %** en conception publiée, soit la parité ou un surcoût. En **colonnes**, il économise **8 à 28 %** (propre) et va de **−20 à +1 %** (publiée). En éco, le DIY est toujours plus cher que Polk XT (+33 à +94 %). En ambitieux, il est 16 à 40 % moins cher que KEF R Meta, mais plus cher que Focal Aria Evo X (+4 à +64 %).
7. **Scénario optimisé 7.2.4, avec le même AVR d'occasion des deux côtés** : **4 931 €**, soit −20 à −25 % face aux lignes M2 et M1 en bibliothèques. En colonnes, il ressort à **5 144 €** (−27 à −31 %). En 5.1, l'écart tombe à −2 / −12 %. Le « −50 % » de la v1 venait d'une comparaison asymétrique.
8. **Évolution 5.1 → 5.1.2 → 7.2.4 (D15), gamme médiane** : acheter un AVR 11 canaux neuf d'emblée revient à **7 141 €** cumulés, contre 7 369-7 488 € si l'on remplace l'AVR (revente estimée à 65 %). Avec un 11 canaux d'occasion dès le départ, le cumul tombe à **5 752 €**. L'achat direct d'un 7.2.4 neuf coûte 7 091 €.

---

## 1. Hypothèses du modèle

### 1.1 Cadre (décisions du porteur)

| Paramètre | Valeur retenue | Décision / source |
|---|---|---|
| Pièce | 25 m² (5,5 × 4,5 × 2,5 m), plafond en plaque de plâtre, écoute à ≈ 3 m | D1 ; R1 §8.2 |
| Écran et centrale | TV sur meuble ; **centrale horizontale basse, 3 voies à médium vertical** (pas de lobing) en base ; la MTM couchée est un levier | D4 ; C4 §3 |
| Niveau d'écoute | base **salon (−10 dB, 95 dB crête par canal)** ; coupure des satellites à 100-120 Hz (0 €) ; **référence (105 dB crête, LFE 115 dB)** chiffrée en levier | D5 ; C4 §5 |
| Format des frontales | **bibliothèques** et **colonnes** chiffrées toutes les deux (deux colonnes du CSV) | D6 ; C1 |
| Conception | **propre** (archétypes de HP) et **publiée** (kits Troels/Jantzen et Lautsprechershop de C1) chiffrées toutes les deux | D7 ; C1 |
| Gammes | uniforme par défaut ; **stratégie mixte** (LCR dans la gamme, surround et hauteurs éco) en levier | D8 |
| Hauteurs | base **applique** (support compris) ; encastré, murale haute, up-firing DIY et up-firing du commerce en levier | D2 ; C3 §1 |
| Finitions | base peinture (éco), vinyle (médian), placage (ambitieux) ; les trois testées | D14 ; C3 §2 |
| Occasion | AVR neuf et AVR d'occasion côte à côte ; **mêmes règles des deux côtés** dans la comparaison au commerce | D10 |
| Hors UE | variante chiffrée à part (petite fourniture, cartes électroniques) | D11 ; C5 §2 |
| Mesure | **équipement complet inclus partout** : UMIK-1 109 € + DATS V3 159,90 € + LCR-mètre 30 € (estimation) + pied 20 € (estimation) = **318,90 €** ; VituixCAD et REW gratuits | D12 ; Audiophonics (DATS V3, revérifié le 04/12/2026) |
| 230 V | alimentations Mean Well en boîtier admises en branche A (base) ; « sans 230 V » en levier | D9 ; C5 §3 |
| Correction de pièce | celle de l'AVR (Audyssey XT/XT32, Dirac inclus sur Onkyo) ; Dirac payant en levier | D16 ; C2 §7 |
| Caissons | pas de limite de volume : **reflex 150 L** en éco et en médian, clos 100 L en ambitieux | D17 ; C4 §4 |
| Traitement acoustique | option chiffrée à part, **hors totaux** | D18 ; C3 §3 |
| Temps | **non valorisé** ; heures citées à titre indicatif (§9) | D19 |

### 1.2 Composition des configurations

| Config. | F | C | S + arrières | H | Caissons | Canaux amplifiés | Classe d'AVR |
|---|---|---|---|---|---|---|---|
| 5.1 | 2 | 1 | 2 | 0 | 1 | 5 | 5 |
| 7.1 | 2 | 1 | 4 | 0 | 1 | 7 | 7 |
| 7.2 | 2 | 1 | 4 | 0 | 2 | 7 | 7 (2 sorties caisson, même signal sous le X3900H, C2 §3) |
| 5.1.2 | 2 | 1 | 2 | 2 | 1 | 7 | 7 |
| 5.1.4 | 2 | 1 | 2 | 4 | 1 | 9 | 9 |
| 7.1.4 | 2 | 1 | 4 | 4 | 1 | 11 | 11 (9 + ampli stéréo) |
| 7.2.4 | 2 | 1 | 4 | 4 | 2 | 11 | 11 |

### 1.3 Archétypes « conception propre »

| Rôle | Économique | Médian | Ambitieux |
|---|---|---|---|
| Frontale bibliothèque | SB16PFC25-4 + ND25FA-4, clos 15 L ; filtre 25 € | SB17NRXC35-8 + SB26STC, 15 L ; filtre 50 € | **nouveau** : Satori MW19P-8 + TW29DN-8, ≈ 20 L ; filtre 120 € |
| Frontale colonne | **nouveau** : 2,5 voies 50 L, 2 × SB16PFC25-8 + ND25FA-4 ; filtre 30 € (C1 §3.2) | 2,5 voies 50 L, 2 × SB17NRXC35-8 + SB26STC ; filtre 60 € (C1 §3.2) | 3 voies 90 L de la v1 (2 × Revelator 18W + MR13P + TW29DN) ; filtre 250 € |
| Centrale (D4) | **3 voies à médium vertical** : 2 × SB13PFCR25-8 + FSL-0512R01-08 + ND25FA-4 ; filtre 70 € (C4 §3.2) | 3 voies : 2 × SB15NRXC30-8 + RS52FN-8 + SB26STC ; filtre 125 € ; **Zmin ≈ 3,15 Ω, limite** | 3 voies de la v1 (2 × MW16P-8 + MR13P + TW29DN) ; Zmin 3,4 Ω |
| Surround / arrière | SB13PFC25-4 + ND25FA-4, 7 L | SB15NRXC30-8 + SB26STC, 9 L | MW16P-8 + TW29DN-8, 10 L |
| Hauteur (applique) | CX120-8, 5 L (coupure ≥ 150 Hz) | SB16PFC25-4-COAX | Seas L12RE/XFC |
| Caisson | **PCS12-4 reflex 150 L**, SPA100-D (≈ 108 dB à 25 Hz au canapé, C4) | **RSS315HF-4 reflex 150 L**, SAM-300D 249,95 € (≈ 110 dB) | UMII15-22 clos 100 L, Hypex FA501 (≈ 106 dB) |

Conceptions publiées retenues (C1 ; kits Lautsprechershop répartis 40 % HP / 60 % filtre et accessoires, **estimation**) :
- éco : Mini-Monitor Basic MK3 (bibliothèque), CT 304 (colonne 2,5 voies), Yamuna (centrale verticale, 81 dB), MiniSat Basic (surround), Visaton Nano Sat MK II (hauteur, contenu du pack **non vérifié**) ;
- médian : Troels SBA 61-MFC L2 (bibliothèque et surround), SBA 861 PFCR L2 (colonne 3 voies), Discovery Center L2 (centrale 3 voies), Cinema Basic R1 (hauteur) ;
- ambitieux : SBA MW19 L2 (bibliothèque et surround), SBA 761 (colonne), El Centro (centrale), Mirach (hauteur).

Les caissons restent les archétypes simulés par C4 dans les deux conceptions : un caisson à plaque d'ampli n'a pas de filtre passif à reproduire.

### 1.4 Prix unitaires des autres postes

| Poste | Économique | Médian | Ambitieux | Source |
|---|---|---|---|---|
| Panneau satellites (€/m² effectif) | MDF 18 mm en plaque entière 16,74 × 1,25 = **20,9** (prix à la pièce confirmé) | MDF prédécoupé 22,6 × 1,15 = **26,0** | contreplaqué **de feuillus** (et non de bouleau) 43,6 × 1,25 = **54,5** | C3 §4 |
| Panneau caissons | **MDF 25 mm** 29,5 × 1,25 = **36,9 €/m²** (toutes gammes) | idem | idem | C3 §4.1 |
| Finition (€/m² de **surface extérieure**) | peinture 14 | vinyle 15 | placage chêne 75 | C3 §2.2 (9-19 / 7-22 / 61-90) |
| Outillage de finition (une fois) | 11 € | 20 € | 33 € | C3 §2.1 |
| Support des hauteurs | 6 € (DIY + chevilles) | 33 € (Vogel's + chevilles) | 33 € | C3 §1.3 |
| Composants d'essai (conception propre) | 50 € par design passif (F, C, S, H) | idem | idem | C1 §7.1 (30-80 €, estimation) |
| Autres postes (amortissant, colle, borniers, grilles, supports, câble, port, atelier, aléas 5 %) | inchangés par rapport à la v1 | | | S1 §1.4 |

Les aléas (5 %) portent désormais sur tout le matériel DIY, **électronique DIY de la branche A comprise** (un module peut être détruit pendant les essais).

### 1.5 AVR et décodeurs (C2)

| Classe | AVR neuf éco / médian / ambitieux | AVR d'occasion (prix **conclus estimés** = demandé × 0,90) |
|---|---|---|
| 5 canaux | AVC-S670H 499 € / AVR-X1800H 649 € / AVC-X4800H 2 049 € | X1500H 207 € / X2700H 428 € / AVC-X4700H 1 035 € |
| 7 canaux | X1800H 649 € / AVR-X2900H 990 € / X4800H 2 049 € | X2700H 360 € / X2700H 428 € / X4700H 1 035 € |
| 9 canaux | Onkyo TX-NR7100 990 € / TX-RZ30 1 390 € (Dirac inclus) / X4800H 2 049 € | X3700H 640 € / X4500H 660 € / X4700H 1 035 € |
| 11 canaux | **X3900H 1 499 €** + ampli stéréo 149 € / X4800H 2 049 € + 149 € / **X6800H 3 700 €** (en rupture) | X3700H 640 € + ampli d'occasion 60 € / X4500H 660 € + 149 € / X6700H 1 710 € |

Le prix de référence du X1800H est **649 €** ; 549 € est un prix de Black Friday, testé en levier (−15 %). Les AVR de 2016-2018 n'ont ni eARC ni 4K120 (C2 §5.2). Les X2700H et X3700H de 2020 ont un défaut HDMI avec certaines sources 4K120 (adaptateur Denon SPK618).

**Branche A (décodeur du commerce à pré-sorties)** :
- éco : X3400H/X3300W d'occasion à 360 € pour 7 canaux au plus (5.1, 7.1, 7.2, 5.1.2) ; X3700H d'occasion à 640 € (mode « Pre Amplifier », 11.2) au-delà ;
- médian : miniDSP Flex HT+ 1 099 € (8 sorties ; en 7.2, le 2e caisson est branché en Y, avec le même signal) ; Tonewinner AT-200 1 190 € dès le 5.1.4 (HDMI 2.0, 4K60) ;
- ambitieux : X3900H neuf à 1 499 € utilisé comme processeur (pré-sorties 11.4).

L'électronique DIY reprend celle de la v1 (Wondom JAB5/JAB6, Hypex NC252MP + miniDSP C-DSP 8x12), recomptée pour une centrale 3 voies et pour les colonnes 2,5 voies (3 canaux par enceinte). En branche A, une conception publiée à filtre passif n'est pas réutilisable : A n'est chiffrée qu'en conception propre (filtres par DSP).

---

## 2. Coûts unitaires (enceinte finie, hors câble HP, port, mesure et essais)

| Rôle | Éco propre | Éco publiée | Médian propre | Médian publiée | Ambitieux propre | Ambitieux publiée |
|---|---|---|---|---|---|---|
| Frontale bibliothèque | 110 € | 169 € | 234 € | 332 € | 652 € | 812 € |
| Frontale colonne | 178 € | 302 € | 340 € | 323 € | 1 336 € | 1 018 € |
| Centrale (3 voies ou verticale) | 225 € | 331 € | 443 € | 614 € | 1 134 € | 1 749 € |
| Surround | 86 € | 142 € | 213 € | 324 € | 595 € | 812 € |
| Caisson (reflex 150 L / clos 100 L) | 386 € | = | 745 € | = | 1 196 € | = |

| Hauteur (pièce, pose et câble compris) | Éco | Médian | Ambitieux |
|---|---|---|---|
| Applique (base) | 87 € | 162 € | 427 € |
| Encastré (back-box, FRNC, gaine, plaque, reprise ; + 35 € d'outillage par projet) | 117 € (Visaton DL 18/2 T) | 157 € (Dayton ME620C) | 268 € (Q Acoustics Qi65CP) |
| Murale haute | 82 € | 155 € | 417 € |
| Up-firing DIY (non certifiable) | 86 € | 100 € | 130 € |
| Up-firing du commerce (Eltax, Klipsch R-40SA, RP-500SA II) | 129 € | 214 € | 381 € |

Recoupements : la bibliothèque médiane publiée (332 €) et la centrale Discovery Center (614 €) correspondent à C1 (312 € + 20 € de supports ; 617 €). Les caissons sont à moins de 10 % de C4 §4.4 (376 / 769 / 1 193 €), ce que vérifie une assertion du script. **C'est en centrale que l'écart entre archétype et conception publiée est le plus grand** : +171 € en médian, +615 € en ambitieux.

---

## 3. Coût total par configuration, variante et gamme

Base : frontales bibliothèques, conception propre, hauteurs en applique, niveau salon. Variantes : **B kit** = enceintes + caissons actifs + câbles + atelier + essais + aléas + port + mesure ; **B + AVR neuf / occasion** ; **A actif** = kit sans filtres passifs F/C/S + électronique DIY + décodeur du commerce ; **A-PC bureau** = système de bureau de C5 (n/a au-delà du 7.1 : pas de hauteurs en USB).

### 3.1 Gamme économique

| Config. | B kit seul | B + AVR neuf | B + AVR occasion | A actif | A-PC bureau |
|---|---|---|---|---|---|
| 5.1 | 1 636 € | 2 135 € | 1 843 € | 2 168 € | 570 € |
| 7.1 | 1 828 € | 2 477 € | 2 188 € | 2 508 € | 639 € |
| 7.2 | 2 251 € | 2 900 € | 2 611 € | 2 931 € | n/a |
| 5.1.2 | 1 876 € | 2 525 € | 2 236 € | 2 557 € | n/a |
| 5.1.4 | 2 064 € | 3 054 € | 2 704 € | 3 025 € | n/a |
| 7.1.4 | 2 255 € | 3 903 € | 2 955 € | 3 300 € | n/a |
| 7.2.4 | 2 679 € | 4 327 € | 3 379 € | 3 723 € | n/a |

### 3.2 Gamme médiane

| Config. | B kit seul | B + AVR neuf | B + AVR occasion | A actif | A-PC bureau |
|---|---|---|---|---|---|
| 5.1 | 2 862 € | 3 511 € | 3 289 € | 4 298 € | 1 002 € |
| 7.1 | 3 349 € | 4 339 € | 3 777 € | 4 883 € | 1 147 € |
| 7.2 | 4 154 € | 5 144 € | 4 582 € | 5 688 € | n/a |
| 5.1.2 | 3 257 € | 4 247 € | 3 685 € | 4 762 € | n/a |
| 5.1.4 | 3 601 € | 4 991 € | 4 261 € | 5 319 € | n/a |
| 7.1.4 | 4 088 € | 6 286 € | 4 897 € | 5 904 € | n/a |
| 7.2.4 | 4 893 € | 7 091 € | 5 702 € | 6 709 € | n/a |

### 3.3 Gamme ambitieuse

| Config. | B kit seul | B + AVR neuf | B + AVR occasion | A actif | A-PC bureau |
|---|---|---|---|---|---|
| 5.1 | 5 884 € | 7 933 € | 6 919 € | 9 287 € | 2 630 € |
| 7.1 | 7 208 € | 9 257 € | 8 243 € | 11 809 € | 2 961 € |
| 7.2 | 8 499 € | 10 548 € | 9 534 € | 13 100 € | n/a |
| 5.1.2 | 6 838 € | 8 887 € | 7 873 € | 10 536 € | n/a |
| 5.1.4 | 7 740 € | 9 789 € | 8 775 € | 11 731 € | n/a |
| 7.1.4 | 9 065 € | 12 765 € | 10 775 € | 14 253 € | n/a |
| 7.2.4 | 10 355 € | 14 055 € | 12 065 € | 15 544 € | n/a |

En ambitieux, le kit 5.1 v2 (5 884 €) est moins cher que celui de la v1 (7 189 €), parce que la base compte désormais des **bibliothèques** et non plus des colonnes 3 voies. Le 5.1 ambitieux en colonnes coûte 7 319 €.

### 3.4 Kit seul selon le format des frontales et la conception (D6 × D7)

| Config. | Gamme | Bib. propre | Bib. publiée | Col. propre | Col. publiée |
|---|---|---|---|---|---|
| 5.1 | éco | 1 636 € | 1 831 € | 1 777 € | 2 109 € |
| 5.1 | médian | 2 862 € | 3 323 € | 3 086 € | 3 304 € |
| 5.1 | ambitieux | 5 884 € | 7 163 € | 7 319 € | 7 595 € |
| 7.1 | éco / médian / ambitieux | 1 828 / 3 349 / 7 208 € | 2 140 / 4 043 / 8 944 € | 1 969 / 3 573 / 8 643 € | 2 419 / 4 023 / 9 376 € |
| 7.2 | éco / médian / ambitieux | 2 251 / 4 154 / 8 499 € | 2 564 / 4 848 / 10 234 € | 2 392 / 4 379 / 9 934 € | 2 842 / 4 829 / 10 666 € |
| 5.1.2 | éco / médian / ambitieux | 1 876 / 3 257 / 6 838 € | 2 058 / 3 796 / 8 454 € | 2 017 / 3 482 / 8 273 € | 2 336 / 3 777 / 8 886 € |
| 5.1.4 | éco / médian / ambitieux | 2 064 / 3 601 / 7 740 € | 2 286 / 4 269 / 9 746 € | 2 205 / 3 825 / 9 175 € | 2 564 / 4 250 / 10 177 € |
| 7.1.4 | éco / médian / ambitieux | 2 255 / 4 088 / 9 065 € | 2 596 / 4 989 / 11 526 € | 2 397 / 4 312 / 10 500 € | 2 874 / 4 970 / 11 958 € |
| 7.2.4 | éco / médian / ambitieux | 2 679 / 4 893 / 10 355 € | 3 019 / 5 794 / 12 816 € | 2 820 / 5 118 / 11 790 € | 3 297 / 5 775 / 13 248 € |

**Lecture** : la conception publiée ajoute **+4 à +27 % au kit** (+10 à +27 % en bibliothèques, +4 à +23 % en colonnes ; +6 à +16 % au système en médian, +13 % sur les deux références du §5), surtout par les filtres (kits Jantzen à 102-273 € par enceinte) et la centrale. En conception propre, les colonnes ajoutent **+5 à +9 %** en éco et en médian. En médian publié, la colonne Troels SBA 861 PFCR coûte même un peu moins cher que la bibliothèque SBA 61-MFC.

### 3.5 Détail poste par poste (B + AVR neuf, bibliothèques, conception propre)

| Poste | 5.1 éco | 5.1 médian | 5.1 amb. | 7.2.4 éco | 7.2.4 médian | 7.2.4 amb. |
|---|---|---|---|---|---|---|
| HP (satellites + caissons) | 358 € | 957 € | 2 434 € | 682 € | 1 692 € | 4 274 € |
| Filtres passifs | 144 € | 325 € | 730 € | 192 € | 485 € | 1 210 € |
| Plaques d'ampli caisson | 150 € | 250 € | 500 € | 300 € | 500 € | 1 000 € |
| Bois | 165 € | 187 € | 308 € | 308 € | 344 € | 545 € |
| Amortissant | 18 € | 40 € | 85 € | 34 € | 73 € | 150 € |
| Colle, vis, câblage interne, évents | 58 € | 70 € | 65 € | 106 € | 132 € | 132 € |
| Borniers | 15 € | 52 € | 105 € | 26 € | 85 € | 188 € |
| Finitions | 61 € | 66 € | 348 € | 115 € | 123 € | 632 € |
| Grilles | 0 € | 50 € | 120 € | 52 € | 136 € | 300 € |
| Supports (dont hauteurs) | 35 € | 84 € | 130 € | 81 € | 255 € | 342 € |
| Câble HP + fiches | 14 € | 65 € | 127 € | 37 € | 173 € | 336 € |
| Câbles caisson | 15 € | 20 € | 30 € | 30 € | 40 € | 60 € |
| Atelier + outillage de finition | 41 € | 70 € | 113 € | 41 € | 70 € | 113 € |
| Composants d'essai (conception propre) | 150 € | 150 € | 150 € | 200 € | 200 € | 200 € |
| Aléas 5 % | 61 € | 119 € | 262 € | 110 € | 215 € | 474 € |
| Port | 32 € | 37 € | 58 € | 46 € | 51 € | 79 € |
| Mesure complète (D12) | 319 € | 319 € | 319 € | 319 € | 319 € | 319 € |
| **Sous-total kit** | **1 636 €** | **2 862 €** | **5 884 €** | **2 679 €** | **4 893 €** | **10 355 €** |
| AVR neuf | 499 € | 649 € | 2 049 € | 1 648 € | 2 198 € | 3 700 € |
| **Total** | **2 135 €** | **3 511 €** | **7 933 €** | **4 327 €** | **7 091 €** | **14 055 €** |

Arrondis à l'euro ; les montants au centime sont dans le CSV. **Lecture** : l'AVR est le premier poste en éco, et en médian à partir du 5.1.4 (en 5.1, 7.1, 7.2 et 5.1.2 médian, le poste HP le dépasse). Sur les 14 configurations éco et médian du CSV (B + AVR neuf, bibliothèques, propre), il pèse 19-42 % du total (19-38 % sur les six colonnes ci-dessus). Les caissons (HP + plaque + coffret) pèsent 10-29 % selon leur nombre (15-21 % sur les six colonnes). La mesure complète représente 12-20 % d'un kit éco, 4-9 % d'un système médian et 2-4 % d'un système ambitieux.

### 3.6 Branche A : électronique et écart avec B

| Cas | Électronique DIY | Décodeur | Kit | Total | A − B neuf | A − B occasion |
|---|---|---|---|---|---|---|
| 5.1 éco | 435 € | X3400H/X3300W occ. 360 € | 1 373 € | 2 168 € | +33 € (+2 %) | +325 € |
| 5.1 médian | 707 € | Flex HT+ 1 099 € | 2 492 € | 4 298 € | +787 € (+22 %) | +1 009 € |
| 5.1 ambitieux | 2 524 € | X3900H 1 499 € | 5 264 € | 9 287 € | +1 354 € (+17 %) | +2 368 € |
| 7.2.4 éco | 670 € | X3700H occ. 640 € | 2 413 € | 3 723 € | −604 € (−14 %) | +344 € |
| 7.2.4 médian | 1 041 € | Tonewinner AT-200 1 190 € | 4 478 € | 6 709 € | −382 € (−5 %) | +1 007 € |
| 7.2.4 ambitieux | 4 388 € | X3900H 1 499 € | 9 657 € | 15 544 € | +1 489 € (+11 %) | +3 479 € |

Toutes configurations confondues, A − B neuf vaut de −15 % à +28 % ; A − B occasion, de **+320 € à +3 566 €**. L'actif ne fait pas économiser : il apporte la maîtrise du filtrage (pentes, retards, égalisation par voie, R3 §2.3). Le X3400H n'a pas de mode « tout en pré-sortie » confirmé dans le texte du manuel : il faut une photo de la face arrière avant achat (C2 §2). Variante sans 230 V (blocs externes) : **+52 € en éco et +158 € en médian** ; impossible en ambitieux (les NC252MP sont des modules secteur) ; 0 € au bureau (C5 §3.2).

### 3.7 A-PC bureau en champ proche (D13)

| Poste | Éco | Médian | Ambitieux |
|---|---|---|---|
| 5 satellites (7 en 7.1) | 5 × 31 € (large bande Visaton FRS 8 M) | 5 × 67 € (Dayton ND91-4 / RS75-4) | 5 × 155 € (Markaudio Alpair 5) |
| Caisson | 100 € (PCS10-4, canal du GAB8) | 188 € (DCS205-4 reflex + AA-AB31282) | 690 € (RSS265HF-4 + Hypex FA251) |
| Électronique | 156 € (Wondom GAB8 + bloc 24 V, **sans 230 V**) | 292 € (UCM-D2A + 4 × AA-AB32178 + bloc 24 V) | 881 € (UMC1820 + 4 × 3E Audio TPA3255 + LRS-350-48) |
| Aléas, port, UMIK-1 seul (pas de filtre passif à concevoir) | 161 € | 187 € | 284 € |
| **Total 5.1 / 7.1** | **570 € / 639 €** | **1 002 € / 1 147 €** | **2 630 € / 2 961 €** |

Limites : satellites coupés à 120-150 Hz (excursion) ; bass management dans Equalizer APO, dont la syntaxe a été vérifiée mais **pas testée** avec le GAB8 ; **pas d'Atmos** en USB ou en analogique (7.1 PCM au plus). L'Atmos sur PC demande une sortie HDMI vers un AVR ou un processeur Atmos, ce qui ramène à la branche B (ou au Flex HT+, qui accepte 8 canaux en USB). Le ventilateur du GAB8 et la mention « derniers articles » sont à vérifier (C5 §1.5).

---

## 4. Coût marginal des canaux et des hauteurs

### 4.1 Effet de la structure (B + AVR neuf, écart avec le 5.1 de même gamme)

| Config. | Éco | Médian | Ambitieux |
|---|---|---|---|
| 5.1 | 2 135 € (réf.) | 3 511 € (réf.) | 7 933 € (réf.) |
| 7.1 | +342 € (+16 %) | +828 € (+24 %) | +1 325 € (+17 %) |
| 7.2 | +765 € (+36 %) | +1 634 € (+47 %) | +2 615 € (+33 %) |
| 5.1.2 | +390 € (+18 %) | +737 € (+21 %) | +954 € (+12 %) |
| 5.1.4 | +919 € (+43 %) | +1 480 € (+42 %) | +1 856 € (+23 %) |
| 7.1.4 | +1 769 € (+83 %) | +2 775 € (+79 %) | +4 832 € (+61 %) |
| 7.2.4 | +2 192 € (+103 %) | +3 581 € (+102 %) | +6 122 € (+77 %) |

En kit seul, le 7.2.4 coûte +64 % (éco), +71 % (médian) et +76 % (ambitieux) de plus que le 5.1. L'AVR amplifie l'effet du nombre de canaux en éco et en médian. Le saut à 11 canaux d'AVR vaut **+999 € en éco (649 → 1 648 €), +1 208 € en médian et +1 651 € en ambitieux** (2 049 → 3 700 €).

### 4.2 Mode de pose des hauteurs (D2) : écart avec l'applique, B + AVR neuf

| Mode | 5.1.2 éco | 5.1.2 médian | 5.1.2 amb. | 7.2.4 éco | 7.2.4 médian | 7.2.4 amb. |
|---|---|---|---|---|---|---|
| Applique + goulotte | +74 € | +74 € | +74 € | +147 € | +147 € | +147 € |
| Encastré (outillage compris) | +47 € | −25 € | −349 € | +110 € | −33 € | −682 € |
| Murale haute | −12 € | −13 € | −19 € | −24 € | −27 € | −39 € |
| Up-firing DIY (non certifiable) | −4 € | −129 € | −624 € | −8 € | −258 € | −1 248 € |
| Up-firing du commerce | +34 € | +57 € | −148 € | +120 € | +166 € | −244 € |

À gamme égale, le mode de pose fait varier le total de **moins de 4 %** en éco et en médian. En ambitieux, les écarts négatifs viennent du remplacement d'un coaxial Seas DIY (427 € posé) par un HP du commerce moins cher : ce n'est plus le même niveau de qualité. L'encastré suppose un plafond en plaque de plâtre et des travaux (impossible en location ou sous un plafond béton). Précâbler 4 points dès un 5.1.2 coûte ≈ 68 € (C3 §1.2).

---

## 5. Analyse de sensibilité

### 5.1 Méthode

Un paramètre varie à la fois, autour de deux références en gamme médiane, branche B + AVR neuf, bibliothèques, conception propre, hauteurs en applique, niveau salon :
- **Réf. 1 : 5.1.2 médian = 4 247 €** ;
- **Réf. 2 : 7.2.4 médian = 7 091 €**.

Chaque variante est recalculée par le modèle complet, pas par addition. Les leviers ne sont donc pas strictement additifs.

### 5.2 Tableau des leviers, classés par amplitude maximale (€ et %)

| Rang | Levier (décision) | Réf. 1 : 5.1.2 (4 247 €) | Réf. 2 : 7.2.4 (7 091 €) |
|---|---|---|---|
| 1 | **Gamme des HP de tous les satellites → ambitieux** | +2 303 € (+54 %) | **+3 332 € (+47 %)** |
| 2 | **Niveau référence 105 dB / LFE 115 dB (D5)** | **+2 437 € (+57 %)** | +988 € (+14 %) |
| 3 | **Gamme de l'AVR → ambitieux** | +1 059 € (+25 %) | +1 502 € (+21 %) |
| 4 | **AVR d'occasion au lieu de neuf (D10)** | −562 € (−13 %) | −1 389 € (−20 %) |
| 5 | Gamme des HP des satellites → économique | −631 € (−15 %) | −888 € (−13 %) |
| 6 | **Conception publiée au lieu de propre (D7)** | +539 € (+13 %) | +901 € (+13 %) |
| 7 | Conception publiée + colonnes | +520 € (+12 %) | +882 € (+12 %) |
| 8 | Un caisson de plus / de moins | +805 € (+19 %) | ±805 € (±11 %) |
| 9 | Gamme des caissons → éco / → ambitieux | −350 / +311 € (−8 / +7 %) | −699 / +621 € (−10 / +9 %) |
| 10 | Dirac Live payant (D16) : correction 319 € ; + Bass Control 629 € en 11 canaux | +319 € (+8 %) | +629 € (+9 %) |
| 11 | Branche A au lieu de B + AVR neuf | +514 € (+12 %) | −382 € (−5 %) |
| 12 | Gamme de l'AVR → économique | −341 € (−8 %) | −550 € (−8 %) |
| 13 | Finition placage au lieu de vinyle (D14) | +328 € (+8 %) | +532 € (+8 %) |
| 14 | Design mixte : LCR médian, surround et hauteurs éco (D8) | −257 € (−6 %) | −514 € (−7 %) |
| 15 | AVR en promotion de fin d'année (−15 %) | −148 € (−3 %) | −330 € (−5 %) |
| 16 | Bois : contreplaqué bouleau de négoce (estimation) | +215 € (+5 %) | +301 € (+4 %) |
| 17 | Hauteurs up-firing DIY (D2) | −129 € (−3 %) | −258 € (−4 %) |
| 18 | Frontales colonnes au lieu de bibliothèques (D6) | +224 € (+5 %) | +224 € (+3 %) |
| 19 | Mesure réduite : UMIK-1 seul (D12) | −210 € (−5 %) | −210 € (−3 %) |
| 20 | Plaques de caisson DIY (150 € au lieu de 250 €) | −105 € (−2 %) | −210 € (−3 %) |
| 21 | Hauteurs up-firing du commerce / applique + goulotte | +57 / +74 € | +166 / +147 € |
| 22 | Centrale MTM couchée (lobing non traité) au lieu de 3 voies (D4) | −152 € (−4 %) | −152 € (−2 %) |
| 23 | Câble HP FRNC encastrable partout | +80 € (+2 %) | +137 € (+2 %) |
| 24 | Hauteurs encastrées / murales hautes | −25 / −13 € | −33 / −27 € |
| 25 | Bois : MDF en plaque entière | −22 € (−1 %) | −31 € (−0 %) |
| 26 | Finition peinture au lieu de vinyle | −15 € (−0 %) | −18 € (−0 %) |
| 27 | Sourcing hors UE de la petite fourniture (D11) | −9 € (−0 %) | −20 € (−0 %) |

Hors des deux références :

| Levier | Effet | Base |
|---|---|---|
| Nombre de canaux, du 5.1 au 7.2.4 (même gamme, AVR neuf) | +2 192 € (+103 %) éco ; **+3 581 € (+102 %)** médian ; +6 122 € (+77 %) ambitieux | §4.1 |
| Niveau référence, 5.1 (B + AVR neuf) | éco +2 556 € (+120 %) ; médian **+2 583 € (+74 %)** ; ambitieux +2 045 € (+26 %) | script |
| Niveau référence, branche A | 5.1 médian +1 286 € (+30 %) ; 7.2.4 médian +871 € (+13 %) | script |
| Hors UE en branche A (cartes chinoises nues, −30 %) | 5.1 médian −104 € ; 7.2.4 médian −179 € ; 0 € en ambitieux | C5 §2.3 |
| Traitement acoustique (D18, **hors totaux**) | minimal ≈ 250 € ; standard ≈ 815 € ; étendu ≈ 1 400 € (DIY) | C3 §3.3 |

### 5.3 Tornado textuel (Réf. 2 : 7.2.4 médian = 7 091 €)

```
                    |++++++++++++++++++++ HP satellites -> amb.   +3 332 €  +47 %
                    |+++++++++            AVR -> ambitieux        +1 502 €  +21 %
            --------|                     AVR d'occasion          -1 389 €  -20 %
                    |++++++               Niveau reference          +988 €  +14 %
                    |+++++                Conception publiee        +901 €  +13 %
               -----|                     HP satellites -> eco      -888 €  -13 %
                    |+++++                Caisson +1                +805 €  +11 %
               -----|                     Caisson -1                -805 €  -11 %
                ----|                     Caissons -> eco           -699 €  -10 %
                    |++++                 Dirac + Bass Control      +629 €   +9 %
                    |++++                 Caissons -> amb.          +621 €   +9 %
                 ---|                     AVR -> eco                -550 €   -8 %
                    |+++                  Placage                   +532 €   +8 %
                 ---|                     Design mixte              -514 €   -7 %
                  --|                     Branche A                 -382 €   -5 %
                  --|                     Promotion AVR             -330 €   -5 %
                    |++                   Bouleau                   +301 €   +4 %
                  --|                     Up-firing DIY             -258 €   -4 %
                    |+                    Colonnes                  +224 €   +3 %
                   -|                     Mesure reduite            -210 €   -3 %
                   -|                     Plaques DIY               -210 €   -3 %
        (tous les autres leviers : < 170 €, < 3 %)
```

Sur la Réf. 1 (5.1.2 médian), l'ordre change en tête : **niveau référence +2 437 €**, gamme des HP +2 303 €, AVR ambitieux +1 059 €, caisson de plus +805 €.

### 5.4 Les paramètres dominants

1. **Le nombre de canaux, avec la classe d'AVR qu'il impose.** C'est le levier le plus fort : le 7.2.4 coûte environ **le double** du 5.1 en éco et en médian. Le passage à 11 canaux d'AVR (+999 à +1 651 €) coûte plus que les 4 hauteurs elles-mêmes en éco et en médian (4 hauteurs en applique : 348 € en éco, 648 € en médian).
2. **La gamme des HP des satellites** (et les filtres qui vont avec) : +47 à +54 % vers l'ambitieux, −13 à −15 % vers l'éco. La baisse est faible parce que l'AVR, les caissons et la mesure ne baissent pas.
3. **Le niveau d'écoute visé (D5).** La référence change de catégorie : 2e boomer par canal, AVR à pré-sorties + ampli externe, et 2 à 3 caissons. Elle coûte **+57 à +120 %** en 5.x éco et médian, mais seulement +8 à +14 % en 7.2.4 médian et ambitieux : l'AVR 11 canaux a déjà des pré-sorties et les deux caissons sont déjà comptés.

**Note : écart avec C4 §5.3 en 7.2.4 médian.** Le +988 € du modèle ne se compare pas à la fourchette « +1 400 à +2 800 € en médian » de C4. Cette fourchette réunit trois cas, calculés sur les bases de S1 v1 (3 003 € et 6 359 €) : 5.1 B ≈ +2 800 €, 7.2.4 B ≈ +1 930 €, branche A 7.2.4 ≈ +1 400 €. Le point de comparaison est donc ≈ +1 930 €. L'écart de ≈ 940 € vient de trois hypothèses différentes, toutes des **estimations** : (i) **amplification, ≈ −595 €** : C4 garde l'X4800H et remplace l'ampli stéréo de 149 € par un ampli DIY 11 canaux à ≈ 800 € (+650 €) ; le modèle passe à l'X3900H (pré-sorties 11.4, 1 499 €) avec un ampli DIY 11 canaux à 754 €, soit 2 253 € contre 2 198 € (+55 €) ; (ii) **caissons, ≈ −166 €** : la base v2 compte déjà 2 reflex de 150 L, alors que C4 partait des 2 clos de 65 L de S1 v1 ; (iii) **enceintes, ≈ −220 €** : le modèle n'ajoute pas de boomer à la centrale, déjà en 3 voies (D4), et compte ≈ 51 € par hauteur au lieu de ≈ 60 € (+889 € de HP, filtres, bois et colle, contre ≈ 1 110 €). Les aléas de 5 % ajoutent 44 €. Sur les autres cas, le modèle est proche de C4 en 5.1 B (+2 583 € contre ≈ +2 800 €) et plus bas en branche A 7.2.4 (+871 € contre ≈ +1 400 €). Le modèle n'est pas modifié : l'écart vient de choix d'AVR et de base, pas d'une erreur de calcul.

Le **poste AVR** (gamme, neuf ou occasion) suit de près : −20 à +25 %. La **conception publiée** pèse +13 %. Tous les postes « artisanaux » (bois, finitions hors placage, borniers, câble, hors UE, mode de pose des hauteurs en éco et en médian) restent **sous 5 %** chacun.

---

## 6. Comparaison au commerce à format égal

### 6.1 Méthode

- Lignes du commerce (R5 §2.3 et §8.2, C1 §6.1, prix de référence hors promotion) : éco ↔ **E1 Polk Monitor XT** et **E2 Klipsch Reference R** ; médian ↔ **M1 KEF Q Meta** et **M2 Klipsch RP II** ; ambitieux ↔ **H2 Focal Aria Evo X** et **H1 KEF R Meta**.
- **Format égal (D6)** : bibliothèques DIY contre bibliothèques du commerce de la même ligne (XT20 239 €, R-50M 349 €, Q3 Meta 698 €, RP-600M II 690 €, Aria N°1 1 490 €, R3 Meta 2 390 €) ; colonnes DIY contre colonnes (XT60 449 €, R-600F 990 €, Q7 Meta 1 598 €, RP-6000F II 1 490 €, Aria N°2 3 399 €, R7 Meta 5 249 €).
- Même nombre de caissons des deux côtés. Commerce + 5 % pour les câbles et supports (estimation). Le DIY inclut la mesure complète (319 €), absente côté commerce ; le CSV donne aussi le kit hors mesure.
- **Mêmes règles d'occasion des deux côtés** : DIY + AVR neuf contre commerce + même AVR neuf ; DIY + AVR d'occasion contre commerce + même AVR d'occasion. Une colonne du CSV compare aussi à un commerce **entièrement d'occasion** (enceintes à 60 % du neuf : **estimation non sourcée**).
- L'équivalence de qualité **n'est pas démontrée** : seule la conception publiée apporte des mesures du concepteur ou d'une revue (C1 §1.3).

### 6.2 Enceintes seules (écart DIY / commerce ; négatif = DIY moins cher)

| Config. | Gamme | Format | DIY propre | DIY publiée | Ligne 1 (commerce + 5 %) | Écart propre / publiée | Ligne 2 | Écart propre / publiée |
|---|---|---|---|---|---|---|---|---|
| 5.1 | éco | bib. | 1 636 € | 1 830 € | E1 944 € | +73 % / +94 % | E2 1 277 € | +28 % / +43 % |
| 5.1 | éco | col. | 1 777 € | 2 109 € | E1 1 164 € | +53 % / +81 % | E2 1 950 € | −9 % / +8 % |
| 5.1 | médian | bib. | 2 862 € | 3 323 € | M1 2 914 € | −2 % / +14 % | M2 2 583 € | +11 % / +29 % |
| 5.1 | médian | col. | 3 086 € | 3 304 € | M1 3 859 € | −20 % / −14 % | M2 3 423 € | −10 % / −4 % |
| 5.1 | amb. | bib. | 5 884 € | 7 163 € | H2 5 017 € | +17 % / +43 % | H1 8 577 € | −31 % / −16 % |
| 5.1 | amb. | col. | 7 319 € | 7 595 € | H2 7 021 € | +4 % / +8 % | H1 11 579 € | −37 % / −34 % |
| 5.1.2 | médian | bib. | 3 257 € | 3 796 € | M1 3 647 € | −11 % / +4 % | M2 3 308 € | −2 % / +15 % |
| 5.1.2 | médian | col. | 3 482 € | 3 777 € | M1 4 592 € | −24 % / −18 % | M2 4 148 € | −16 % / −9 % |
| 7.1.4 | médian | bib. | 4 088 € | 4 989 € | M1 4 956 € | −18 % / +1 % | M2 4 756 € | −14 % / +5 % |
| 7.1.4 | médian | col. | 4 312 € | 4 970 € | M1 5 901 € | −27 % / −16 % | M2 5 596 € | −23 % / −11 % |
| 7.2.4 | éco | bib. | 2 679 € | 3 019 € | E1 1 899 € | +41 % / +59 % | E2 2 724 € | −2 % / +11 % |
| 7.2.4 | éco | col. | 2 820 € | 3 297 € | E1 2 120 € | +33 % / +56 % | E2 3 397 € | −17 % / −3 % |
| 7.2.4 | médian | bib. | 4 893 € | 5 794 € | M1 5 742 € | −15 % / +1 % | M2 5 376 € | −9 % / +8 % |
| 7.2.4 | médian | col. | 5 118 € | 5 775 € | M1 6 687 € | −24 % / −14 % | M2 6 216 € | −18 % / −7 % |
| 7.2.4 | amb. | bib. | 10 355 € | 12 816 € | H2 8 235 € | +26 % / +56 % | H1 16 210 € | −36 % / −21 % |
| 7.2.4 | amb. | col. | 11 790 € | 13 248 € | H2 10 240 € | +15 % / +29 % | H1 19 212 € | −39 % / −31 % |

Les lignes 5.1.2 / 7.1.4 en éco et en ambitieux, ainsi que 7.1, 7.2 et 5.1.4, figurent dans le CSV (bloc « commerce ») ; les fourchettes ci-dessous portent sur ses 7 configurations, pas sur le seul tableau.

**Lecture**
- **Médian, bibliothèques** : de **−18 à +11 %** en conception propre, de **−3 à +29 %** en conception publiée. Avec un résultat mesuré, le DIY est **à parité ou plus cher**. L'avantage apparaît avec le nombre de canaux secondaires (7.x.4).
- **Médian, colonnes** : de **−8 à −28 %** (propre) et de **−20 à +1 %** (publiée). Une colonne du commerce coûte 2,1 à 2,8 fois la bibliothèque de la même ligne ; en DIY, le rapport est de 1,0 à 1,5.
- **Éco** : le DIY est toujours plus cher que Polk XT (+33 à +94 %). Face à Klipsch R, il va de −22 % (colonnes, 7.1.4 propre) à +43 % (bibliothèques, 5.1 publiée).
- **Ambitieux** : le DIY est 16 à 40 % moins cher que KEF R Meta, mais 4 à 64 % plus cher que Focal Aria Evo X.
- **Système complet** (CSV) : l'AVR étant le même des deux côtés, il dilue l'écart. Par exemple, en 7.2.4 médian bibliothèques propre : −11 % (M1) et −6 % (M2) avec AVR neuf, −13 % et −8 % avec le même AVR d'occasion.
- **Face à un commerce entièrement d'occasion** (estimation à 60 % du neuf), le DIY médian (système complet, AVR d'occasion) est toujours plus cher (+16 à +90 %).
- **Caisson** : le caisson médian DIY (745 €, ≈ 110 dB à 25 Hz au canapé) coûte autant que le SVS SB-1000 Pro (749 €) et plus que le Klipsch RP-1000SW (590 €). Le gain se mesure en performance par euro, pas en prix.

### 6.3 Branche A et A-PC face au commerce

| Repère commerce | Prix | Équivalent DIY | Commentaire |
|---|---|---|---|
| Logitech Z906 (5.1 PC, DD/DTS) | 249,99-379,95 € selon la date et le vendeur (C5) | A-PC bureau 5.1 éco : **570 €** (461 € sans micro) | le DIY éco coûte plus cher ; il apporte le 7.1, l'égalisation et des HP identifiés ; aucune mesure du Z906 n'est publiée |
| 5.1 / 7.1 PC « hi-fi » à entrée USB | aucune offre en France (Edifier S760D arrêté) | A-PC médian 1 002-1 147 € | pas de comparaison directe |
| Barres de son Atmos ; Sonos Arc Ultra + Sub 4 + 2 Era 300 | 379-1 199 € ; 2 786 € | B 5.1.2 éco + AVR neuf 2 525 € ; médian 4 247 € | hauteurs virtuelles ou réfléchies |
| Ampli 7 canaux de marque (Emotiva BasX A7, 899 £) | ≈ 1 000 € | électronique A médian 7.1 : 860 € (+ décodeur) | gain de 15-50 % sur l'ampli seulement, pas sur le décodeur |

---

## 7. Scénario optimisé, à règles égales

Composition (gamme médiane, branche B) : LCR médians, surround et hauteurs économiques (D8), MDF en plaque entière, peinture, plaques de caisson DIY, **AVR d'occasion**, mesure complète conservée (D12). Le commerce reçoit **le même AVR d'occasion**.

| Config. | Format | Conception | DIY optimisé | Gain face au DIY médian neuf | Commerce M1 / M2 + même AVR d'occasion | **Écart à règles égales** | Écart « asymétrique » de la v1 (commerce + AVR neuf) |
|---|---|---|---|---|---|---|---|
| 5.1 | bib. | propre | 2 945 € | −16 % | 3 341 / 3 011 € | **−12 / −2 %** | −17 / −9 % |
| 5.1 | bib. | publiée | 3 266 € | −18 % | 3 341 / 3 011 € | −2 / +8 % | −8 / +1 % |
| 5.1 | col. | propre | 3 159 € | −15 % | 4 286 / 3 851 € | **−26 / −18 %** | −30 / −22 % |
| 5.1.2 | bib. | propre | 3 287 € | −23 % | 4 074 / 3 735 € | −19 / −12 % | −29 / −24 % |
| 5.1.2 | col. | publiée | 3 564 € | −25 % | 5 019 / 4 575 € | −29 / −22 % | −36 / −31 % |
| 7.2.4 | bib. | propre | **4 931 €** | −30 % | 6 551 / 6 185 € | **−25 / −20 %** | −38 / −35 % |
| 7.2.4 | bib. | publiée | 5 370 € | −33 % | 6 551 / 6 185 € | −18 / −13 % | −32 / −29 % |
| 7.2.4 | col. | propre | 5 144 € | −30 % | 7 496 / 7 025 € | **−31 / −27 %** | −42 / −39 % |
| 7.2.4 | col. | publiée | 5 340 € | −33 % | 7 496 / 7 025 € | −29 / −24 % | −40 / −36 % |

**Lecture** : à règles égales, le scénario optimisé économise **2 à 31 %** selon la configuration, le format et la conception. Le DIY gagne le plus en colonnes et en 7.2.4. La stratégie mixte suppose que des surround éco (SB13PFC25-4, 4 Ω, en rupture jusqu'au 15/01/2027) et des LCR médians s'accordent en timbre : à vérifier par la mesure.

---

## 8. Chemin d'évolution 5.1 → 5.1.2 → 7.2.4 (D15)

Hypothèses : les enceintes de chaque étape sont la différence de kit entre configurations, plus un forfait de port par commande. Bibliothèques, conception propre, hauteurs en applique, prix constants. Un AVR remplacé est revendu à **65 % de son prix neuf** (85 % s'il était d'occasion) : **estimation**, R7 indique une perte de 20 à 40 % à la revente.

| Gamme | Stratégie d'AVR | Étape 5.1 | → 5.1.2 | → 7.2.4 | **Cumul net** |
|---|---|---|---|---|---|
| Éco | au plus juste : S670H → X1800H → X3900H + stéréo | 2 135 € | +585 € (revente S670H −324 €) | +2 049 € (revente X1800H −422 €) | **4 769 €** |
| Éco | 7 canaux d'emblée (X1800H) puis 11 | 2 285 € | +260 € | +2 049 € | 4 594 € |
| Éco | 11 canaux neuf d'emblée (X3900H), stéréo à l'étape 3 | 3 135 € | +260 € | +972 € | **4 367 €** |
| Éco | 11 canaux d'occasion d'emblée (X3700H) | 2 276 € | +260 € | +883 € | **3 419 €** |
| Éco | *repère : 7.2.4 acheté d'un coup* | — | — | — | 4 327 € (neuf) / 3 379 € (occasion) |
| Médian | X1800H (gère le 5.1.2) → X4800H + stéréo | 3 511 € | +421 € | +3 437 € (revente X1800H −422 €) | **7 369 €** |
| Médian | X2900H → X4800H + stéréo | 3 852 € | +421 € | +3 215 € (revente −644 €) | 7 488 € |
| Médian | 11 canaux neuf d'emblée (X4800H), stéréo à l'étape 3 | 4 911 € | +421 € | +1 810 € | **7 141 €** |
| Médian | 11 canaux d'occasion d'emblée (X4500H) + stéréo neuf | 3 522 € | +421 € | +1 810 € | **5 752 €** |
| Médian | *repère : 7.2.4 acheté d'un coup* | — | — | — | 7 091 € (neuf) / 5 702 € (occasion) |
| Ambitieux | X4800H → X6800H | 7 933 € | +994 € | +5 925 € (revente −1 332 €) | 14 852 € |
| Ambitieux | X4800H d'emblée + ampli stéréo à l'étape 3 (X4800H traite le 11.4) | 7 933 € | +994 € | +3 706 € | **12 633 €** |
| Ambitieux | X6800H d'emblée | 9 584 € | +994 € | +3 557 € | 14 135 € |
| Ambitieux | X6700H d'occasion d'emblée | 7 594 € | +994 € | +3 557 € | 12 145 € |

**Lecture** : acheter dès le départ un AVR qui traite 11 canaux évite la perte à la revente. Le surcoût de l'étagement par rapport à un achat direct se limite alors au port (≈ +40-80 €). Remplacer l'AVR coûte **+270 à +440 €** en éco et en médian par rapport à l'achat d'emblée. En contrepartie, la mise de départ est plus élevée (+1 000 à +1 400 € à l'étape 1). Avec un 11 canaux d'occasion, le chemin complet coûte à peu près le prix d'un 7.2.4 acheté d'un coup avec le même AVR d'occasion. Pour des hauteurs encastrées, précâbler les 4 points dès l'étape 2 coûte ≈ 68 € (C3).

---

## 9. Temps de fabrication (indicatif, non valorisé, D19)

| Cas | Ordre de grandeur (estimation) | Source |
|---|---|---|
| Enceinte 2 voies, reproduction d'un kit | 6-12 h par paire hors finition ; finition 4-15 h (30-50 % du temps total) | R2 §7 |
| Conception propre d'un filtre | + 8-20 h de mesure et de mise au point par design ; + 10-30 h d'apprentissage (VituixCAD) | R2 §7, C1 §7 |
| 5.1 médian complet (kit reproduit / conception propre) | ≈ 60 h / ≈ 90-110 h | S1 §6.5, S2 §3.4 |
| 7.2.4 médian (kit reproduit / conception propre) | ≈ 110 h / ≈ 140-160 h | idem |
| Branche A | + 15 h de montage + 10-30 h de programmation DSP | R4 §2.4 |
| A-PC bureau | 15-30 h | C5 §1.7 |
| Hauteurs encastrées / traitement acoustique | 1-2 h par point + 3-6 h de reprise du plafond ; 1-1,5 h par panneau | C3 |

Aucune « valeur de l'heure » n'est calculée : la v1 en donnait une (18-25 €/h), que S2 avait ramenée à 4-9 €/h à format égal. Elle n'est plus utilisée.

---

## 10. Corrections apportées par rapport à la v1

| # | Point (S2) | v1 | v2 |
|---|---|---|---|
| 1 | Résumé, AVR d'occasion (S2 2.1) | « 250 à 1 330 €, −13 à −28 % » | recalculé sur prix **conclus estimés** : **222 à 1 990 €, −6 à −24 %** |
| 2 | Résumé, A face à B (S2 2.2, 2.3) | « +15 à +30 % en 5.x, parité en 7.x.4 » | chiffres lus dans le CSV (§3.6), y compris +11 à +12 % en 7.x.4 ambitieux |
| 3 | Saut à 11 canaux (S2 2.4, 2.5) | « +1 200 à +1 640 € », « 2 à 3 fois les hauteurs » | **+999 / +1 208 / +1 651 €** ; « plus cher que les 4 hauteurs » en éco et en médian seulement |
| 4 | Projet optimisé (S2 2.6) | −50 % face au commerce + AVR neuf | **même AVR d'occasion des deux côtés** : −2 à −31 % (§7) |
| 5 | Valeur de l'heure (S2 2.7) | 18-25 €/h | supprimée (D19) ; heures indicatives (§9) |
| 6 | Comparaison commerce (S2 3.1, A) | colonnes du commerce contre bibliothèques DIY | **format égal**, deux formats et deux conceptions (§6) |
| 7 | Archétypes non conçus (S2 3.2, A) | filtres de 50 € en médian | conception publiée chiffrée (C1) : +13 % ; conception propre : + composants d'essai et DATS |
| 8 | AVR d'occasion | prix demandés | prix conclus estimés (× 0,90, C2) ; X1800H inutilisable comme processeur ; X3300W/X3400H limités à 7 canaux |
| 9 | Centrale éco à ≈ 2 Ω (S2 5.1) | 2 × SB13PFC25-4 en parallèle | **3 voies à médium vertical** en 8 Ω ; MTM **en série** en levier ; centrale médiane signalée limite (3,15 Ω) |
| 10 | Lobing de la centrale (D4) | non traité | 3 voies à médium vertical en base (+152 € en médian face à la MTM) |
| 11 | Panneaux des caissons (S2 2.8) | MDF 18 mm | **MDF 25 mm** à 29,5 €/m² (+76 à +94 % au m², C3) |
| 12 | Caisson éco à 96 dB à 25 Hz (C4) | clos 60 L | **reflex 150 L** (éco et médian) |
| 13 | Supports des hauteurs (S2 2.9) | 0 € | 6 € (éco) / 33 € (médian, ambitieux) ; 4 modes de pose chiffrés (§4.2) |
| 14 | Mesure d'impédance (S2 5.3) | absente en médian | **DATS V3 inclus partout** (D12) |
| 15 | Prix HT/TTC (S2 §4) | NC252MP « 214,83 € » | 259,95 € TTC ; SAM-300D 249,95 € ; Tide16 non utilisé |
| 16 | Prix contradictoires (S2 §4) | X1800H 549/589/649 € ; X3900H 1 490 € ; X6800H 3 690 € | **649 €** (549 € en levier promotionnel) ; 1 499 € ; 3 700 € (rupture) |
| 17 | Contreplaqué « bouleau » | 43,6 €/m² étiqueté bouleau | étiqueté **feuillus** ; bouleau en levier (≈ 75 €/m² effectif, estimation) |
| 18 | MDF Brico Dépôt (S2 V3) | doute (pièce ou m²) | **prix à la pièce confirmé** (C3) |
| 19 | Finitions | taux × surface de panneau | taux × **surface extérieure** (−25 %), trois niveaux D14 relevés |
| 20 | A-PC bureau (S2 T6) | 1 123 € (matériel de salon) | **570 / 1 002 / 2 630 €** (C5) ; mesure UMIK seule |
| 21 | 230 V, hors UE, Dirac, traitement, évolution | absents | leviers chiffrés (§5) et chemin d'évolution (§8) |
| 22 | Ambitieux en base | colonnes 3 voies | bibliothèques en base, colonnes en variante (D6) |

---

## Hypothèses et incertitudes

1. **Archétypes** : en conception propre, les HP et les volumes sont des exemples de prix, pas des conceptions validées. Le résultat acoustique n'est connu qu'après mesure (C1 §7.2).
2. **Conceptions publiées** : les kits Lautsprechershop sont répartis 40/60 entre HP et filtre (**estimation**) ; le total par enceinte est relevé. Si les prix Jantzen étaient hors taxe (C1 §8), les filtres Troels augmenteraient de 20-25 % (+20 à +75 € par enceinte). Plusieurs HP de ces kits sont en réapprovisionnement.
3. **Hauteur éco publiée** (Nano Sat MK II) : contenu du pack non vérifié. **Up-firing DIY** : aucune conception publiée ; filtre estimé (C3 §1.5).
4. **AVR d'occasion** : prix conclus = prix demandés × 0,90 (**estimation**, aucune vente conclue lue). Pas de garantie ; micro Audyssey parfois absent (+45-65 €).
5. **Revente des AVR** dans le chemin d'évolution : 65 % (neuf) et 85 % (occasion) du prix d'achat, **estimation**.
6. **Niveau référence** : 2e boomer par canal (+72,95 € de HP en médian), ampli externe DIY (≈ 89 € par paire de canaux + alimentations + boîtier) et nombre de caissons de C4 §5.2 : **estimations** dérivées de C4. Les satellites ambitieux sont supposés suffisants.
7. **Commerce** : prix de référence hors promotion (R5, C1). Les promotions de fin d'année (−5 à −54 %) rapprocheraient le commerce du DIY. « + 5 % d'accessoires » et « commerce d'occasion à 60 % » sont des **estimations**.
8. **Branche A médiane** : le Flex HT+ est « à la commande », avec des livraisons annoncées fin novembre 2026 ; Dirac y est probablement payant (+100-350 €, estimation, non compté). La diffusion et le SAV de l'AT-200 sont limités.
9. **Postes secondaires** (atelier, port, LCR-mètre, pied de micro, composants d'essai, goulotte) : **estimations**.
10. **Traitement acoustique** : schéma type pour 25 m², efficacité sous 150 Hz non garantie (C3).
11. **Recherches web** : une recherche WebSearch a abouti (DATS V3) et la fiche Audiophonics a été relue (159,90 € TTC, « derniers articles », 04/12/2026). Aucun appel Firecrawl. Les autres prix viennent des rapports R5, R8 et C1-C5, sans nouvelle vérification.

---

## Sources

**Rapports du projet** (lus le 04/12/2026) : `00-cadrage/prompt-audit.md`, `00-cadrage/decisions.md` ; `01-recherches/R1` à `R8` ; `C1-conceptions-publiees-format-egal.md` (kits, prix du commerce à format égal) ; `C2-avr-processeurs-correction.md` (AVR 2026, pré-sorties, occasion, Dirac) ; `C3-pose-hauteurs-finitions-traitement.md` (hauteurs, finitions, traitement, bois) ; `C4-verifications-techniques-caissons-spl.md` (impédance, simulations, niveau référence) ; `C5-pc-champ-proche-sourcing-230v.md` (bureau, hors UE, 230 V) ; `02-synthese/S1-modele-financier-sensibilite.md`, `S1-modele-couts.csv`, `S2-critique-completude.md`.

**Sources primaires principales reprises** (consultées le 04/12/2026 par les rapports cités) :
- Audiophonics, Dayton DATS V3 (159,90 € TTC, revérifié pour S1 v2) : https://www.audiophonics.fr/fr/micros-de-mesure/dayton-audio-dats-v3-testeur-de-haut-parleur-p-14039.html ; recherche de recoupement (Masori, 144,95-199 €) : https://masori.de/en/collections/all/products/dats-v3
- Audiophonics, UMIK-1 (109 €) : https://www.audiophonics.fr/fr/micros-de-mesure/minidsp-umik-1-micro-de-mesure-usb-omnidirectionnel-a-faible-bruit-p-8269.html
- LDLC, Denon AVR-X1800H (649 €) : https://www.ldlc.com/fiche/PB00727550.html ; AVR-X2900H (990 €) : https://www.ldlc.com/fiche/PB00745676.html
- Denon FR, AVC-X3900H (1 499 €), X4800H (2 049 €), X6800H (3 700 €) : https://www.denon.com/fr-fr/product/x-series-av-receivers/avc-x3900h/AVCX3900H.html ; https://www.denon.com/fr-fr/product/av-receivers/avc-x4800h/AVCX4800H.html ; https://www.denon.com/fr-fr/product/av-receivers/avc-x6800h/AVCX6800H.html
- Manuels Denon (pré-sorties X1800H, X3300W, X3400H, X3700H, X4500H) : https://manuals.denon.com/AVCX3700H/EU/EN/RQIFSYwxiobdpg.php et pages citées par C2
- Coolkidsaudio, miniDSP Flex HT+ (1 099 €) : https://coolkidsaudio.com/en/products/minidsp-flex-ht-plus ; Audiophonics, Tonewinner AT-200 (1 190 €) : https://www.audiophonics.fr/fr/dsp-processeurs-av/tonewinner-at-200-processeur-audio-video-preamplificateur-home-cinema-dolby-atmos-13-canaux-724-p-18282.html
- Hifiklubben, licences Dirac (319 / 269 €) : https://www.hifiklubben.de/dirac-live-art-license-upgrade-modul/diracart/ ; Videosell, lot Dirac (628,95 €) : https://videosell.de/products/dirac-live-pacchetto-room-correction-bass-control
- Lautsprechershop, base des kits : https://www.lautsprechershop.de/control/datenbank_kit.js ; Jantzen Audio, kits Troels : https://jantzen-audio.com/diy-kits/
- Soundimports, HP et plaques (SB Acoustics, Dayton, Satori, Monacor SAM-300D, Hypex) : https://www.soundimports.eu/en/audio-components/
- Castorama, MDF 25 mm (87,90 €) : https://www.castorama.fr/panneau-medium-244-x-122-cm-ep-25-mm-vendu-au-panneau-/3663602839682_CAFR.prd ; Brico Dépôt, MDF 18 mm (49,90 € la pièce) : https://www.bricodepot.fr/p/3663602839613/panneau-de-fibres-de-bois-mdf-l-2-44-m-x-l-1-22-m-x-ep-18-mm
- Kirstein, Polk XT20 / XT60 : https://www.kirstein.de/fr/HiFi/Enceintes-HiFi/Polk-Audio-Monitor-XT20.html ; KEF France, Q3 Meta (698 €) : https://fr.kef.com/products/q3-meta ; Son-Vidéo (lignes R5) : https://www.son-video.com/rayon/haute-fidelite/amplificateurs/amplis-home-cinema
- Audiophonics, Wondom GAB8 (79 €) : https://www.audiophonics.fr/fr/modules-amplificateurs/wondom-gab8-p-18755.html ; Logitech Z906 (LDLC) : https://www.ldlc.com/fiche/PB00113078.html

**Modèle** : `02-synthese/modele_couts_v2.py` (Python 3, sans dépendance). Exécution : `python3 02-synthese/modele_couts_v2.py`. Les assertions vérifient : somme des postes = sous-total ; sous-total + électronique + AVR = total ; aléas = 5 % ; recoupements avec C5 (bureau ± 1 %), C4 (caissons ± 10 %), R5 §8.3 (10 totaux du commerce) et l'électronique A de la v1 (435,05 / 706,95 / 3 547,95 €).

## Sources bloquées

| Source | Problème | Donnée manquante |
|---|---|---|
| eBay (ventes conclues), HifiShark | inaccessibles (C2) | prix d'occasion réalisés : le coefficient × 0,90 reste une estimation |
| son-video.com | HTTP 403 (C1, C2) | prix du jour des lignes Klipsch R, Yamaha, Marantz Cinema 40 |
| Jantzen (devis pays France) | configurateur dynamique non utilisé (C1) | TVA réellement appliquée aux kits Troels |
| minidsp.com, dirac.com | 403 / 429 (C2) | prix officiel de la licence Dirac du Flex HT+ |
| Manuels Denon (schémas de face arrière) | images non lisibles en texte | liste exacte des pré-sorties des X3400H et X4500H |
