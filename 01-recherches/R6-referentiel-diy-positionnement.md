# R6 — Référentiel DIY existant et positionnement qualité face au commerce

*Rapport intermédiaire, étude de faisabilité « Système d'enceintes home-cinéma DIY ». Rédigé et sources consultées le 4 décembre 2026. Marché de référence : France/UE, prix TTC sauf mention contraire. Les prix en dollars sont des prix US hors taxes, donnés pour comparaison ; toute conversion est une **estimation** (1 $ ≈ 0,85–0,95 €, hors port, TVA et douane).*

---

## Résumé (≤ 10 lignes)

1. L'offre DIY accessible depuis la France est large : environ **540 kits** dans la base de Lautsprechershop (DE), dont une trentaine étiquetés « home-cinéma » et 47 caissons, plus environ 210 kits de filtres Troels Gravesen chez Jantzen Audio (DK/PL), les kits SB Acoustics, CSS, Visaton, Seas et Parts Express revendus par Soundimports (NL), et les kits Atohm, Dayton et Purifi chez Audiophonics (FR).
2. Les kits **centrale** et **caisson** existent, documentés (Troels : Discovery Center, SEAS Center, TL Center ; Lautsprechershop : La Belle Center, Aria MHT Center, El Centro ; caissons Atohm Rafale, Wavecor, Visaton). Il n'existe **presque aucun kit dédié Atmos** : en pratique, on prend de petits satellites (ou des coaxiaux) en applique, ou des HP encastrables du commerce (Visaton DL 13/2–18/2 à environ 46–55 € pièce).
3. Les mesures indépendantes (Klippel NFS d'Erin's Audio Corner, Stereophile, Audioholics) montrent que des conceptions DIY éprouvées (Philharmonic BMR, DIYSG HTM-12, CSS SDX12, Linkwitz LXmini) atteignent un niveau de performance de **haut de gamme**. À l'inverse, un kit d'entrée de gamme (Overnight Sensations) fait **moins bien** qu'une enceinte du commerce moins chère (Neumi BS5).
4. Le ratio coût DIY / prix public dépend surtout du **mode d'achat** : HP et composants bruts selon une conception publiée ≈ **15–35 %** du prix public d'une enceinte équivalente ; kit complet de marque ≈ **40–70 %** (Atohm Eurus E-5 contre GT1-HD ≈ 0,6–0,67 ; Philharmonic kit contre fini ≈ 0,4–0,6) ; caissons ≈ **65–85 %** à prix égal, mais avec plus de performance ; entrée de gamme sous 300 €/paire ≈ **≥ 100 %**, le DIY n'y est pas rentable.
5. Verdict : un DIY peut **approcher, voire égaler acoustiquement** des enceintes du commerce à 2 000–5 000 €/paire, à condition de reproduire **à l'identique** une conception mesurée et publiée, de la vérifier par une mesure, et d'accepter une finition, une revente et une garantie moindres. Concevoir soi-même le filtre sans expérience fait perdre l'essentiel de cet avantage.

---

## 1. Panorama des sources de kits et de conceptions accessibles en Europe

### 1.1 Typologie

| Type d'offre | Ce qui est fourni | Exemples | Effort / risque pour le porteur |
|---|---|---|---|
| **Conception gratuite** (plans + schéma de filtre) | rien, on achète tout séparément | Speaker Design Works, Troels Gravesen (articles), Paul Carmody, HiFi Compass, Seas (fiches de conception), projets HCFR | achats multiples ; reproduction fidèle à assurer |
| **Kit « composants »** (HP + filtre monté ou en vrac, sans coffret) | HP, filtre, bornier, parfois amortissant | Lautsprechershop, Jantzen (kits Troels), Audiophonics (Atohm, Dayton BR-1), Soundimports (« components packs » Seas, Visaton) | menuiserie et finition à faire |
| **Kit complet avec coffret en kit (flat-pack)** | idem + panneaux prédécoupés (souvent CNC) | Parts Express (knock-down cabinets), SB Acoustics (ARA, ARYA, RINJANI), CSS Criton, HiVi Swan DIY | collage, finition ; risque faible |
| **Kit avec coffret fini (« Fertiggehäuse »)** | tout, coffret assemblé | Lautsprechershop (option « fertig »), AOS (eBay.de) | quasi nul ; peu d'économie |
| **Kit « actif »** (avec module ampli/DSP) | HP + module Hypex/Wondom/plaque ampli | Lautsprechershop (« aktiv », Hypex FusionAmp), Jantzen (« Semi Active »), Atohm Rafale (caissons), Madisound LXmini (miniDSP) | électronique en module : pas de conception à faire |

### 1.2 Fournisseurs et concepteurs de référence

