# S1 — Modélisation financière et analyse de sensibilité

*Synthèse S1 de l'étude de faisabilité « Système d'enceintes home-cinéma DIY ». Rédigé le 4 décembre 2026. Prix en euros TTC, marché France/UE, hors main-d'œuvre. Les prix viennent des rapports R1 à R8, en priorité de la base R8. Le modèle est un script Python (scratchpad de session) qui produit le fichier `02-synthese/S1-modele-couts.csv` (105 lignes : 7 configurations × 3 gammes × 5 variantes, 21 cases « sans objet »). Toutes les additions sont vérifiées par le script (somme des postes = sous-total = total, tolérance 0,05 €). Aucune orientation finale n'est recommandée (règle 4 du cadrage).*

---

## Résumé (≤ 10 lignes)

1. **Branche B, kit passif seul** (enceintes, caissons actifs avec plaque, câbles, mesure, port, aléas) : **1 080 € (5.1 économique) à 11 500 € (7.2.4 ambitieux)** ; en gamme médiane : **2 350 € (5.1) → 4 160 € (7.2.4)**.
2. **Kit + AVR neuf** : 5.1 **1 580 / 3 000 / 9 240 €** (économique / médian / ambitieux) ; 7.2.4 **3 590 / 6 360 / 15 200 €**. **Avec un AVR d'occasion**, l'économie va de 250 € (5.1) à 1 330 € (7.2.4 médian), soit −13 à −28 %.
3. **Branche A active (DSP + amplis par voie + processeur du commerce)** : 5.1 **1 820 / 3 970 / 11 400 €**, 7.2.4 **3 200 / 6 140 / 16 670 €**. Elle coûte **+15 à +30 % de plus que B en 5.x**, et revient **à parité ou un peu moins cher en 7.x.4** (gamme éco/médiane), parce qu'un processeur à pré-sorties d'occasion ou chinois remplace un AVR 11 canaux neuf.
4. **A-PC** (PC → USB → ampli multicanal, enceintes passives) : 5.1 **1 230 / 2 970 / 8 880 €**. Pas d'Atmos ni de hauteurs : Windows sort au plus du LPCM 7.1 ; les .2/.4 imposent un décodeur du commerce (on retombe alors sur A ou B).
5. **Les trois paramètres dominants** : (i) la **gamme des HP** (×2 à ×3 sur le total entre médian et ambitieux ; −17 à −20 % vers l'économique) ; (ii) le **poste AVR/décodeur**, qui pèse 22-46 % du total et suit le nombre de canaux (saut à 11 canaux : +1 200 à +1 640 €) et le choix neuf/occasion ; (iii) le **nombre de canaux et de caissons** (5.1 → 7.2.4 : +112 % en médian neuf).
6. Les postes **bois, finitions, câbles, borniers et mesure** pèsent chacun **< 5 %** du total : leurs leviers valent 30 à 280 €.
7. **Face au commerce** (R5), le DIY médian économise **25-45 %** sur les enceintes (1 070 à 2 530 €) et **20-36 %** sur le système complet (l'AVR est le même). Le DIY économique n'économise que **3-48 %** selon le pack de comparaison, à qualité incertaine (R6). Le DIY ambitieux coûte **autant que la ligne Focal Aria Evo X (−12 à +7 %)** et 34-42 % de moins que la ligne KEF R Meta.
8. Rapportée au temps de fabrication estimé (60-110 h en médian), l'économie médiane vaut **≈ 18-25 € de l'heure**.

---

## 1. Hypothèses du modèle

### 1.1 Pièce type et usage

| Paramètre | Valeur retenue | Justification |
|---|---|---|
| Pièce | salon de ≈ 25 m² (5,5 × 4,5 m), plafond plat en plaque de plâtre à 2,50 m | grille R1 §8.2 : 5.1.4 / 7.1.2 cohérents, 7.1.4 si le canapé est à 1-1,5 m du mur arrière |
| Distance d'écoute | ≈ 3 m ; canapé 3 places, un rang | R1 §6.2, R3 §3.3 |
| Niveau visé | salon (−10 dB sous la référence) : ≈ 95 dB crête par canal ; caisson 105-110 dB | R1 §6, R3 §3.3 |
| Gestion du grave | toutes les enceintes « Small », coupure 80 Hz vers le(s) caisson(s) | R1 §5 ; permet des coffrets clos compacts (R2) |
| Hauteurs | enceintes coaxiales **en applique** au plafond ou en haut des murs (pas d'encastrement ni de travaux de plafond) | R1 §3.5 et §2.5 : solution DIY la plus simple ; l'encastré du commerce est testé comme levier |
| Câble | longueur moyenne 5 m (LCR), 9 m (surround), 10 m (hauteurs), câble apparent ou en goulotte ; câble caisson RCA 10 m | R8 §9.5 (≈ 8 m en moyenne) |
| Usage PC (A-PC) | PC relié à l'installation du salon par USB ; variante « bureau » évaluée à part (§5.3) | R1 §8.2, R3 §4 |

### 1.2 Composition des configurations (R1 §8.3)

| Config. | Frontales (F) | Centrale (C) | Surround / arrières (S) | Hauteurs (H) | Caissons | Canaux amplifiés (hors caisson) | Classe d'AVR |
|---|---|---|---|---|---|---|---|
| 5.1 | 2 | 1 | 2 | 0 | 1 | 5 | 5 canaux |
| 7.1 | 2 | 1 | 4 | 0 | 1 | 7 | 7 canaux |
| 7.2 | 2 | 1 | 4 | 0 | 2 | 7 | 7 canaux, 2 sorties caisson |
| 5.1.2 | 2 | 1 | 2 | 2 | 1 | 7 | 7 canaux |
| 5.1.4 | 2 | 1 | 2 | 4 | 1 | 9 | 9 canaux |
| 7.1.4 | 2 | 1 | 4 | 4 | 1 | 11 | 11 canaux (ou 9 + ampli stéréo) |
| 7.2.4 | 2 | 1 | 4 | 4 | 2 | 11 | idem, 2 sorties caisson |

### 1.3 Archétypes d'enceintes par gamme (HP choisis, volumes, surfaces)

Ce sont des **exemples de prix, pas des conceptions** (règle de R8 §9). Les HP sont pris dans R8 §1 (Soundimports, 04/12/2026). Même tweeter sur F, C et S dans chaque gamme (timbre, R1 §4). Surfaces de panneau « avec renforts » de R2 §6 et R8 §3.2. Toutes les enceintes sont **closes** (pas d'évent).

| Rôle | Économique | Médian | Ambitieux |
|---|---|---|---|
| **Frontale** | bibliothèque 2 voies ≈ 15 L : SB16PFC25-4 (33,45 €) + Dayton ND25FA-4 (15,95 €) ; 0,72 m² | bibliothèque 2 voies ≈ 15 L : SB17NRXC35-8 (72,95 €) + SB26STC-C000-4 (34,95 €) ; 0,72 m² | **colonne 3 voies** ≈ 90 L : 2 × Scan-Speak Revelator 18W/8531G00 (2 × 214,95 €) + médium Satori MR13P-8 (179,95 €) + tweeter Satori TW29DN-8 (154,95 €) ; 2,23 m² |
| **Centrale** | WTW couchée ≈ 20 L : 2 × SB13PFC25-4 (28,45 €) + ND25FA-4 ; 0,86 m² | WTW ≈ 20 L : 2 × SB15NRXC30-8 (68,45 €) + SB26STC ; 0,86 m² | 3 voies à médium vertical ≈ 35 L : 2 × Satori MW16P-8 (174,95 €) + MR13P-8 + TW29DN-8 ; 1,19 m² |
| **Surround / arrière** | satellite 2 voies ≈ 7 L : SB13PFC25-4 + ND25FA-4 ; 0,45 m² | 2 voies ≈ 9 L : SB15NRXC30-8 + SB26STC ; 0,50 m² | 2 voies ≈ 10 L : Satori MW16P-8 + TW29DN-8 ; 0,60 m² |
| **Hauteur** | coaxial Dayton CX120-8 (41,95 €) en applique ≈ 5 L ; 0,34 m² | coaxial SB16PFC25-4-COAX (56,95 €) ; 0,34 m² | coaxial Seas L12RE/XFC (199,95 €) ; 0,40 m² |
| **Caisson** | Dayton PCS12-4 30 cm (66,95 €), clos ≈ 60 L, plaque Dayton SPA100-D (149,95 €) ; 1,52 m² | Dayton RSS315HF-4 30 cm (299,95 €), clos ≈ 60-70 L, plaque Monacor SAM-300D (249,95 €) ; 1,60 m² | Dayton UMII15-22 38 cm (379,95 €), clos ≈ 100 L, plaque Hypex FusionAmp FA501 (499,95 €) ; 2,30 m² |

### 1.4 Prix unitaires des autres postes (par enceinte sauf mention)

| Poste | Économique | Médian | Ambitieux | Source |
|---|---|---|---|---|
| Filtre passif : F / C / S / H | 25 / 30 / 12 / 6 € | 50 / 60 / 50 / 15 € | 250 (3 voies) / 250 / 120 / 60 € | R3 §1.5, R8 §8-9 |
| Panneau (€/m² effectif, chutes comprises) | MDF 18 mm plaque entière 16,74 €/m² + 25 % = **20,9 €/m²** | MDF prédécoupé 22,6 €/m² + 15 % = **26,0 €/m²** | contreplaqué feuillus 43,6 €/m² + 25 % = **54,5 €/m²** | R7 §4.1, R8 §3.1 |
| Finition (€/m² de panneau) | 12 € (apprêt + peinture) | 25 € (Duratex ou vinyle) | 55 € (placage + vernis) | R8 §4.4, R7 §4.2 (estimation) |
| Amortissant F,C,S / H / caisson | 2 / 1 / 8 € | 5 / 2 / 15 € | 10-15 / 5 / 25 € | R8 §4.3 |
| Colle, vis, inserts, joint, câblage interne F,C,S / H / caisson | 4 / 3 / 8 € | 6 / 5 / 10 € | 10 / 8 / 15 € | R8 §4.1-4.2 |
| Bornier F,C,S / H | 2,95 / 1,45 € | 10,45 / 2,95 € | 20,95 / 10,45 € | R8 §4.8 |
| Grille F,C,S / H (avec fixation) / caisson | 0 / 12,95 / 0 € | 8 / 15 / 10 € | 20 / 30 / 20 € | R8 §4.5, §9.2 |
| Supports F / C / S / caisson | 5 / 3 / 6 / 10 € | 20 / 5 / 12 / 15 € | 20 (pointes) / 10 / 20 / 40 € | R8 §4.7 |
| Câble HP (€/m) | 0,41 € (bobine Sonero) | 1,66 € (sssnake SPK225) | 3,09 € (Cordial FRNC) | R8 §5 |
| Fiches banane / câble RCA caisson | 0 / 15 € | 2 / 20 € | 5 / 30 € | R8 §4.8, §5.3 |
| Consommables d'atelier (abrasif, mastic, apprêt, cartouches) | 30 € forfait | 50 € | 80 € | estimation |
| **Mesure** | UMIK-1 109 € | UMIK-1 + LCR-mètre + pied = 159 € | + DATS V3 = 318,90 € | R2 §5.2, R8 §6.9 ; R7 §8 (« à ne pas économiser ») |
| Port | 20 € + 2 €/enceinte | 25 € + 2 €/enceinte | 40 € + 3 €/enceinte | R7 §2.1 (Soundimports 8,45 €, gratuit dès 199 € ; Audiophonics dès 149 €) ; colis de caissons lourds (estimation) |
| Aléas / rebuts | 5 % du matériel | 5 % | 5 % | R8 hyp. 9 |

### 1.5 AVR et décodeurs retenus

| Classe | AVR neuf éco / médian / ambitieux (R5 §5, R8 §7.1) | AVR occasion éco / médian / ambitieux (R7 §6, R8 §7.2, prix demandés) |
|---|---|---|
| 5 canaux (5.1) | Denon AVC-S670H 499 € / Denon AVR-X1800H 649 € / Denon AVC-X4800H 2 049 € | X1500H 230 € / X2700H 400 € / X4700H 1 150 € |
| 7 canaux (7.1, 7.2, 5.1.2) | X1800H 649 € / AVR-X2900H 990 € / X4800H 2 049 € | X2700H 400 € / X2700H 530 € / X4700H 1 150 € |
| 9 canaux (5.1.4) | Onkyo TX-NR7100 990 € / TX-RZ30 1 390 € / X4800H 2 049 € | AVC-X3700H 687 € / AVR-X4500H 720 € / X4700H 1 150 € |
| 11 canaux (7.1.4, 7.2.4) | X3900H + ampli stéréo 149 € = 1 639 € / X4800H + 149 € = 2 198 € / AVC-X6800H 3 690 € | X3700H + ampli stéréo d'occasion 60 € = 747 € / X4500H + ampli neuf = 869 € / AVC-X6700H 1 900 € |

Ces choix reprennent ceux de R5 §8.1 pour le commerce, ce qui rend la comparaison DIY/commerce homogène : **à configuration et gamme égales, l'AVR est le même**.

**Branche A salon : décodeur du commerce à pré-sorties** (Atmos/DTS:X impossibles à décoder en DIY, R3 §5) :
- économique : AVR d'occasion utilisé comme processeur, 400 € en 5.1-7.2 (Denon X3400H/X3300W ; **présence des pré-sorties à vérifier modèle par modèle**, R4 hyp. 7), 687 € pour 9-11 canaux (AVC-X3700H, pré-sorties 11.2) ;
- médian : miniDSP **Flex HT+** 1 099 € (8 sorties, décodage Atmos ; le 7.2 utilise un Y pour le 2e caisson) ; **Tonewinner AT-200** 1 190 € (7.2.4) au-delà ;
- ambitieux : Denon **AVC-X3900H** neuf 1 490 € utilisé comme processeur (pré-sorties 11.4, recommandé par ASR, R5 §5.3).

### 1.6 Électronique DIY des variantes A et A-PC (assemblage de modules, R4 §2)

| Variante | Économique | Médian | Ambitieux |
|---|---|---|---|
| **A actif** (filtrage actif par DSP, un canal d'ampli par voie ; hauteurs coaxiales gardées en passif) | Wondom **JAB5** (ADAU1701 + 4 × 100 W) 69,90 € par paire d'enceintes 2 voies ; programmateur ICP5 24,75 € ; hauteurs sur un Wondom AA-AB34181 6 canaux 69,90 € ; Mean Well LRS-350-36 49,90 € par 3 cartes + embase 12 € ; temporisation 12,90 €/carte ; boîtier 30 € + 10 €/carte ; interconnexion 40 € | Wondom **JAB6** (ADAU1701 + 4 × 300 W TPA3255) 124,90 € par paire d'enceintes ; ICP5 ; hauteurs sur modules TPA3255 2 canaux 49,90 € ; LRS-350-48 39,90 € par 2 cartes + embase ; temporisation ; boîtier 60 € + 15 €/carte ; interconnexion 60 € | **Hypex NC252MP** (2 × 250 W, alimentation intégrée) 259,95 € pour 2 canaux ; **miniDSP C-DSP 8x12 V2** 594,15 € par 12 sorties ; boîtiers 150 € + 20 €/module ; interconnexion symétrique 100 € |
| **A-PC** (enceintes passives identiques à B, ampli multicanal à entrée USB) | **Wondom GAB8** (USB-C 7.1, 10 × 50 W) 79 € + bloc 24 V 10 A 46,90 € + boîtier 30 € ; bass management dans Equalizer APO (0 €) | Wondom UCM-D2A (USB → 8 sorties) 57,90 € + module 6 × TPA3255 159 € (+ 2 × TPA3255 49,90 € en 7.x) + LRS-350-48 et embase 49,90 € + temporisation + boîtier 60 € + **miniDSP 2x4 HD** 279 € pour les caissons | Behringer UMC1820 169 € + 3 ou 4 × Hypex NC252MP + miniDSP C-DSP 8x12 V2 594,15 € + boîtier 150 € (fiche R8 §9.4) |

Dans les deux variantes A, les **caissons gardent leur plaque d'ampli** (comme en B), pour que les comparaisons portent seulement sur l'électronique des satellites. La plaque DIY est testée comme levier (§6).

Le prix du Wondom GAB8 (79 € TTC, « derniers articles », alimentation 15-30 V vendue à part, aucun DSP ni bass management mentionné) a été revérifié le 04/12/2026 sur la fiche Audiophonics.

---

## 2. Coût unitaire des enceintes (calcul du modèle)

Hors câble HP (compté par configuration), port, atelier, aléas et mesure.

| Poste | F éco | F méd. | F amb. | C éco | C méd. | C amb. | S éco | S méd. | S amb. | H éco | H méd. | H amb. | Caisson éco | Caisson méd. | Caisson amb. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HP | 49,40 | 107,90 | 764,80 | 72,85 | 171,85 | 684,80 | 44,40 | 103,40 | 329,90 | 41,95 | 56,95 | 199,95 | 66,95 | 299,95 | 379,95 |
| Plaque d'ampli | — | — | — | — | — | — | — | — | — | — | — | — | 149,95 | 249,95 | 499,95 |
| Filtre | 25 | 50 | 250 | 30 | 60 | 250 | 12 | 50 | 120 | 6 | 15 | 60 | — | — | — |
| Bois | 15,07 | 18,71 | 121,53 | 18,00 | 22,35 | 64,86 | 9,42 | 12,99 | 32,70 | 7,11 | 8,84 | 21,80 | 31,81 | 41,58 | 125,35 |
| Amortissant | 2 | 5 | 15 | 2 | 5 | 10 | 2 | 5 | 10 | 1 | 2 | 5 | 8 | 15 | 25 |
| Colle, vis, câblage int. | 4 | 6 | 10 | 4 | 6 | 10 | 4 | 6 | 10 | 3 | 5 | 8 | 8 | 10 | 15 |
| Bornier | 2,95 | 10,45 | 20,95 | 2,95 | 10,45 | 20,95 | 2,95 | 10,45 | 20,95 | 1,45 | 2,95 | 10,45 | — | — | — |
| Finition | 8,64 | 18,00 | 122,65 | 10,32 | 21,50 | 65,45 | 5,40 | 12,50 | 33,00 | 4,08 | 8,50 | 22,00 | 18,24 | 40,00 | 126,50 |
| Grille | 0 | 8 | 20 | 0 | 8 | 20 | 0 | 8 | 20 | 12,95 | 15 | 30 | 0 | 10 | 20 |
| Supports | 5 | 20 | 20 | 3 | 5 | 10 | 6 | 12 | 20 | 0 | 0 | 0 | 10 | 15 | 40 |
| **Total unitaire** | **112** | **244** | **1 345** | **143** | **310** | **1 136** | **86** | **220** | **597** | **78** | **114** | **357** | **293** | **681** | **1 232** |

Recoupement avec les fiches R8 §9 : satellite 2 voies 82 / 211 / 571 € (ici S : 86 / 220 / 597 €) ; HP de plafond DIY 72 / 102 / 318 € (ici H, finition incluse : 78 / 114 / 357 €) ; caisson 304 / 686 / 1 179 € (ici 293 / 681 / 1 232 €). Écarts < 10 %.

**Lecture** : dans une enceinte médiane, les HP font 44-55 % du coût, le filtre 20-25 %, bois + finition 13-15 %. En ambitieux, les HP montent à 55-60 % et le filtre 3 voies à ≈ 20 %. Le caisson médian coûte autant que **3 satellites médians** ; sa plaque d'ampli représente 37-51 % de son prix.

---

## 3. Coût total par configuration, variante et gamme

Variantes : **B kit** = enceintes + caissons actifs + câbles + atelier + aléas + port + mesure ; **B + AVR neuf** ; **B + AVR occasion** ; **A actif** = kit sans filtres passifs (sauf hauteurs) + électronique DSP/amplis DIY + décodeur du commerce ; **A-PC** = kit passif + électronique USB multicanal, sans décodeur (n/a dès qu'il y a des hauteurs).

### 3.1 Gamme économique

| Config. | B kit seul | B + AVR neuf | B + AVR occasion | A actif | A-PC |
|---|---|---|---|---|---|
| 5.1 | 1 077 € | 1 576 € | 1 307 € | 1 824 € | 1 232 € |
| 7.1 | 1 269 € | 1 918 € | 1 669 € | 2 157 € | 1 425 € |
| 7.2 | 1 595 € | 2 244 € | 1 995 € | 2 483 € | 1 751 € |
| 5.1.2 | 1 252 € | 1 901 € | 1 652 € | 2 142 € | n/a |
| 5.1.4 | 1 427 € | 2 417 € | 2 114 € | 2 604 € | n/a |
| 7.1.4 | 1 620 € | 3 259 € | 2 367 € | 2 875 € | n/a |
| 7.2.4 | 1 946 € | 3 585 € | 2 693 € | 3 201 € | n/a |

### 3.2 Gamme médiane

| Config. | B kit seul | B + AVR neuf | B + AVR occasion | A actif | A-PC |
|---|---|---|---|---|---|
| 5.1 | 2 354 € | 3 003 € | 2 754 € | 3 972 € | 2 973 € |
| 7.1 | 2 856 € | 3 846 € | 3 386 € | 4 564 € | 3 538 € |
| 7.2 | 3 595 € | 4 585 € | 4 125 € | 5 303 € | 4 276 € |
| 5.1.2 | 2 637 € | 3 627 € | 3 167 € | 4 320 € | n/a |
| 5.1.4 | 2 920 € | 4 310 € | 3 640 € | 4 811 € | n/a |
| 7.1.4 | 3 422 € | 5 620 € | 4 291 € | 5 403 € | n/a |
| 7.2.4 | 4 161 € | 6 359 € | 5 030 € | 6 142 € | n/a |

### 3.3 Gamme ambitieuse

| Config. | B kit seul | B + AVR neuf | B + AVR occasion | A actif | A-PC |
|---|---|---|---|---|---|
| 5.1 | 7 189 € | 9 238 € | 8 339 € | 11 398 € | 8 882 € |
| 7.1 | 8 517 € | 10 566 € | 9 667 € | 13 114 € | 10 470 € |
| 7.2 | 9 845 € | 11 894 € | 10 995 € | 14 442 € | 11 797 € |
| 5.1.2 | 8 021 € | 10 070 € | 9 171 € | 12 510 € | n/a |
| 5.1.4 | 8 852 € | 10 901 € | 10 002 € | 13 621 € | n/a |
| 7.1.4 | 10 180 € | 13 870 € | 12 080 € | 15 337 € | n/a |
| 7.2.4 | 11 508 € | 15 198 € | 13 408 € | 16 665 € | n/a |

### 3.4 Détail poste par poste (B + AVR neuf, 5.1 et 7.2.4)

| Poste | 5.1 éco | 5.1 méd. | 5.1 amb. | 7.2.4 éco | 7.2.4 méd. | 7.2.4 amb. |
|---|---|---|---|---|---|---|
| HP (satellites + caissons) | 327 | 894 | 3 254 | 651 | 1 629 | 5 094 |
| Filtres passifs | 104 | 260 | 990 | 152 | 420 | 1 470 |
| Plaques d'ampli caisson | 150 | 250 | 500 | 300 | 500 | 1 000 |
| Bois | 99 | 127 | 499 | 178 | 230 | 777 |
| Amortissant | 18 | 40 | 85 | 34 | 73 | 150 |
| Colle, vis, inserts, câblage interne | 28 | 40 | 65 | 56 | 82 | 132 |
| Borniers | 15 | 52 | 105 | 26 | 85 | 188 |
| Finitions | 57 | 122 | 503 | 102 | 222 | 784 |
| Grilles | 0 | 50 | 120 | 52 | 136 | 300 |
| Supports, pieds | 35 | 84 | 130 | 57 | 123 | 210 |
| Câble HP (+ fiches) | 14 | 65 | 127 | 37 | 173 | 336 |
| Câble(s) caisson | 15 | 20 | 30 | 30 | 40 | 60 |
| Consommables d'atelier | 30 | 50 | 80 | 30 | 50 | 80 |
| Aléas 5 % | 45 | 103 | 324 | 85 | 188 | 529 |
| Port | 32 | 37 | 58 | 46 | 51 | 79 |
| Mesure | 109 | 159 | 319 | 109 | 159 | 319 |
| **Sous-total kit** | **1 077** | **2 354** | **7 189** | **1 946** | **4 161** | **11 508** |
| AVR neuf | 499 | 649 | 2 049 | 1 639 | 2 198 | 3 690 |
| **Total** | **1 576** | **3 003** | **9 238** | **3 585** | **6 359** | **15 198** |

(Arrondis à l'euro ; les montants exacts au centime sont dans le CSV.)

### 3.5 Répartition du total par grands postes (B + AVR neuf)

| Cas | HP satellites | Caisson(s) HP + plaque | Filtres | Bois + amort. + conso. | Finitions + grilles + supports | Câbles + borniers | Atelier + aléas + port | Mesure | AVR |
|---|---|---|---|---|---|---|---|---|---|
| 5.1 éco (1 576 €) | 17 % | 14 % | 7 % | 9 % | 6 % | 3 % | 7 % | 7 % | **32 %** |
| 5.1 méd. (3 003 €) | 20 % | 18 % | 9 % | 7 % | 9 % | 5 % | 6 % | 5 % | **22 %** |
| 7.2.4 éco (3 585 €) | 14 % | 12 % | 4 % | 7 % | 6 % | 3 % | 4 % | 3 % | **46 %** |
| 7.2.4 méd. (6 359 €) | 16 % | 17 % | 7 % | 6 % | 8 % | 5 % | 5 % | 3 % | **35 %** |
| 7.2.4 amb. (15 198 €) | **29 %** | 12 % | 10 % | 7 % | 9 % | 4 % | 5 % | 2 % | 24 % |

**Lecture** : en gammes économique et médiane, l'AVR est le premier poste (22-46 %), devant les HP des satellites. Il ne recule au 2e rang qu'en gamme ambitieuse. Les caissons (HP + plaque) pèsent 12-18 %, autant que tous les HP des satellites en médian. Le bois, les finitions et les câbles restent chacun sous 10 %.

### 3.6 Détail de l'électronique des variantes A

| Cas | Électronique DIY (modules) | Décodeur | Kit (sans filtres passifs F/C/S) | Total |
|---|---|---|---|---|
| A 5.1 éco | 3 × JAB5 210 + ICP5 25 + alim. 50 + embase 12 + temporisations 39 + boîtier 60 + câbles 40 = **435 €** | AVR occ. à pré-sorties 400 € | 989 € | 1 824 € |
| A 5.1 méd. | 3 × JAB6 375 + ICP5 25 + 2 alim. 80 + embases 24 + temporisations 39 + boîtier 105 + câbles 60 = **707 €** | Flex HT+ 1 099 € | 2 166 € | 3 972 € |
| A 5.1 amb. | 7 × NC252MP 1 820 + 2 × C-DSP 8x12 1 188 + boîtiers 440 + câbles 100 = **3 548 €** | X3900H 1 490 € | 6 360 € | 11 398 € |
| A 7.1.4 éco | 4 × JAB5 280 + ICP5 + AB34181 (hauteurs) 70 + 2 alim. 100 + … = **670 €** | X3700H occ. 687 € | 1 519 € | 2 875 € |
| A 7.1.4 méd. | 4 × JAB6 500 + 2 × TPA3255 (hauteurs) 100 + 3 alim. 120 + … = **1 041 €** | Tonewinner AT-200 1 190 € | 3 172 € | 5 403 € |
| A 7.2.4 amb. | 11 × NC252MP 2 859 + 2 × C-DSP 1 188 + boîtiers 520 + câbles 100 = **4 668 €** | X3900H 1 490 € | 10 507 € | 16 665 € |

**Ce que coûte le passage en actif** (A − B neuf, même gamme) : on retire les filtres passifs F/C/S (−104 à −1 410 €) et on ajoute des canaux d'ampli et de DSP (+435 à +4 670 €) et un câblage multiconducteur (+20 à +150 €).

| Config. | Éco | Médian | Ambitieux |
|---|---|---|---|
| 5.1 | +248 € (+16 %) | +969 € (+32 %) | +2 160 € (+23 %) |
| 7.1 | +239 € (+12 %) | +718 € (+19 %) | +2 548 € (+24 %) |
| 5.1.2 | +241 € (+13 %) | +693 € (+19 %) | +2 440 € (+24 %) |
| 7.1.4 | −384 € (−12 %) | −217 € (−4 %) | +1 467 € (+11 %) |
| 7.2.4 | −384 € (−11 %) | −217 € (−3 %) | +1 467 € (+10 %) |

En 7.x.4, A est moins cher que B neuf **seulement parce que le décodeur retenu est d'occasion (éco) ou chinois à diffusion limitée (médian)** ; face à B + AVR d'occasion, A reste plus cher (+508 € éco, +1 112 € médian en 7.2.4). L'actif « paie » une meilleure maîtrise du filtrage (pentes, retards, égalisation par voie, R3 §2.3), pas une économie.

### 3.7 Variante A-PC : chaîne de décodage et limites

| Étape | Ce qui se passe | Limite |
|---|---|---|
| Lecture | le lecteur logiciel (VLC, MPC-HC, Kodi) décode Dolby TrueHD / DTS-HD MA et sort du **LPCM 7.1** ; les jeux mixent nativement en 5.1/7.1 PCM | les métadonnées **Atmos et DTS:X sont ignorées** : seul le « lit » 7.1 est joué (R3 §4.1, à vérifier selon le lecteur) |
| Windows | déclarer « 5.1 » ou « 7.1 » dans le panneau Son ; Windows ne sort **pas plus de 8 canaux PCM** | « Dolby Atmos for home theater » n'existe que vers un appareil **HDMI Atmos** (AVR, barre) ; Windows Sonic est réservé au casque (R3 §5.3) |
| Transport | USB (GAB8, UCM-D2A, UMC1820) vers l'ampli multicanal | vérifier que le pilote expose 8 canaux WDM (UMC1820, R3 §4.1) |
| Gestion du grave | **à faire soi-même** : Equalizer APO (gratuit), ou miniDSP 2x4 HD pour les caissons | point le plus souvent oublié d'un 5.1 PC DIY (R3, R4) |
| Hauteurs .2 / .4 | **impossibles** en natif | il faut PC → HDMI → AVR ou processeur Atmos : la configuration devient B (ou A salon) avec le PC comme source |

Électronique A-PC chiffrée : **156 €** (éco, 5.1 à 7.2), **619-682 €** (médian), **1 693-1 953 €** (ambitieux). Variante relevée par R4 : un **AVR 7.1 d'occasion non Atmos (110-200 €)** relié en HDMI fait le décodage, le bass management, la correction et l'amplification. Avec un AVR à 150 €, un 5.1 éco revient à 1 227 € (contre 1 232 € avec le GAB8) et un 5.1 médian à 2 504 € (contre 2 973 €). Ce n'est plus un « système préamplifié » au sens strict, mais l'option pèse sur le calcul (R4 §2.2).

---

## 4. Coût marginal des canaux

### 4.1 Effet de la structure (B + AVR neuf, écart par rapport au 5.1 de même gamme)

| Config. | Éco | Médian | Ambitieux |
|---|---|---|---|
| 5.1 | 1 576 € (réf.) | 3 003 € (réf.) | 9 238 € (réf.) |
| 7.1 | +343 € (+22 %) | +843 € (+28 %) | +1 328 € (+14 %) |
| 7.2 | +668 € (+42 %) | +1 582 € (+53 %) | +2 655 € (+29 %) |
| 5.1.2 | +325 € (+21 %) | +624 € (+21 %) | +832 € (+9 %) |
| 5.1.4 | +842 € (+53 %) | +1 307 € (+44 %) | +1 663 € (+18 %) |
| 7.1.4 | +1 684 € (+107 %) | +2 617 € (+87 %) | +4 632 € (+50 %) |
| 7.2.4 | +2 009 € (+128 %) | +3 356 € (+112 %) | +5 960 € (+65 %) |

Même tableau en kit seul (sans AVR) : 7.2.4 = +81 % (éco), +77 % (médian), +60 % (ambitieux) par rapport au 5.1. **L'AVR amplifie l'effet du nombre de canaux** : en éco, il fait passer le surcoût du 7.2.4 de +81 % à +128 %.

### 4.2 Décomposition des sauts (gamme médiane, AVR neuf)

| Saut | Enceintes ajoutées (kit) | Saut d'AVR | Total |
|---|---|---|---|
| 5.1 → 7.1 (+2 arrières) | +502 € | +341 € (649 → 990) | +843 € |
| 7.1 → 7.2 (+1 caisson) | +739 € | 0 € | +739 € |
| 5.1 → 5.1.2 (+2 hauteurs) | +283 € | +341 € | +624 € |
| 5.1.2 → 5.1.4 (+2 hauteurs) | +283 € | +400 € (990 → 1 390) | +683 € |
| 7.1 → 7.1.4 (+4 hauteurs) | +566 € | **+1 208 €** (990 → 2 198) | +1 774 € |
| 7.1.4 → 7.2.4 (+1 caisson) | +739 € | 0 € | +739 € |

**À retenir** : une paire de hauteurs DIY coûte ≈ 250-290 € en médian (≈ 160 € en éco), mais **le passage à 11 canaux d'AVR coûte 1 000-1 640 €** selon la gamme : c'est le saut le plus cher du modèle, comme dans le commerce (R5 §5.2). Le 2e caisson coûte un caisson entier (≈ 330 € éco, 740 € médian, 1 300 € ambitieux) sans changer d'AVR, à condition que l'AVR ait deux sorties caisson (vrai pour tous les AVR retenus).

---

## 5. Analyse de sensibilité

### 5.1 Méthode

On fait varier **un paramètre à la fois** autour de deux cas de référence en gamme médiane, branche B + AVR neuf :
- **Réf. 1 : 5.1.2 médian = 3 627 €** ;
- **Réf. 2 : 7.2.4 médian = 6 359 €**.

« Gamme HP » = archétype complet (HP + filtre associé + surface du coffret) ; les taux de bois et de finition restent médians.

### 5.2 Résultats

| # | Levier (variation) | Réf. 1 : 5.1.2 (3 627 €) | Réf. 2 : 7.2.4 (6 359 €) |
|---|---|---|---|
| 1 | **Gamme HP + filtres de tous les satellites → ambitieux** | **+4 009 € (+111 %)** | **+5 187 € (+82 %)** |
| 2 | Gamme HP + filtres de tous les satellites → économique | −738 € (−20 %) | −1 067 € (−17 %) |
| 3 | **Gamme LCR seule → ambitieux** (colonnes et centrale 3 voies) | +2 212 € (+61 %) | +2 212 € (+35 %) |
| 4 | Gamme LCR seule → économique | −325 € (−9 %) | −325 € (−5 %) |
| 5 | **Gamme de l'AVR → ambitieux** (X4800H / X6800H) | +1 059 € (+29 %) | +1 492 € (+23 %) |
| 6 | Gamme de l'AVR → économique (X1800H / X3900H + ampli) | −341 € (−9 %) | −559 € (−9 %) |
| 7 | **AVR neuf → occasion** (X2700H / X4500H + ampli) | −460 € (−13 %) | **−1 329 € (−21 %)** |
| 8 | Promotion −15 % sur l'AVR neuf (Black Friday, R7 §2.4) | −148 € (−4 %) | −330 € (−5 %) |
| 9 | **Gamme des caissons → ambitieux** (38 cm + Hypex FA501) | +436 € (+12 %) | +873 € (+14 %) |
| 10 | Gamme des caissons → économique (PCS12 + SPA100-D) | −379 € (−10 %) | −758 € (−12 %) |
| 11 | **2e caisson** (7.1 → 7.2 ; 7.1.4 → 7.2.4) | +739 € (+19 % du 7.1) | +739 € (+13 % du 7.1.4) |
| 12 | **Actif (DSP + amplis par voie + processeur) au lieu de passif + AVR** | +693 € (+19 %) | −217 € (−3 %) |
| 13 | LCR en 3 voies au lieu de 2 voies (médium + filtre 3 voies + coffret plus grand) | +431 € (+12 %) | +431 € (+7 %) |
| 14 | Finitions → placage (55 €/m²) | +176 € (+5 %) | +279 € (+4 %) |
| 15 | Finitions → peinture simple (12 €/m²) | −76 € (−2 %) | −121 € (−2 %) |
| 16 | Bois → contreplaqué feuillus | +167 € (+5 %) | +265 € (+4 %) |
| 17 | Bois → MDF plaque entière | −30 € (−1 %) | −47 € (−1 %) |
| 18 | Plaque(s) de caisson DIY (TPA3255 PBTL + ADAU1701 + Mean Well, 150 € au lieu de 250 €) | −105 € (−3 %) | −210 € (−3 %) |
| 19 | Hauteurs encastrables du commerce (Dayton ME620C 98 €) au lieu du coaxial DIY | −28 € (−1 %) | −56 € (−1 %) |
| 20 | Câble encastrable FRNC au lieu de câble standard | +80 € (+2 %) | +137 € (+2 %) |
| 21 | Sans micro de mesure (**déconseillé**, R7 §8) | −159 € (−4 %) | −159 € (−3 %) |

Leviers hors des deux références :

| Levier | Effet | Base |
|---|---|---|
| Nombre de canaux 5.1 → 7.2.4 (même gamme, AVR neuf) | +2 009 € (+128 %) éco ; +3 356 € (+112 %) médian ; +5 960 € (+65 %) ambitieux | §4.1 |
| Gamme globale médian → ambitieux (tout : HP, bois, finitions, mesure, AVR) | 5.1 : +6 235 € (×3,1) ; 7.2.4 : +8 839 € (×2,4) | §3 |
| Gamme globale médian → économique | 5.1 : −1 427 € (−48 %) ; 7.2.4 : −2 774 € (−44 %) | §3 |
| Stratégie mixte : LCR médian, surround et hauteurs économiques (R7 §3.1) | 5.1 : −185 € (−6 %) ; 7.1.4 / 7.2.4 : −460 € (−7-8 %) | modèle |
| Projet « optimisé » : stratégie mixte + MDF plaque entière + peinture + AVR d'occasion + plaques de caisson DIY | 5.1 : 2 373 € (−21 % vs médian neuf) ; 5.1.2 : 2 728 € (−25 %) ; 7.2.4 : **4 195 € (−34 %)** ; −72 à −74 % vs ambitieux neuf | modèle |
| A-PC : modules USB + DSP au lieu d'un AVR 7.1 d'occasion non Atmos (150 €) | +5 € en éco ; +469 € en médian (5.1) | §3.7 |
| Électronique A actif : modules chinois (JAB6) au lieu d'Hypex + miniDSP (même enceintes) | 7.2.4 : 1 041 € contre 4 668 € (−3 627 €) | §3.6 |

### 5.3 Classement des leviers (amplitude maximale en € sur les références)

| Rang | Paramètre | Amplitude | Nature |
|---|---|---|---|
| 1 | **Gamme des HP** (et des filtres qui vont avec) | −1 070 à +5 190 € ; jusqu'à ×2 sur le total | choix technique |
| 2 | **Nombre de canaux** (et la classe d'AVR qu'il impose) | +2 000 à +5 960 € du 5.1 au 7.2.4 | choix de configuration |
| 3 | **AVR / décodeur** : gamme, neuf ou occasion | −1 330 à +1 490 € ; 22-46 % du total | choix d'achat |
| 4 | Gamme et nombre des caissons | −760 à +870 € par changement de gamme ; +740 € par caisson médian | choix technique et de configuration |
| 5 | Actif ou passif | −380 à +2 550 € selon la gamme et la configuration | choix d'architecture |
| 6 | Nombre de voies des LCR (2 ou 3) | +430 € en médian | choix technique |
| 7 | Finitions | −120 à +280 € (médian) ; jusqu'à ≈ 800 € en ambitieux | choix esthétique |
| 8 | Bois | −50 à +270 € | choix matériau |
| 9 | Électronique DIY ou achetée (plaque caisson, A-PC) | −100 à −470 € | choix faire/acheter |
| 10 | Câbles, borniers, hauteurs DIY ou du commerce, port | < 150 € chacun | détail |

### 5.4 Les paramètres dominants

1. **La gamme des haut-parleurs.** C'est le seul levier qui peut doubler le total. Il agit surtout par les LCR : passer les seules frontales et la centrale en 3 voies ambitieuses ajoute 2 212 €, autant que tout un kit médian 5.1. Le passage médian → économique ne rapporte que 17-20 %, car les autres postes (AVR, caissons, mesure) ne baissent pas.
2. **Le poste AVR/décodeur, piloté par le nombre de canaux.** Le saut de 7 à 11 canaux (+1 200 à +1 640 €) coûte deux à trois fois plus que les 4 hauteurs elles-mêmes. Neuf ou occasion fait varier le total de 13-28 %. En branche A, le décodeur reste incompressible dès qu'il y a de l'Atmos (R3 §5.2).
3. **Les caissons** (gamme et nombre). Un caisson médian vaut 680 €, la moitié de l'écart entre un 7.1 et un 7.1.4. C'est le seul poste où l'électronique (plaque) est incluse même en branche B.

Les postes « artisanaux » (bois, colle, finitions, borniers, câbles, port) totalisent 15-25 % du total, mais **aucun d'eux, pris seul, ne dépasse 5 %**. Les économiser rapporte peu ; R7 §8 rappelle que certains ne doivent pas l'être (mesure, rigidité, sécurité 230 V).

---

## 6. Comparaison avec le commerce équivalent (R5)

### 6.1 Méthode

- Lignes du commerce (R5 §8.2, Son-Vidéo 04/12/2026) : **économique ↔ E1 Polk Monitor XT et E2 Klipsch Reference R** ; **médian ↔ M2 Klipsch RP II et M1 KEF Q Meta** ; **ambitieux ↔ H2 Focal Aria Evo X et H1 KEF R Meta**. 7.2 et 5.1.4 recalculés avec les mêmes prix unitaires.
- Le commerce exclut câbles et supports : on ajoute **+5 %** (R5 §8.1 : 3-8 %, estimation). Le DIY inclut en plus la mesure (109-319 €), absente du commerce.
- Même AVR des deux côtés (R5 §8.1 = §1.5 ci-dessus) : l'écart système est donc l'écart enceintes.
- **L'équivalence de qualité n'est pas démontrée** : elle suppose une conception publiée et mesurée, reproduite à l'identique (R6 §7). En gamme économique, R6 montre qu'un kit d'entrée de gamme peut faire **moins bien** qu'une enceinte du commerce moins chère.

### 6.2 Résultats

| Config. | Gamme | DIY kit seul | Commerce enceintes (+5 %) | Économie sur les enceintes | DIY + AVR neuf | Commerce + même AVR | Économie système |
|---|---|---|---|---|---|---|---|
| 5.1 | éco | 1 077 € | 1 113-1 950 € | 36-873 € (3-45 %) | 1 576 € | 1 612-2 449 € | 2-36 % |
| 5.1 | méd. | 2 354 € | 3 423-3 859 € | **1 069-1 505 € (31-39 %)** | 3 003 € | 4 072-4 508 € | **26-33 %** |
| 5.1 | amb. | 7 189 € | 7 021-11 579 € | −168 à 4 390 € (−2 à 38 %) | 9 238 € | 9 070-13 628 € | −2 à 32 % |
| 7.1 | éco | 1 269 € | 1 302-2 264 € | 33-995 € (3-44 %) | 1 918 € | 1 951-2 913 € | 2-34 % |
| 7.1 | méd. | 2 856 € | 4 148-4 435 € | 1 291-1 579 € (31-36 %) | 3 846 € | 5 138-5 425 € | 25-29 % |
| 7.1 | amb. | 8 517 € | 8 271-14 089 € | −246 à 5 572 € (−3 à 40 %) | 10 566 € | 10 320-16 138 € | −2 à 35 % |
| 7.2 | éco | 1 595 € | 1 648-2 578 € | 54-983 € (3-38 %) | 2 244 € | 2 298-3 227 € | 2-30 % |
| 7.2 | méd. | 3 595 € | 4 767-5 222 € | 1 172-1 627 € (25-31 %) | 4 585 € | 5 757-6 212 € | 20-26 % |
| 7.2 | amb. | 9 845 € | 9 320-15 663 € | −525 à 5 818 € (−6 à 37 %) | 11 894 € | 11 369-17 712 € | −5 à 33 % |
| 5.1.2 | éco | 1 252 € | 1 323-2 359 € | 71-1 107 € (5-47 %) | 1 901 € | 1 972-3 008 € | 4-37 % |
| 5.1.2 | méd. | 2 637 € | 4 148-4 592 € | **1 511-1 955 € (36-43 %)** | 3 627 € | 5 138-5 582 € | 29-35 % |
| 5.1.2 | amb. | 8 021 € | 7 481-13 354 € | −539 à 5 333 € (−7 à 40 %) | 10 070 € | 9 530-15 403 € | −6 à 35 % |
| 5.1.4 | éco | 1 427 € | 1 533-2 769 € | 106-1 341 € (7-48 %) | 2 417 € | 2 523-3 759 € | 4-36 % |
| 5.1.4 | méd. | 2 920 € | 4 872-5 325 € | **1 952-2 405 € (40-45 %)** | 4 310 € | 6 262-6 715 € | 31-36 % |
| 5.1.4 | amb. | 8 852 € | 7 941-15 128 € | −911 à 6 276 € (−11 à 41 %) | 10 901 € | 9 990-17 177 € | −9 à 37 % |
| 7.1.4 | éco | 1 620 € | 1 722-3 083 € | 102-1 463 € (6-47 %) | 3 259 € | 3 361-4 722 € | 3-31 % |
| 7.1.4 | méd. | 3 422 € | 5 596-5 901 € | 2 174-2 479 € (39-42 %) | 5 620 € | 7 794-8 099 € | 28-31 % |
| 7.1.4 | amb. | 10 180 € | 9 191-17 638 € | −989 à 7 458 € (−11 à 42 %) | 13 870 € | 12 881-21 328 € | −8 à 35 % |
| 7.2.4 | éco | 1 946 € | 2 068-3 397 € | 123-1 451 € (6-43 %) | 3 585 € | 3 708-5 036 € | 3-29 % |
| 7.2.4 | méd. | 4 161 € | 6 216-6 687 € | **2 055-2 527 € (33-38 %)** | 6 359 € | 8 414-8 885 € | **24-28 %** |
| 7.2.4 | amb. | 11 508 € | 10 240-19 212 € | −1 268 à 7 704 € (−12 à 40 %) | 15 198 € | 13 930-22 902 € | −9 à 34 % |

Packs réels de contrôle (R5 §8.5) : Klipsch 605FA 5.1.2 2 420 € et 5.1.4 2 790 € (modules Atmos intégrés aux colonnes) se situent entre le DIY éco et le DIY médian ; Focal Sib Evo 5.1.2 à 790 € (satellites 10-13 cm) est sous le DIY éco, dans une catégorie inférieure.

### 6.3 Branche A et A-PC face au commerce

| Repère commerce (R5 §3-4) | Prix | Équivalent DIY du modèle | Commentaire |
|---|---|---|---|
| Logitech Z906 (5.1 PC, THX, décodeur DD/DTS) | 280-380 € | A-PC 5.1 éco « bureau » (5 satellites 13 cm + caisson 30 cm + GAB8) : **1 123 €** (1 014 € sans micro) | le DIY n'est **pas** compétitif en prix ; il vise une autre catégorie (HP hi-fi, caisson 30 cm) qui n'existe pas dans le commerce PC |
| SteelSeries Arena 9 / Teufel Consono 35 Concept Surround | ≈ 450-600 € | idem | idem |
| Barres de son Atmos 5.1.4 à 11.1.4 | 379-1 199 € ; pack Sonos Arc Ultra + Sub 4 + 2 Era 300 : 2 786 € | B 5.1.4 éco + AVR neuf 2 417 € ; médian 4 310 € | hauteurs virtuelles ou réfléchies dans les barres (R5 §4) ; plancher psychologique que le DIY doit justifier |
| 5.1 / 7.1 actifs hi-fi raccordables à un PC | **pas d'offre identifiée** (R5 §3) | A-PC médian 2 973-4 276 € ; A actif 3 972-5 303 € | pas de comparaison directe possible : c'est la niche de la branche A |
| Ampli 7 canaux de marque (Emotiva BasX A7) | ≈ 1 000 € (899 £, R3) | électronique A-PC médian 7.1 : 682 € ; A actif médian 7.1 : 860 € (+ décodeur) | le DIY de modules fait gagner 30-50 % sur l'ampli, mais pas sur le décodeur (R4 §2.2) |

### 6.4 Économies réalistes

- **Gamme médiane (cas le plus robuste)** : 1 070-2 530 € d'économie sur les enceintes (25-45 %), soit **20-36 % du système complet**. C'est la zone où R6 situe le meilleur rapport (HP SB Acoustics/Dayton RS face à des enceintes à 1 000-2 500 €/paire), à condition de reproduire une conception mesurée.
- **Gamme économique** : l'économie va de quasi nulle (face au Polk XT, −3 à −7 %) à 40-48 % (face au Klipsch R). R6 indique que sous ≈ 300 €/paire le DIY n'est ni moins cher ni meilleur : l'économie face à E1 est **dans la marge d'erreur du modèle**.
- **Gamme ambitieuse** : le DIY coûte à peu près le prix de la ligne Focal Aria Evo X (−12 % à +7 % selon la configuration) et 34-42 % de moins que la ligne KEF R Meta. Le modèle ambitieux combine des HP Satori/Revelator, des filtres 3 voies à 250 €, du contreplaqué plaqué et un AVR haut de gamme : **à ce niveau, le DIY vise la performance, pas l'économie**.
- **Combinaisons** : le projet « optimisé » 7.2.4 (LCR médian, surround et hauteurs éco, peinture, MDF plaque entière, AVR d'occasion, plaques DIY) revient à **4 195 €**, soit **−50 %** face au système M2 commerce + AVR neuf (8 414 €). C'est cohérent avec l'ordre de grandeur de R7 §7 (−40 à −55 % face à un projet « tout neuf, haut de gamme »), avec une qualité à valider par la mesure.

### 6.5 Temps de fabrication et valeur de l'heure (estimation)

Hypothèses (R2 §7, R4 §2.1, estimation) : enceinte 2 voies ≈ 8 h (menuiserie 4 h, finition 3 h, filtre 1,5 h) ; colonne 3 voies ≈ 14 h ; centrale ≈ 9 h ; hauteur en applique ≈ 4 h ; caisson ≈ 10 h ; installation, mesure et réglage 10-15 h ; variante A actif : +15 h de montage et +15 h de programmation SigmaStudio ; A-PC : +5 h.

| Cas | Temps estimé | Économie face au commerce (enceintes) | Valeur implicite de l'heure |
|---|---|---|---|
| 5.1 éco | ≈ 60 h | 36-873 € | ≈ 1-15 €/h |
| 5.1 médian | ≈ 60 h | 1 069-1 505 € | ≈ 18-25 €/h |
| 7.2.4 médian | ≈ 110 h | 2 055-2 527 € | ≈ 19-23 €/h |
| 5.1 ambitieux | ≈ 80 h | −168 à 4 390 € | ≈ −2 à 55 €/h |
| 7.2.4 médian, variante A actif | ≈ 140 h | — (pas d'équivalent commerce) | — |

---

## 7. Lecture transversale (sans orientation)

| Question | Réponse du modèle |
|---|---|
| Qu'est-ce qui fait le plus varier le coût ? | la gamme des HP (surtout LCR), puis le nombre de canaux via l'AVR, puis l'AVR neuf/occasion et les caissons |
| Où le DIY fait-il économiser ? | sur les enceintes de gamme médiane (25-45 %) ; sur l'électronique, seulement par l'assemblage de modules et l'occasion (R4) |
| Où ne fait-il pas économiser ? | sur le décodeur Atmos (incompressible) ; en entrée de gamme face aux packs optimisés ; en ambitieux face à Focal Aria Evo X |
| Combien coûte l'Atmos ? | 4 hauteurs DIY ≈ 320-1 430 € selon la gamme ; le surcoût réel vient de l'AVR 9-11 canaux (+340 à +1 640 €) |
| Actif ou passif ? | actif +12 à +32 % en 5.x ; à parité en 7.x.4 éco/médian avec un processeur d'occasion ou chinois ; gain en maîtrise du filtrage, pas en prix |
| A-PC ? | électronique très bon marché (156 € éco), mais limitée au 7.1 LPCM ; un AVR 7.1 d'occasion fait la même chose pour le même prix |

---

## Hypothèses et incertitudes

1. **Archétypes non conçus** : les HP, volumes et filtres sont des exemples de prix (R8 §9). Une conception publiée réelle peut demander d'autres HP (± 20-30 % sur le poste HP) et un filtre plus ou moins riche (R3 : 6 à 25 composants).
2. **Prix HP** : quasi tous de Soundimports (NL) ; écart de 0-10 % avec Audiophonics (R8 hyp. 1). Plusieurs références sont en rupture ou en fin de série (R7 hyp. 5 ; GAB8 « derniers articles »).
3. **Prix « médians » des postes secondaires** (finitions au m², consommables d'atelier, port, boîtiers d'électronique, interconnexions, supports DIY) : **estimations** reprises de R7/R8 ou de l'auteur.
4. **AVR d'occasion** : prix **demandés** (HifiShark, Leboncoin), 5-15 % au-dessus des prix de vente réels ; pas de garantie ; présence des **pré-sorties** des modèles utilisés comme processeurs en branche A éco (X3400H, X3300W) **non vérifiée**.
5. **Décodeurs de la branche A** : miniDSP Flex HT+ annoncé en novembre 2026 (prix et disponibilité UE à confirmer) ; Tonewinner AT-200 : diffusion et SAV limités (R5) ; Tide16 (4 599,95 €) non retenu, ce qui minore le coût de A ambitieux si l'on vise un processeur dédié.
6. **Électronique A** : l'architecture « JAB5/JAB6 par paire d'enceintes » suppose que l'ADAU1701 (2 entrées, 4 sorties) suffit au filtre 2 voies, ce que R3 indique ; le nombre exact de cartes dépend du câblage retenu. Les hauteurs restent en filtre passif. Les caissons gardent leur plaque.
7. **Équivalence avec le commerce** : supposée par niveau de gamme, **non démontrée** par des mesures pour les archétypes chiffrés (R6 §4-5) ; les prix commerce sont ceux d'une période de promotion (R5 hyp. 1) : hors promotion, l'économie DIY serait plus forte de 5-20 %.
8. **Commerce + 5 % d'accessoires** : estimation (R5 : 3-8 %).
9. **Pièce type** : un salon plus petit (< 20 m²) rend le 7.x peu utile (R1) ; une salle dédiée justifie 2 caissons et des caissons plus gros. Les coûts d'encastrement (plafond, gaines, plâtrerie) ne sont pas chiffrés.
10. **Temps de fabrication** : estimations d'ordre de grandeur ; aucune valeur monétaire du temps n'est intégrée aux totaux.
11. **Additivité** : les leviers du §5 ne sont pas strictement additifs (ex. gamme HP et finitions agissent sur les mêmes surfaces) ; les combinaisons du §5.2 sont calculées directement par le modèle, pas par addition.
12. **Recherches web** : le quota de recherche de la session était épuisé au moment de cette synthèse ; aucune nouvelle source n'a pu être ajoutée par moteur de recherche. Seule la fiche du Wondom GAB8 a été relue directement (WebFetch).

---

## Sources

**Rapports du projet (consultés le 04/12/2026)** : `01-recherches/R1-fondamentaux-roles-placement.md` (compositions, puissances, intérêt du 2e caisson) ; `R2-conception-mecanique-acoustique.md` (volumes, surfaces de panneaux, temps de fabrication, mesure) ; `R3-electronique-filtrage-amplification-decodage.md` (coûts des filtres, DSP, amplis, chaîne PC, décodage Atmos) ; `R4-electronique-faire-acheter-recuperer.md` (assemblage de modules, AVR d'occasion en branche A) ; `R5-marche-commerce.md` (prix du commerce, AVR, tableaux §8) ; `R6-referentiel-diy-positionnement.md` (ratios DIY/commerce, verdict qualité) ; `R7-leviers-reduction-couts.md` (MDF plaque entière, AVR d'occasion, promotions, à ne pas économiser) ; `R8-base-prix-bom.md` (base de prix, fiches §9).

**Sources primaires reprises par les rapports (consultées le 04/12/2026)** :
- Soundimports, catégories HP, filtres, accessoires, électronique : https://www.soundimports.eu/en/audio-components/ ; livraison : https://www.soundimports.eu/en/service/shipping-returns/
- Audiophonics, modules et AVR/processeurs : https://www.audiophonics.fr/fr/modules-amplificateurs-c-415.html ; Wondom GAB8 (revérifié le 04/12/2026 : 79,00 € TTC, derniers articles, alimentation 15-30 V vendue séparément) : https://www.audiophonics.fr/fr/modules-amplificateurs/wondom-gab8-p-18755.html
- Castorama, panneaux et consommables : https://www.castorama.fr/panneau-en-mdf-bois-brut-ep-18-mm-1600x800-mm/3663449007077_CAFR.prd
- Brico Dépôt, MDF 18 mm 2 440 × 1 220 : https://www.bricodepot.fr/p/3663602839613/panneau-de-fibres-de-bois-mdf-l-2-44-m-x-l-1-22-m-x-ep-18-mm
- Thomann, câbles et Behringer UMC1820 : https://www.thomann.fr/behringer_umc1820.htm
- Son-Vidéo, amplis home-cinéma : https://www.son-video.com/rayon/haute-fidelite/amplificateurs/amplis-home-cinema
- HifiShark, Denon AVR-X3700H et X2700H : https://www.hifishark.com/model/denon-avr-x-3700-h ; https://www.hifishark.com/model/denon-avr-x-2700-h
- Leboncoin, recherche AVR Denon Atmos : https://www.leboncoin.fr/recherche?text=ampli%20home%20cinema%20atmos%20denon
- on-mag, miniDSP Flex HT+ / HTx+ (17/11/2026) : https://on-mag.fr/index.php/multiroom/news/29180-minidsp-flex-ht-et-htx-deux-nouveaux-processeurs-compacts-dolby-atmos-et-dts-x-sur-8-canaux

**Modèle** : script Python (scratchpad de session, non versionné) ; résultats complets au centime : `02-synthese/S1-modele-couts.csv` (séparateur « ; », une ligne par configuration × gamme × variante, colonnes = postes).

## Sources bloquées

| Source | Problème | Donnée manquante |
|---|---|---|
| WebSearch | quota de recherches épuisé au début de S1 | recoupements de prix (NX3000D, Visaton DL 18/2, AVR à pré-sorties d'occasion) |
| Thomann, fiche Behringer NX3000D (https://www.thomann.fr/behringer_nx3000d.htm) | HTTP 404 le 04/12/2026 | confirmation du prix de 315 € (R7), non utilisé dans les totaux |
| Rappel des sources bloquées des rapports R1-R8 | voir chaque rapport | prix d'occasion réalisés (eBay), grands panneaux MDF en négoce, prix Tide16 en euros |