| Acteur | Pays | Nature | Points saillants (consultés le 04/12/2026) |
|---|---|---|---|
| **Lautsprechershop (Daniel Gattig GmbH)** | DE | revendeur et concepteur, plus de 800 kits annoncés, environ 500 « solutions » | base de **540 kits** avec prix par enceinte ; filtres pour beaucoup de marques (Visaton, Wavecor, SB, Seas, Scan-Speak, Audaphon, Mundorf, Monacor…) ; kits passifs et actifs (Hypex Fusion) ; conceptions publiées dans Klang+Ton et Hobby HiFi |
| **Jantzen Audio** | DK (expédition PL) | fournisseur **exclusif** des kits Troels Gravesen | configurateur en ligne ; kits « Level 1 / Level 2 » (deux qualités de composants de filtre) ; les HP sont vendus en option ; **les borniers ne sont pas inclus** ; devis final avec port ; prix TTC selon le pays UE |
| **Troels Gravesen** | DK | concepteur indépendant, des dizaines de conceptions mesurées | SBA (SB Acoustics), Discovery/Illuminator (Scan-Speak), SEAS, Fusion, « The Loudspeaker », **centrales dédiées** ; site lent ou en erreur 503 le jour de la consultation |
| **Soundimports** | NL | revendeur UE de kits complets | SB Acoustics, CSS Criton, kits Parts Express (C-Note, Overnight Sensations, Orian…), HiVi Swan, packs Seas et Visaton |
| **Audiophonics** | FR | revendeur français | kits Atohm (bibliothèques, centrale, caissons actifs Rafale), Dayton BR-1, Purifi SPK16, Supravox, Monacor |
| **SB Acoustics** | ID/DK | fabricant de HP, propose ses propres kits | ARA, ARA-Be, ARYA, MICRO, RINJANI (kits complets avec coffrets, annoncés par Soundimports en 2023) |
| **Seas** | NO | fabricant de HP, conceptions DIY publiées | Mimir, Bifrost, Idunn, Delling, Trym, Froy, Odin, Thor ; Seas ne fournit pas de coffrets ; packs de composants chez Soundimports (Idunn 799,95 €) |
| **Visaton** | DE | fabricant, kits historiques à filtre déjà monté | La Belle (avec centrale et arrière dédiées), Aria MHT, Vox, Alto, caissons SUB ; HP de plafond DL 13/2, DL 18/2 |
| **Scan-Speak** | DK | fabricant haut de gamme | peu de kits « maison » ; base de nombreuses conceptions Troels (Discovery, Illuminator) |
| **Audax** | FR | fabricant historique | aucun kit trouvé à la date de consultation (seulement des HP) |
| **Intertechnik (IT)** | DE | composants de filtre (selfs, condensateurs Audyn) | le site actuel propose surtout des composants ; aucun catalogue de kits trouvé (voir hypothèses) |
| **Dayton Audio / Parts Express** | US | kits économiques et caissons | 54 kits en ligne (de 69,98 $ à 925,98 $) ; une partie est revendue dans l'UE (Audiophonics, Soundimports) |
| **Speaker Design Works** | US | conceptions gratuites (Curt Campbell), « free for non-commercial use » | TriTrix MTM, Uluwatu, « Morel More Trix »… ; plusieurs vendues en kit par Parts Express |
| **HiFi Compass** | UA | mesures de HP et projets publiés | projets Purifi et BlieSMa, guides d'ondes, « MatriXover » ; mesures de HP très utiles pour choisir des HP haut de gamme |
| **CSS (Creative Sound Solutions)** | US | kits Criton, caissons SDX | Criton 1TD 949,95 €/paire chez Soundimports |
| **DIY Sound Group (DIYSG)** | US | kits home-cinéma à pavillon (HTM-12) | conçus pour les grandes salles ; mesurés par Erin |
| **Projets communautaires HCFR** | FR | conception associative documentée | HCFR **H218** (2024) : colonne MTM 2 × Dayton SIG180 + tweeter ND25FW en pavillon, plans cotés publiés |

---

## 2. Kits par rôle home-cinéma

### 2.1 Frontales / surround : kits 2 voies et 3 voies (exemples chiffrés)

**a) Kits complets avec coffret (prix par paire)**

| Kit | Fournisseur | Type | Prix TTC | Remarques |
|---|---|---|---|---|
| Dayton Audio **BR-1** | Audiophonics | bibliothèque 2 voies, DC160-8 + DC28FL-8, sans coffret | **299,00 €/paire** | 85 dB, 4 Ω, 43 Hz–18 kHz ; soudure du filtre |
| Parts Express **C-Note MT** | Soundimports | bibliothèque 2 voies, coffret flat-pack | 299,95 €/paire (rupture) | 159,98 $ aux US |
| **Overnight Sensations MT** | Soundimports | 2 voies, 4" | 249,95 €/paire (rupture) | 174,98 $ US ; mesuré par Erin (voir §4) |
| **Passive Aggressive Mini** | Soundimports | 2 voies mini | 249,95 €/paire (rupture) | 169,98 $ US |
| **Orian** 3 voies « High Output » | Soundimports | bibliothèque 3 voies | 799,95 €/paire | 674,98 $ US |
| HiVi Swan **DIY2.2-A** / **DIY3.1-A** | Soundimports | 2 / 3 voies passives | 349,95 / 499,95 €/paire | DIY3.1 « components only » à 399,95 € |
| SoundImports **Martini** bibliothèque / colonne | Soundimports | 2 / 2,5 voies | 469,95 / 799,95 € | « bundles » avec ampli à 998,95 / 1 299,95 € |
| CSS **Criton-1TD** | Soundimports | bibliothèque 2 voies haut de gamme | 949,95 €/paire | |
| CSS **Criton 2TD / 2TD-X / 3TD-X** | Soundimports | colonnes | 1 749,95 / 2 099,95 / 2 999,95 € | |
| CSS **Torii S4** | Soundimports | colonne | 1 499,95 € | |
| SB Acoustics **ARYA** (Rosewood) | Soundimports | 2 voies, coffret laqué fourni | 1 699,95 €/paire | |
| SB Acoustics **ARA-Be** | Soundimports | 2 voies, tweeter Satori béryllium TW29BN, coffret laqué fourni | **1 999,95 €/paire** | 45 Hz–30 kHz ±3 dB, 87 dB, 4 Ω |
| Monacor **Mindstorm** | Audiophonics | kit 2 enceintes (HP, filtre, visserie) | 339,00 € | |
| Atohm **Eurus E-5** | Audiophonics | 2 voies LD150CR04 + SD28ND04RD, **sans coffret** | **1 358,00 €/paire** | coffret en kit vendu à part : 229,00 € (au lieu de 290 €) |
| Atohm **Eurus 1-0** | Audiophonics | 2 voies LD180CR4 + SD28ND04RD, sans coffret | 1 698,30 € | fiche contradictoire (« la paire » ou « une enceinte ») |
| **Purifi SPK16** | Audiophonics | 2 voies, environ 19 L, HP Purifi | 2 290,00 €/paire | conception de démonstration Purifi |
| Seas **Idunn** (pack de composants) | Soundimports | 2 voies, U18RNX/P + 27TBCD | 799,95 € (rupture) | sans coffret |
| Seas **KingRO4Y MkIII**, **LUCID DSP** (packs) | Soundimports | bibliothèques haut de gamme | 2 999,95 € / 1 999,95 € | |
| Visaton **Alto I**, **Aria Light 2**, **Studio 2**, **Clou**, **Nano Sat MK II** (packs) | Soundimports | 2 voies | 239,95 / 219,95 / 429,95 / 339,95 / 139,95 € | les Nano Sat peuvent servir de modules d'effets ou Atmos |

**b) Base Lautsprechershop : prix par enceinte (statistiques calculées sur la base de données du site)**

La page de tri par prix indique des fourchettes « pro Box » (par enceinte). Les 540 kits de la base se répartissent ainsi :

| Catégorie (champ « Boxentyp ») | Nombre | Prix mini | Médiane | Prix maxi |
|---|---|---|---|---|
| Compactes (« Kompakt ») | 216 | 21,8 € | **340 €** | 9 634 € |
| Colonnes (« Stand ») | 214 | 22,7 € | **652 €** | 5 156 € |
| Murales (« Wand ») | 22 | 84,5 € | 624 € | 4 079 € |
| Caissons (« Sub ») | 47 | 103 € | **411 €** | 3 236 € |
| Étiquetées home-cinéma (« Kino », 36 entrées toutes catégories) | 36 | 140 € | ≈ 900 € | 3 630 € |

*Lecture : ces prix couvrent en principe les HP, le filtre et les accessoires, sans le bois (sauf variantes « fertig »). Ils viennent du fichier `datenbank_kit.js` du site. L'actualité de chaque prix n'est pas garantie.*

### 2.2 Centrales (kits et conceptions dédiées)

| Kit / conception | Source | Drivers (selon la source) | Prix | Remarques |
|---|---|---|---|---|
| **Discovery Center** (Troels) | Jantzen | Scan-Speak Discovery | filtre + amortissant : **191 € (Level 2) / 305 € (Level 1)** | HP en sus |
| **SEAS Center Prestige** (Troels) | Jantzen | SEAS Prestige | filtre : **225 €** | HP en sus |
| **SEAS Center Excel** (W18NX001 ou 003) | Jantzen | SEAS Excel | filtre : 381 € | HP en sus |
| **8008 Center mkII** | Jantzen | Jantzen JA-8008 (haut rendement) | 233 € (L2) / 332 € (L1) | |
| **Illuminator Center** | Jantzen | Scan-Speak Illuminator | 364 € | |
| **TL Center** | Jantzen | Faital Pro + SB Acoustics | 440 € | |
| **Aria 2 MHT Center** | Lautsprechershop | Visaton MHT12 + TI100 | 844,80 €/enceinte | magnétostatique |
| **La Belle Center** | Lautsprechershop | Visaton B200 + KE25SC + guide d'ondes | 1 240 €/enceinte | système La Belle complet (colonne 1 164 €, arrière « La Belle CR » 595 €) |
| **Mirach Center** | Lautsprechershop | Wavecor TW030WA14 + WF152CU14 | 408 €/enceinte | |
| **Tiber** (centrale murale) | Lautsprechershop | Wavecor, 3 HP | 1 122 €/enceinte | |
| **El Centro** / **El Centro aktiv** | Lautsprechershop | Seas Excel + Audaphon/Seas Titan, 3 voies | 1 566 € / 1 826 € | la version active coûte 260 € de plus par enceinte |
| **Audimax-Center** | Lautsprechershop | Audaphon APR1.0 + Hobby-HiFi 18MW12T | 2 035 € | |
| **Atohm Sirocco C1** | Audiophonics | 2 voies (HP non précisés sur la page) | 299 € pièce (filtre et accessoires, sans coffret) | **arrêté**, derniers stocks |

### 2.3 Caissons de basses (kits)

| Kit | Source | Contenu | Prix | Remarques |
|---|---|---|---|---|
| **Atohm Rafale SL1-25** | Audiophonics | module S250 MK2-X (220 W) + HP 23 cm LD230TDR04 | 719 € | sans coffret, 30–150 Hz |
| **Atohm Rafale VR1-X** | Audiophonics | 220 W + 23 cm | 720 € | reflex |
| **Atohm Eurus SWB-X** | Audiophonics | LD230CRA04 + module S250 | 780 € | |
| **Atohm Rafale VR2-25 / VR3-25** | Audiophonics | 500 W + 2 ou 3 × 23 cm | 1 190 € / 1 192 € (au lieu de 1 490) | |
| **Atohm Rafale SL3M-25** | Audiophonics | — | 1 490 € | |
| Lautsprechershop : **CT 219 / 220 / 221** (Peerless SLS) | Lautsprechershop | HP + accessoires | 103 / 153,70 / 317 € | 24 Hz à −8 dB (donnée du site) |
| Lautsprechershop : **WaveSub 270**, **Nelson Sub**, **Yukon** (Wavecor SW270) | Lautsprechershop | idem | 271 / 370 / 632 € | |
| Lautsprechershop : **Deep Eleven** (Wavecor SW280 + Hypex FA251) | Lautsprechershop | **actif** (Hypex) | 845 € | |
| Lautsprechershop : **Don MK2 / Extrem** (Wavecor SW312 + radiateurs passifs) | Lautsprechershop | 2 × 30 cm + passifs | 1 228 / 1 530 € | 20 / 15 Hz à −8 dB |
| Lautsprechershop : **Variant MX-12CB** (Dayton MX12-22) | Lautsprechershop | | 987 € | |
| Visaton **SUB T 20.39 / 25.50 / 30.60** | Lautsprechershop | HP + filtre | à partir de 234 € (T20.39 XS) ; SUB T30.60 572 € | 28–35 Hz à −8 dB |
| Visaton **SUB W130X** (pack) | Soundimports | | 269,95 € | petit caisson PC/bureau |
| Jantzen : **Scan-Speak 10″ / 12″ Subwoofer** | Jantzen | **amortissant et accessoires seulement** | 44 € / 66 € | HP et Hypex à commander en plus |
| Parts Express : **Dayton 18″ Ultimax II + coffret 4 ft³** | parts-express.com | HP + coffret flat-pack | 519,98 $ (rupture) | US ; HP seul UM18-22 ≈ 495–500 € dans l'UE, Ultimax II ≈ 450 € |
| Parts Express : **Dayton Reference 8″ 250 W avec DSP** | parts-express.com | **actif** | 399,98 $ | US |
| Parts Express : **Dayton 12″ Reference HO + coffret** | parts-express.com | | 319,98 $ (fin de série) | US |
| CSS **SDX12** (kit flat-pack 14″ + HP) | CSS (US) | | 505 $ port inclus (prix 2020) | mesuré par Audioholics (voir §4) |

### 2.4 Hauteur / Atmos : l'offre DIY est quasi inexistante

* **Aucun kit dédié Atmos** (plafond, ou « up-firing » Dolby Enabled) n'a été trouvé chez les grands fournisseurs européens (Lautsprechershop, Jantzen, Soundimports, Audiophonics, Visaton, Seas) à la date de consultation.
* Ce que font les amateurs (forums diyAudio et Audioholics, accès direct au contenu bloqué ; résumés de recherche) :
  1. **Petites enceintes en applique** au plafond ou en haut des murs, souvent **la même conception que les surrounds** (cohérence de timbre). Exemple : un Continuum II (Jeff Bagby) réduit à un petit coffret MDF, en acceptant un grave limité, puisque les canaux de hauteur sont coupés vers 80–100 Hz.
  2. **Modules « réflexion » up-firing DIY**, inspirés du Triad In-Room height. L'angle calculé (30°) s'est révélé moins bon que **≈ 40°** à l'essai. C'est une technique délicate : Dolby ne la recommande pas sous un plafond bas, ni en dessous d'une certaine hauteur.
  3. **Coffret en coin (« wedge »)** avec un coaxial, quand le plafond ne permet pas l'encastrement (gaines, poutres).
* **Encastrables du commerce** comme solution « semi-DIY » : Visaton DL 13/2 T (45,83 € pièce) et DL 18/2 T (54,55 € pièce) chez Toutlehautparleur. Il faut construire un caisson arrière (« back box ») et l'isoler. Ces HP 2 voies coaxiaux n'ont pas de mesures publiées de type Klippel ; leur qualité reste au niveau « sonorisation de qualité ».
* **Base Lautsprechershop**, kits « murales » (« Wand ») utilisables en applique : de 84,5 € à 4 079 € par enceinte, médiane 624 €. Exemples : Mirach (408 €), Lucy Ribbon (481 €), Heka (SB29BAC + Wavecor, 1 158 €).

---

## 3. Kits « actifs » et intérêt pour la branche A (préamplifiée / PC)

| Exemple | Passif | Actif | Surcoût de l'actif |
|---|---|---|---|
| Lautsprechershop **El Centro** (3 voies) | 1 566 €/enceinte | 1 826 € (« aktiv ») | +260 € (+17 %) |
| Lautsprechershop **Elias X2 SW275** (3 voies murale) | 2 134 € (passif) | 2 350 € (aktiv), 2 702 € (teilaktiv), 2 804 € (vollaktiv) | +216 à +670 € (+10 à +31 %) |
| Lautsprechershop **Wavesub 168** | DoubleVent 168 passif 255 € | Wavesub168 + Hypex FA251 : 503 € | +248 € |
| Jantzen **Purifi 6661** | 1 275–1 355 € (filtre passif) | 918–997 € (« Semi Active » : filtre passif réduit, Hypex en sus) | l'ampli Hypex est à ajouter |
| Madisound **LXmini** (Linkwitz) | — | ≈ 750 $ (HP Seas, bois CNC, miniDSP 2x4HD programmé) + ≈ 150 $ de divers | ampli 4 canaux en sus |

*À retenir : les kits « actifs » européens reposent sur des **modules Hypex FusionAmp** (DSP + ampli + alimentation intégrés), ce qui supprime toute conception électronique (voir R3/R4). Ils sont pensés pour la hi-fi stéréo. Un équivalent multicanal pour PC demande un DSP ou une carte son multicanal en amont (voir R3).*

---

## 4. Mesures et retours : DIY face au commerce

### 4.1 Mesures indépendantes de conceptions DIY

| Conception (type) | Mesure / source | Prix | Résultat principal | Comparaison avec le commerce |
|---|---|---|---|---|
| **Philharmonic BMR** (D. Murphy ; Scan-Speak 18W8545 + médium BMR + ruban RAAL) | Erin's Audio Corner (Klippel NFS, 18/07/2020) ; Stereophile (J. Atkinson) | kit ≈ 1 000 $ ; flat-pack monté brut 1 150–1 450 $ ; fini (Salk) 2 395–2 595 $/paire | ±1,5 dB de 80 Hz à 20 kHz (CEA-2034) ; 83,2 dB de sensibilité ; SPL maxi ≈ 99 dB (80 Hz–20 kHz) | Stereophile : « superb measured performance » ; conception DIY devenue produit commercial, mesurée au niveau du haut de gamme |
| **DIYSG HTM-12 v2** (Celestion CDX1-1742 + 12″ Denovo, pavillon ; conçu pour le home-cinéma) | Erin (Klippel NFS, 12/06/2021) | ≈ 330 $ pièce sans coffret | directivité « excellente » ; compression ≈ 0,5 dB à 102 dB/1 m ; résonances vers 250 et 400–500 Hz | Erin : avec ces défauts corrigés, elle pourrait **battre des modèles commerciaux réputés beaucoup plus chers** ; recommandée |
| **Parts Express Samba MT** | Erin (19/06/2022) | ≈ 165 $ pièce | F3 ≈ 50 Hz ; distorsion < 1 % au-dessus de 100 Hz à 96 dB ; creux dans la zone de raccordement | l'enceinte construite **correspond presque parfaitement** à la simulation du kit : bonne reproductibilité |
| **Overnight Sensations MT** | Erin (21/06/2022) | ≈ 160 $/paire | linéarité « quite poor » ; SPL faible | la **Neumi BS5** du commerce, environ 50 $ moins chère, est meilleure « by a good bit » ; kit à faire pour le plaisir de construire, pas pour la performance |
| **Linkwitz LXmini** (actif, miniDSP) | Erin (01/08/2022) | < 1 000 $/paire hors ampli | directivité régulière ; SPL limité (102 dB/1 m à la limite du miniDSP) ; pic de H2 vers 1,5 kHz | jugée « far better » qu'une Bose 901 V en image et en tonalité |
| **CSS SDX12** (caisson clos 12″) | Audioholics (CEA-2010, en plein air) | kit 505 $ ; total ≈ 1 005 $ avec finition et ampli Behringer NX3000D | 109 dB en continu avant la limite de l'ampli ; plus de grave sous 25 Hz que les concurrents de même prix | sonne comme un MartinLogan 1100X (≈ 1 200 $) dans sa plage linéaire, mais avec **beaucoup plus de réserve** ; performance comparable à un **SVS SB4000 (1 499 $)** ; moins de sortie au-dessus de 40 Hz |

### 4.2 Pourquoi un DIY peut prétendre au haut de gamme : les mêmes HP

* **Mêmes fournisseurs OEM** : Sinar Baja (maison mère de SB Acoustics, environ 8 millions de HP par an) fournit notamment Wilson Audio et Steinway Lyngdorf. Seas fournit au moins 14 marques premium (ProAc, Spendor, PMC, Amphion, Joseph Audio, Kudos, DeVore…). Seules quelques marques fabriquent leurs propres HP (Focal, KEF, Dynaudio, Paradigm, B&W) (Headphonesty, 27/05/2026, d'après une analyse sectorielle citant D. Murphy).
* **Le HP pèse peu dans le prix public** : pour une Wilson Audio Yvette (plus de 25 000 $), le coût estimé des trois HP est d'environ 485–535 €, soit **environ 2 %** du prix public. Le coût de fabrication d'une paire vendue 1 000 $ serait de **125–175 $ (12–17 %)**. Le multiplicateur coût fabricant → prix public est d'environ **×5** ; la marge du revendeur est de **40–50 %** (même source, chiffres sectoriels non audités).
* **Un « HP spécial » est souvent un HP du catalogue retouché** : on modifie les pièces mobiles (membrane, suspension, bobine), sur un châssis et un moteur standard. Exemple cité : le médium de l'Yvette serait une plateforme SB17 avec un anneau de suspension siglé.
* **Mesures de HP disponibles** : HiFi Compass (projets Purifi, BlieSMa, Viawave, mesures publiées jusqu'en juillet 2026), Erin's Audio Corner (mesures Klippel de HP Purifi). Le DIY a accès aux mêmes HP de très haut niveau et aux données pour les choisir.

### 4.3 Ce qui limite le DIY (retours documentés)

1. **La conception du filtre, plus que les HP.** Plusieurs participants des forums le résument ainsi : les filtres font la différence. Battre une bonne enceinte du commerce demande beaucoup de savoir-faire (forums Audioholics et diyAudio). Le kit Samba MT montre un creux au raccordement que la conception n'a pas corrigé.
2. **L'entrée de gamme du commerce est très optimisée** (volumes, achats en Chine) : sous 300 €/paire, un kit n'est ni moins cher ni meilleur (Overnight Sensations face à Neumi BS5).
3. **SPL et compression** : les petites conceptions (4–5″) saturent vite (Samba : compression à 102 dB/1 m ; LXmini limité par le miniDSP). En home-cinéma, la réserve dynamique se dimensionne dès le choix de la conception (voir R1).
4. **Pas d'essai contrôlé en aveugle et publié** comparant DIY et haut de gamme : les comparaisons d'écoute DIY contre commerce relèvent surtout de l'anecdote. La preuve la plus solide reste la **mesure** (CTA-2034/Spinorama, CEA-2010).
5. **Finition, revente, garantie** : le commerce apporte garantie, finition laquée ou plaquée et valeur de revente. Le DIY en a peu (constat d'Audioholics pour les caissons).

---

## 5. Ratio budget composants / prix public

### 5.1 Cas documentés

| Cas | Coût DIY | Équivalent du commerce | Ratio DIY / commerce | Fiabilité de l'équivalence |
|---|---|---|---|---|
| **Atohm Eurus E-5** (kit de marque, sans coffret) + coffret en kit | 1 358 € + 229 € (coffret, fiche « unité » ambiguë : 229 ou 458 €) = **1 587–1 816 €/paire** | Atohm **GT1-HD** finie : 2 700 €/paire (Easylounge, épuisée). Caractéristiques identiques : 2 voies reflex, 150 mm + dôme 27–28 mm, 89 dB, 100/200 W | **0,59–0,67** | probable (mêmes caractéristiques), **non confirmée** par Atohm |
| **Philharmonic BMR** : kit contre fini en vente directe | 1 000 $ (kit) à 1 450 $ (flat-pack monté brut) | 2 395–2 595 $ (Salk, vente directe sans revendeur) | **0,39–0,61** | même conception |
| **CSS SDX12** contre caissons du commerce | 1 005 $ (avec ampli pro et finition) | SVS SB4000 1 499 $ (performance comparable) ; MartinLogan 1100X ≈ 1 200 $ (moins de réserve) | **0,67** (contre SB4000) ; 0,84 (contre 1100X) | comparaison par mesures CEA-2010 |
| **Overnight Sensations MT** contre Neumi BS5 | ≈ 160 $/paire (+ finition) | Neumi BS5 ≈ 110 $ (≈ 50 $ de moins), meilleure | **≈ 1,45, et moins bonne** | mesures Klippel |
| **Kits Parts Express : prix UE contre US** | C-Note 299,95 € / 159,98 $ ; Overnight Sensations 249,95 € / 174,98 $ ; Passive Aggressive 249,95 € / 169,98 $ ; Orian 799,95 € / 674,98 $ | — | **le même kit coûte 1,2 à 1,9 fois plus cher en UE** (TVA, transport, marge de l'importateur) | prix catalogue |
| **Ordre de grandeur sectoriel** | coût de fabrication ≈ 12–17 % du prix public | — | un DIY qui achète les pièces au détail paie **≈ 1,5–2,5 fois** le coût industriel de ces pièces : on arrive à **≈ 20–40 %** du prix public (**estimation**) | analyse sectorielle (Headphonesty) |

### 5.2 Exemple de BOM « composants bruts » (2 voies SB Acoustics, niveau intermédiaire)

| Poste (par enceinte) | Prix | Source / statut |
|---|---|---|
| Grave-médium SB Acoustics **SB17NRX2C35-8** | 75,95 € | Soundimports (stock variable) |
| Tweeter SB Acoustics **SB26STAC-C000-4** | 47,45 € | Soundimports |
| Filtre passif (selfs à air, condensateurs MKP, résistances ; 8–12 composants) | 30–80 € | **estimation** (voir R3/R8 ; un kit de filtre Troels Level 2 pour une 2 voies SB coûte 204–282 €/paire, SBA 861 PFCR, SBA 61-MFC) |
| Coffret MDF 19 mm (≈ 0,7–0,9 m², voir R2), colle, amortissant, bornier, visserie | 25–60 € | **estimation** (voir R2/R8) |
| **Total par enceinte** | **≈ 180–265 €** | soit **≈ 360–530 €/paire** |

Des enceintes du commerce équipées de HP de cette classe (cônes papier ou polypropylène de type Norex, châssis alu, dômes textile de qualité) se vendent couramment **1 000–2 500 €/paire** en France (**estimation** à recouper avec R5). Le ratio serait alors de **≈ 0,15–0,5**, *à condition* d'utiliser une conception publiée et mesurée pour ces HP, sans quoi la comparaison perd son sens.

### 5.3 Synthèse des ratios

| Mode d'achat | Ratio coût DIY / prix public d'une enceinte équivalente | Commentaire |
|---|---|---|
| HP + composants bruts, conception gratuite publiée (Troels, SDW, Seas, HCFR) | **≈ 0,15–0,35** | gain maximal ; demande le plus de travail et de rigueur |
| Kit de filtre + HP (Jantzen/Troels, Lautsprechershop), coffret à faire | **≈ 0,25–0,45** (**estimation**) | bon compromis : filtre validé, menuiserie libre |
| Kit complet de marque avec coffret (SB Acoustics, CSS, Atohm + coffret) | **≈ 0,4–0,7** | économie modérée ; risque très faible |
| Caisson DIY contre caisson du commerce de même performance | **≈ 0,65–0,85** | l'avantage se mesure surtout en **performance par euro** : plus de débattement, ampli pro plus puissant |
| Entrée de gamme (< 300 €/paire) | **≥ 1** | le DIY n'y est pas rentable |
| Kits US importés (Parts Express) | ×1,2–1,9 par rapport au prix US | à éviter, sauf s'ils sont revendus en UE à prix correct |

---

## 6. Conceptions home-cinéma DIY documentées (forums et projets)

| Projet | Lieu | Contenu | Intérêt pour le projet |
|---|---|---|---|
| **HCFR H218** (2024) | forum HCFR, section DIY enceintes (211 messages, 9 pages) | colonne MTM 2 × Dayton SIG180 + tweeter Dayton ND25FW en pavillon ; plans cotés ; vidéos d'ébénisterie, de montage et de mesures ; filtre optimisé publié | colonne « principale home-cinéma » documentée en français, avec des HP économiques ; mesures et filtre disponibles |
| **Système La Belle** (Visaton) | Lautsprechershop | colonne, centrale et arrière dédiées, avec les mêmes HP B200/KE25SC | exemple de gamme DIY **homogène en timbre** pour les canaux avant et arrière |
| **Troels Gravesen : centrales dédiées** | Jantzen | Discovery, SEAS, Illuminator, TL, 8008 Center | une centrale pensée pour la même famille de HP que les frontales |
| **DIYSG HTM-12** | US (DIY Sound Group) | enceinte LCR à pavillon, 12″ + moteur à compression | grandes salles, SPL élevé ; mesurée par Klippel |
| **Hauteur / Atmos DIY** | diyAudio et Audioholics (accès bloqué, résumés) | wedges coaxiaux, modules réfléchissants à ≈ 40°, Continuum II réduit | pas de conception de référence ; à concevoir soi-même ou à acheter dans le commerce |
| **HCFR, autres sujets** | forum HCFR | ex. « Home cinéma 5.1 Fostex », discussions sur le kit Seas A26 (distorsion vers 1 kHz signalée par un modérateur) | retours d'expérience, critique de kits |

---

## 7. Verdict argumenté : un DIY peut-il approcher le haut de gamme ?

**Oui, sur le plan acoustique, pour les enceintes passives (frontales, centrale, surround) et pour les caissons, si quatre conditions sont réunies :**

1. **Reproduire à l'identique une conception publiée et mesurée.** Il s'agit de Troels Gravesen, des conceptions Seas ou SB Acoustics, des kits Lautsprechershop / Klang+Ton, de Speaker Design Works ou du projet HCFR H218 : mêmes HP, mêmes valeurs de filtre, mêmes dimensions de coffret et de baffle. Les mesures Klippel montrent qu'un kit bien construit retrouve la performance prévue (Samba MT). Elles montrent aussi que la qualité de la conception fixe le résultat, puisque deux kits du même vendeur obtiennent des verdicts opposés.
2. **Choisir le bon niveau de gamme.** L'avantage du DIY est nul ou négatif sous ≈ 300 €/paire. Il devient net dans la zone **1 000–5 000 €/paire** du commerce, où le prix public reflète surtout la marque, la distribution et la finition (HP ≈ 2 % du prix d'une enceinte de très haut de gamme ; ×5 entre coût et prix public).
3. **Vérifier par une mesure** (micro calibré et REW, voir R2) : polarité, raccordement, équilibre tonal, réglage du caisson. C'est aussi ce qui sépare un bon DIY d'un DIY médiocre.
4. **Accepter les compromis non acoustiques** : finition « atelier » (sauf si l'on achète des coffrets laqués, ce qui réduit l'économie), pas de garantie système, valeur de revente faible, temps de fabrication multiplié par le nombre de canaux (7 à 11 enceintes en 7.x.4).

**Limites par rôle :**

| Rôle | Capacité du DIY à approcher le haut de gamme | Remarque |
|---|---|---|
| Frontales G/D | **Élevée** | offre de conceptions la plus riche |
| Centrale | **Élevée** à condition de choisir une conception **dédiée** (3 voies à médium vertical ou MTM bien filtrée) | les centrales DIY dédiées existent (Troels, Lautsprechershop) |
| Surround / back | **Élevée**, et économique (petites 2 voies) | même famille de HP que les frontales pour le timbre (voir R1) |
| Hauteur / Atmos | **Moyenne** : aucun kit dédié ; petites 2 voies en applique possibles ; en encastré, le commerce (HP encastrables à 46–55 € pièce, ou modèles hi-fi) est souvent plus simple | conception à valider soi-même (angle, directivité) |
| Caisson(s) | **Très élevée en performance par euro** (débattement, puissance d'un ampli pro), économie modérée (≈ 15–35 %) | les caissons du commerce en vente directe (SVS…) sont déjà efficaces ; le DIY gagne surtout avec plusieurs caissons et un DSP |
| Système actif DIY (branche A) | **Élevée en hi-fi** (LXmini, kits Hypex) ; en multicanal, la difficulté vient de l'électronique et du décodage, pas des enceintes (voir R3/R4) | les surcoûts « actifs » des kits européens vont de +10 % à +31 % par enceinte, ou ≈ 250 € par module Hypex |

**Ce que le DIY ne remplace pas** : la R&D en chambre anéchoïque ou au Klippel dont disposent les marques sérieuses (on la compense en utilisant des conceptions déjà mesurées), la finition industrielle, la cohérence d'une gamme complète « clé en main » (5.1.4 assorti), et le service après-vente.

---

## 8. Hypothèses et incertitudes

* **Prix Lautsprechershop** : extraits du fichier de base de données du site (`control/datenbank_kit.js`) le 04/12/2026. L'interprétation « prix par enceinte » repose sur la page de tri par prix (« pro Box »). Le contenu exact (filtre monté ou non, bois exclu sauf variante « fertig ») varie selon le kit, et les dates de mise à jour ne sont pas connues.
* **Prix Jantzen** : il s'agit de kits **filtre + amortissant + accessoires**, sans HP ni borniers. Ils sont affichés avant le choix du pays ; Jantzen indique des prix TTC au taux du pays UE, le taux appliqué par défaut est inconnu. On suppose qu'il s'agit de prix **par paire** ; c'est probable mais non vérifié pour chaque kit.
* **Atohm Eurus E-5 / GT1-HD** : l'équivalence est déduite des caractéristiques, pas confirmée par le fabricant. Le prix du coffret en kit (229 €) est peut-être unitaire, ce qui donnerait 458 € pour la paire. La GT1-HD est « épuisée », son prix peut donc ne plus être d'actualité.
* **Ratios « composants bruts » de 0,15 à 0,35** : **estimation** fondée sur la BOM du §5.2 et sur des prix publics supposés (1 000–2 500 €/paire) à recouper avec R5.
* **Chiffres sectoriels** (×5, 12–17 %, 2 % pour l'Yvette) : article de presse grand public (Headphonesty) relayant des analyses sectorielles. Ce sont des **ordres de grandeur**, pas des données comptables.
* **Mesures Erin, Audioholics et Stereophile** : elles datent de 2020–2022. Les prix cités sont en dollars de l'époque, et les produits ont pu évoluer (BMR v2, HTM-12 v2…).
* **Atmos** : l'absence de kits dédiés est constatée chez les fournisseurs consultés. Des offres de niche peuvent exister ailleurs (petits artisans, impression 3D…).
* **Intertechnik** : le site consulté ne présente que des composants. Des kits IT ou Audyn ont pu être vendus par le passé ou par des revendeurs ; non vérifié.
* **Conversion $ → €** : non appliquée systématiquement ; les comparaisons sont faites à monnaie égale dans chaque cas.

---

## 9. Sources (consultées le 04/12/2026)

**Fournisseurs et kits**
* Audiophonics, catégorie « Kits enceintes DIY » (pages 1 et 2) : https://www.audiophonics.fr/fr/kits-enceintes-diy-c-181.html ; https://www.audiophonics.fr/fr/kits-enceintes-diy-c-181.html?p=2
* Audiophonics, Atohm Sirocco C1 : https://www.audiophonics.fr/fr/kits-atohm/atohm-sirocco-c1-kit-diy-enceinte-centrale-2-voies-unite-p-3806.html
* Audiophonics, Atohm Eurus 1-0 : https://www.audiophonics.fr/fr/kits-atohm/atohm-eurus-1-0-kit-diy-enceinte-bibliotheque-2-voies-unite-p-8059.html
* Audiophonics, Atohm Eurus E-5 : https://www.audiophonics.fr/fr/kits-atohm/atohm-eurus-e-5-kit-diy-enceinte-bibliotheque-2-voies-ld150cr04-et-sd28nd04rd-unite-p-13102.html
* Audiophonics, Dayton UM18-22 : https://www.audiophonics.fr/fr/hautparleurs-subwoofers/dayton-audio-um18-22-ultimax-dvc-haut-parleur-subwoofer-1000w-2x2-ohm-87db-19hz-500hz-o46cm-p-12582.html
* Lautsprechershop : https://www.lautsprechershop.de/hifi/kkits.htm ; https://www.lautsprechershop.de/hifi/heimkino.htm ; https://www.lautsprechershop.de/hifi/subwoofer.htm ; https://www.lautsprechershop.de/hifi/kkits_preis.htm ; base de données : https://www.lautsprechershop.de/control/datenbank_kit.js ; présentation : https://www.lautsprechershop.de/intro_de.htm
* Jantzen Audio, configurateur de kits Troels Gravesen : https://jantzen-audio.com/diy-kits/
* Troels Gravesen (page d'accueil seulement) : http://www.troelsgravesen.dk/
* Soundimports, kits complets : https://www.soundimports.eu/en/diy-kits/diy-speaker-kit/ ; Seas Idunn et packs de composants : https://www.soundimports.eu/en/seas-idunn.html ; blog SB Acoustics (04/07/2023) : https://www.soundimports.eu/en/blogs/blog/new-sb-acoustics-diy-speaker-kits
* Soundimports, prix des HP : https://www.soundimports.eu/en/sb-acoustics-sb17nrx2c35-8.html ; https://soundimports.eu/en/sb-acoustics-sb26stac-c000-4.html ; https://www.soundimports.eu/en/dayton-audio-um18-22.html
* Masori, UM18-22 : https://masori.de/en/products/ultimax-um18-22
* Soundimports, HiVi DIY3.1 : https://soundimports.eu/en/hivi-diy31-kit-white.html ; https://www.soundimports.eu/en/hivi-diy31-components.html
* Falcon Acoustics, kits Seas : https://www.falconacoustics.co.uk/drive-units-1/seas-drive-units/seas-diy-loudspeaker-kits-speakers.html
* Parts Express, kits : https://www.parts-express.com/speaker-components/speaker-subwoofer-kits
* Speaker Design Works : https://www.speakerdesignworks.com/
* HiFi Compass, projets : https://www.hificompass.com/en/projects
* Toutlehautparleur, HP encastrables Visaton DL 13/2 et DL 18/2 : https://www.toutlehautparleur.com/haut-parleur/haut-parleur-encastre.html?p=3
* Easylounge, Atohm GT1-HD : https://www.easylounge.com/products/atohm-gt1-hd-wengnut-134753
* Easylounge, SVS PB-2000 Pro (repère de prix d'un caisson) : https://www.easylounge.com/products/svs-pb-2000-pro-bois-noir-145962
* On-Mag, lancement de la série Atohm GT HD : https://on-mag.fr/index.php/topaudio/actualites-news/13366-atohm-gt-series-hd-puisque-toute-enceinte-audiophile-est-perfectible

**Mesures et analyses**
* Erin's Audio Corner, Philharmonic BMR (18/07/2020) : https://www.erinsaudiocorner.com/loudspeakers/philharmonic_bmr/
* Erin's Audio Corner, DIYSG HTM-12 v2 (12/06/2021) : https://erinsaudiocorner.com/loudspeakers/diysg_htm12v2/
* Erin's Audio Corner, Parts Express Samba MT (19/06/2022) : https://erinsaudiocorner.com/loudspeakers/parts_express_samba_mt/
* Erin's Audio Corner, Overnight Sensations MT (21/06/2022) : https://www.erinsaudiocorner.com/loudspeakers/parts_express_overnight_sensation_mt
* Erin's Audio Corner, Linkwitz LXmini (01/08/2022) : https://erinsaudiocorner.com/loudspeakers/linkwitz_lx_mini/
* Stereophile, mesures de la Philharmonic BMR Monitor : https://stereophile.com/content/philharmonic-audio-bmr-monitor-loudspeaker-measurements (cité d'après le résumé de recherche)
* Audioholics, CSS SDX12 Sealed Subwoofer DIY Kit Review : https://www.audioholics.com/subwoofer-reviews/css-sdx12
* Headphonesty, « A Former FTC Economist… » (C. Toh, 27/05/2026) : https://www.headphonesty.com/2026/05/former-ftc-economist-audiophile-speaker-brands-milking/

**Forums et communauté (signalés comme tels)**
* HCFR, projet H218 : https://www.homecinema-fr.com/forum/diy-enceintes/2024-projet-hcfr-h218-t30134636.html ; articles du 11/09/2024 et du 16/09/2024 : https://homecinema-fr.com/?p=91554 ; https://www.homecinema-fr.com/realisation-hcfr-diy-enceinte-hcfr-h218-video-presentation-ebenisterie-plan/
* HCFR, kit Seas A26 (résumé de recherche) : https://www.homecinema-fr.com/forum/post179760514.html
* diyAudio, fils Atmos DIY (résumés de recherche, contenu bloqué) : https://www.diyaudio.com/community/threads/diy-dolby-atmos-speaker.359556/ ; https://www.diyaudio.com/community/threads/diy-wedge-atmos-speaker.410602/
* Audioholics forum, Atmos DIY (résumé) : https://forums.audioholics.com/forums/goto/post?id=1166467
* diyAudio et Audioholics, « DIY can you build better » (résumés) : https://forums.audioholics.com/forums/threads/diy-loudspeakers-can-you-build-better-than-professional-designs.83412/post-1232640

---

## 10. Sources bloquées (demande d'accès manuelle)

| Source | Problème | Intérêt |
|---|---|---|
| troelsgravesen.dk (pages de projets) | 503 ou délai dépassé (WebFetch et curl) | détail des HP et des mesures de chaque conception, notamment les centrales |
| seas.no (page des kits DIY) | 503 | liste officielle et à jour des conceptions Seas |
| diyAudio (fils Atmos DIY et comparatifs) | page « Validating browser » (anti-bot), même avec Playwright | retours détaillés sur les modules de hauteur DIY |
| spinorama.org | site hors ligne (« taking a short break »), erreur HTTP/2 | scores de préférence (Olive) comparant DIY et commerce |
| Soundimports, catégories « subwoofer kits » et « component packs » | vérification Cloudflare | prix des kits de caisson dans l'UE |
| lamaisonduhautparleur.com (kits DIY) | 403 | autre offre de kits en France |
| Sound & Vision, « It Costs How Much? » | 403 | source du multiplicateur ×5 (relayée par Headphonesty) |
| sbacoustics.com (page des kits) | 404 (URL supposée) | liste officielle des kits SB Acoustics |
| Visaton.de (catalogue des kits) | page introuvable (URL supposée) ; données reprises via Lautsprechershop et Soundimports | catalogue officiel des kits Visaton |
