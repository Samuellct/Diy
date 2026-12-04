# R3 — Électronique audio : filtrage, amplification, décodage multicanal

*Rapport intermédiaire, étude de faisabilité « Système d'enceintes home-cinéma DIY ». Rédigé et sources consultées le 4 décembre 2026. Marché de référence : France/UE, prix TTC. Toute valeur non sourcée est marquée « estimation ».*

---

## Résumé (≤ 10 lignes)

1. **Filtre passif** = selfs + condensateurs + résistances entre l'ampli et les HP. Un 2 voies sérieux compte en pratique **6 à 15 composants** par enceinte (exemple publié : 15 pièces, LR4 2 kHz), un 3 voies **12 à 25**, une centrale MTM à peu près comme un 2 voies mais avec des valeurs plus fortes. Ordre de grandeur : **15-60 €** par filtre 2 voies, **40-150 €** en 3 voies (estimation à partir de prix unitaires sourcés : MKP 10 µF 9 €, self air 1 mH 16 €, résistance 10 W 2,5-3 €).
2. **DSP** : une carte ADAU1701 avec ampli 4 canaux coûte 70 € (Wondom JAB5) plus un programmateur de 25-30 €. miniDSP 2x4 HD : 239-279 €. Le DSP remplace le filtre, corrige la pièce et gère le grave, mais il faut un canal d'ampli par HP et apprendre SigmaStudio, REW ou VituixCAD.
3. **Ampli classe D** : modules de 12 € (TPA3116, 2×50 W) à 200-650 € (Hypex, ICEpower, Purifi). En salon (3 m, enceinte 87 dB, grave envoyé au caisson), **30 à 100 W/canal** suffisent pour une écoute forte. Les crêtes « référence cinéma » de 105 dB demandent environ 200-300 W (calcul). Sur PC (0,8 m), **10-25 W** suffisent. Un caisson qui vise 110-115 dB au point d'écoute demande **250-700 W** (calcul).
4. **Sortie multicanal d'un PC** : 7.1 analogique (carte mère, carte son USB de 90-170 €), USB 8 canaux vers DSP ou ampli (Wondom GAB8, 10 canaux, 79 €), ou HDMI LPCM 7.1 vers un ampli A/V. Le S/PDIF (optique ou coaxial) ne transporte que de la stéréo PCM ou du 5.1 compressé (DD 640 kbit/s, DTS 1,5 Mbit/s).
5. **Atmos / DTS:X** : formats propriétaires, décodables seulement par un appareil sous licence (ampli A/V, processeur, barre de son). **Un DIY ne peut pas les décoder.** Windows ne sort pas plus de 8 canaux en PCM (7.1). Ses modes « Dolby Atmos for home theater » et « DTS:X for home theater » envoient un flux encodé à un ampli A/V compatible, qui fait le décodage. Windows Sonic ne fonctionne qu'au casque. Pour du 7.1.4 il faut donc forcément un décodeur du commerce : ampli A/V Atmos dès 590-650 € (5.1.2), processeur miniDSP Flex HT+ 1 099 € (8 canaux), Tide16 environ 3 500 $ (16 canaux).
6. **Sécurité 230 V** : le moyen le plus sûr est de ne jamais manipuler le secteur, avec un bloc d'alimentation externe certifié de 24-48 V. Si l'on intègre une alimentation « open frame » (Mean Well LRS-350-36, 50 €), il faut une embase IEC avec fusible, une mise à la terre du châssis métallique et des isolations correctes. Un appareil fait pour son propre usage n'est en principe pas « mis sur le marché » (pas de marquage CE), mais la responsabilité (incendie, assurance) reste entière.

---

## 0. Repères pédagogiques : la chaîne du son en 5 blocs

Pour un non-électronicien, toute chaîne home-cinéma se résume à 5 blocs, toujours dans le même ordre :

```
[Source] → [Décodeur] → [Traitement / filtrage] → [Amplification] → [Haut-parleurs]
 PC, lecteur,   transforme le flux    sépare grave/aigu,        transforme un signal    convertissent le
 TV, console    numérique (Dolby,     corrige, gère le          faible (≈1 V) en        courant en son
                DTS, PCM) en canaux   caisson (bass management) puissance (10-300 W)
```

- **Branche B (passif + ampli A/V)** : l'ampli A/V (AVR) assure le décodage, le bass management, la correction de pièce et l'amplification. Le filtre de chaque enceinte est **passif**, dans l'enceinte. Le DIY ne porte que sur les enceintes et leurs filtres.
- **Branche A (actif / préamplifié)** : le DIY porte aussi sur l'amplification (modules classe D), éventuellement sur le filtrage actif (DSP) et sur l'alimentation. **Le décodage**, lui, ne se fait jamais en DIY pour les formats Dolby et DTS : soit le PC décode (logiciel sous licence) et sort du PCM multicanal, soit un appareil du commerce le fait.

---

## 1. Filtres passifs (crossovers)

### 1.1 Principe

Un haut-parleur ne sait bien reproduire qu'une partie du spectre. Un tweeter alimenté en grave est détruit ; un boomer joue mal l'aigu et devient très directif. Le **filtre** répartit le signal :
- une **self** (bobine, inductance, notée L) laisse passer le grave et bloque l'aigu. Placée en série avec le boomer, c'est un **passe-bas** ;
- un **condensateur** (noté C) fait l'inverse. Placé en série avec le tweeter, c'est un **passe-haut** ;
- des **résistances** (R) atténuent un HP trop sensible (souvent le tweeter) ou amortissent un circuit.

Le filtre passif est placé **entre l'ampli et les HP**. Il travaille donc en « haute puissance » : les composants doivent tenir le courant et la tension, d'où leur taille et leur prix. Il dépend aussi de l'**impédance réelle** du HP, qui varie avec la fréquence. Un filtre « calculé avec la formule de 8 Ω » ne donne presque jamais le résultat prévu : la conception sérieuse se fait par **simulation sur mesures réelles** (VituixCAD, XSim, Boxsim ; voir R2).

### 1.2 Ordres et pentes

| Ordre | Pente | Composants mini par voie (L+C) | Usage | Commentaire |
|---|---|---|---|---|
| 1 | 6 dB/octave | 1 | large bande + tweeter d'appoint, filtres « minimalistes » | phase douce mais séparation faible : le tweeter reçoit encore beaucoup de grave ; déconseillé en 3 voies |
| 2 | 12 dB/oct | 2 | la grande majorité des enceintes hi-fi | bon compromis ; LR2 (Linkwitz-Riley) : somme plate, HP câblés en opposition de phase |
| 3 | 18 dB/oct | 3 | tweeters fragiles, 3-4 voies | plus de composants, phase plus tournante |
| 4 | 24 dB/oct | 4 | séparation maximale (LR4) | onéreux en passif (2 L + 2 C par voie, grosses valeurs) ; facile et gratuit en DSP |

Sources : Son-Vidéo, guide « Bien choisir ses enceintes : le filtrage » ; Audioholics « Filter crossover types » ; Wikipédia « Linkwitz-Riley filter » ; Audiofanzine (forum).

**À retenir** : l'ordre **électrique** n'est pas l'ordre **acoustique**. Le HP a lui-même sa propre pente naturelle. Un filtre électrique d'ordre 2 combiné à la pente naturelle d'un tweeter peut donner une pente acoustique LR4. C'est pourquoi les concepteurs parlent de « cibles acoustiques ».

### 1.3 Circuits annexes fréquents

| Circuit | Rôle | Composants | Fréquence d'usage |
|---|---|---|---|
| **Zobel** (cellule RC) | aplanit l'impédance du boomer, qui monte avec la fréquence à cause de l'inductance de bobine, pour que le passe-bas « voie » une charge stable | 1 R + 1 C | « presque toujours » sur le boomer d'un 2 voies (FAQ Parts Express) ; souvent remplacé par un passe-bas d'ordre plus élevé |
| **Atténuateur / L-pad** | baisse le niveau du tweeter (souvent 3-6 dB plus sensible que le boomer) | 2 R (série + parallèle) | quasi systématique |
| **Notch / piège** (circuit LCR) | écrase la résonance du tweeter ou un pic de membrane du boomer (cône alu/céramique) | 1 L + 1 C + 1 R | fréquent |
| **Compensation de baffle step** | relève le grave de 3-6 dB pour compenser la perte de rayonnement liée à la largeur du baffle (voir R2) | grosse self (et R parallèle) | systématique en passif si l'enceinte est loin des murs |
| **Correction de l'impédance du tweeter** | aplatit le pic de résonance du tweeter | R + L + C | facultatif |

### 1.4 Les composants : types, prix, qualité utile

| Composant | Variantes | Ce qui compte vraiment | Prix constatés (TTC) |
|---|---|---|---|
| **Self à air** | fil cuivre 0,6-2,5 mm | **résistance série (DCR)** : une self de passe-bas fine ajoute des ohms, réduit l'amortissement et fait perdre des dB ; pas de saturation | Intertechnik LU44/30-AG 1 mH fil 0,8 mm : **15,90 €** (Audiophonics, référence en fin de série) ; Mundorf L300 3,3 mH fil 3 mm : **319,90 €** (extrême haut de gamme) |
| **Self à noyau** (ferrite, « feron », tôles) | pour les grosses valeurs (2-10 mH) | DCR faible à petit prix ; risque de saturation à forte puissance si le noyau est sous-dimensionné | Mundorf F71 3,3 mH ferrite fil 0,71 mm (DCR 1,11 Ω) : **13,90 €** |
| **Condensateur film** (MKP polypropylène, MKT polyester) | 400 V ; 1-30 µF typiques dans l'aigu | tolérance (±2-5 %) ; les écarts audibles entre bons MKP sont un sujet de débat, non démontré en mesure | Jantzen Cross-Cap MKP 10 µF 400 V ±5 % : **9,00 €** |
| **Condensateur électrolytique bipolaire** | 20-100 µF (boomer, Zobel, baffle step) | moins cher et plus petit, tolérance ±5-10 % ; acceptable dans les cellules de grave | Jantzen EleCap 33 µF 100 V ±5 % : **2,80 €** ; Mundorf E-Cap 33 µF : **2,40 €** |
| **Résistance de puissance** | ciment, oxyde métallique (MOX), film | puissance (5-10 W sur le tweeter), valeur (des valeurs non standard s'obtiennent par mise en série ou en parallèle) | Intertechnik MOX10 10 W : **2,47-2,99 €** ; Mundorf MR10 10 Ω : **2,88 €** |
| **Support** | plaque de bois/MDF, colliers, colle chaude ; ou PCB | éloigner et orienter les selfs à 90° entre elles (couplage) | quelques € (estimation) ; un PCB dédié de filtre est possible (voir R4) |

Sources : fiches produits Audiophonics et Soundimports (liens en fin de rapport), consultées le 04/12/2026.

**Où ne pas économiser / où économiser** (synthèse) :
- La **DCR de la self en série avec le boomer** a un effet mesurable : une self ferrite à faible DCR vaut mieux qu'une self à air en fil fin de même prix.
- Les **condensateurs « audiophiles »** à 30-100 € pièce n'ont pas d'avantage démontré par la mesure sur un MKP correct. Des électrolytiques bipolaires conviennent dans les cellules de grave.
- La **tolérance** compte plus que la « marque ». Il vaut mieux mesurer les composants (LCR-mètre, environ 20-40 €, estimation) et appairer gauche et droite.

### 1.5 Nombre de composants par enceinte (ordre de grandeur)

| Enceinte | Topologie typique | Composants (L / C / R) | Total | Coût composants (éco / médian / haut) — **estimation** |
|---|---|---|---|---|
| **Satellite / surround / Atmos 2 voies simple** (coupé à 80 Hz vers le caisson) | ordre 2 + L-pad | 2 L / 2-3 C / 2 R | **6-8** | 12 € / 25 € / 60 € |
| **Bibliothèque ou frontale 2 voies « sérieuse »** | ordre 2-3 + L-pad + Zobel ou notch + baffle step | 3-5 L / 4-7 C / 2-4 R | **10-15** | 25 € / 50 € / 120 € |
| *Exemple publié* : Zaph Audio SB Acoustics 2 voies, LR4 à 2 kHz | — | 5 L / 7 C / 3 R | **15** | 78,70 $ (Madisound, prix de 2009) |
| **Centrale MTM** (2 boomers + 1 tweeter, 2 voies) | comme un 2 voies, mais boomers en parallèle (4 Ω) : selfs de plus forte valeur ou fil plus gros | 3-5 L / 4-7 C / 2-4 R | **10-16** | 30 € / 60 € / 150 € |
| **Centrale ou colonne « 2,5 voies »** | un boomer coupé plus bas (une self en plus) | +1-2 L, +1-2 C | **12-18** | 35 € / 70 € / 160 € |
| **3 voies** (grave / médium / aigu) | passe-bas, passe-bande médium (L + C), passe-haut, atténuations, corrections | 4-8 L / 6-12 C / 3-6 R | **14-25** | 50 € / 100 € / 250 €+ |
| **Large bande** | aucun filtre (parfois une cellule de correction) | 0-3 | **0-3** | 0-15 € |
| **Caisson** | **pas de filtre passif** : le passe-bas est fait par l'AVR ou la plaque d'ampli (un passe-bas passif à 80 Hz demanderait des selfs de plusieurs dizaines de mH) | — | 0 | 0 |

Méthode d'estimation : prix unitaires ci-dessus. Gamme éco : ferrite, électrolytiques bipolaires dans le grave, MKP « standard » de 1-4 € (estimation), MOX. Gamme médiane : selfs à air dans l'aigu, MKP Jantzen ou équivalent. Gamme haute : selfs à air en gros fil, condensateurs premium. **Le coût est multiplié par le nombre d'enceintes** : pour un 7.1.4, 11 filtres, soit 150 à 1 300 € de composants selon la gamme (estimation). C'est un poste important de la branche B (voir S1).

### 1.6 Les limites du passif

- **Pertes** : les résistances et les selfs gaspillent de la puissance et réduisent l'amortissement du boomer par l'ampli.
- **Réglage figé** : chaque modification demande de dessouder et de racheter des composants. Sans mesure, le résultat est approximatif (premier risque d'un projet DIY, voir R2).
- **Pas de correction de pièce** : celle-ci est déléguée à l'AVR (Audyssey, YPAO, Dirac, ARC…).
- **Avantage décisif en branche B** : l'enceinte se branche sur n'importe quel ampli A/V, il n'y a ni alimentation ni électronique active dans l'enceinte, et la longévité est quasi illimitée.

---

## 2. Filtrage actif et DSP

### 2.1 Principe

Le filtre actif est placé **avant** l'amplification, sur le signal de niveau ligne (≈ 1 V). Il faut alors **un canal d'ampli par haut-parleur** : 2 canaux pour une 2 voies, 3 pour une 3 voies. Aujourd'hui, le filtre actif est presque toujours **numérique (DSP)** : un processeur calcule le filtre, qui se règle depuis un PC. Il permet en plus :
- des pentes quelconques (LR4, LR8, Butterworth…) sans coût ;
- l'égalisation paramétrique (PEQ) pour corriger la réponse du HP ;
- des **retards** (alignement temporel des HP, distances des enceintes) ;
- la gestion du grave (bass management) et le réglage du caisson ;
- parfois des filtres **FIR** (correction de phase), selon la puissance du DSP.

### 2.2 Puces et cartes courantes

| Produit | Cœur | E/S | Programmation | Prix constaté | Remarques |
|---|---|---|---|---|---|
| **ADAU1701** (Analog Devices) | DSP 28/56 bits, 50 MIPS, **1 024 instructions par échantillon** à 48 kHz | 2 CAN + 4 CNA intégrés | SigmaStudio (gratuit, Windows), programmateur USB nécessaire | puce : quelques € | suffisant pour une enceinte 2 voies ou un 2.1 ; filtres IIR seulement, FIR très limité |
| **Wondom JAB5** (AA-JA33286) | ADAU1701 + ampli classe D | 4 × 100 W / 6 Ω (ou 2 × 100 W + 1 × 200 W) ; entrées Bluetooth 5.0, ligne, I2S | SigmaStudio via programmateur **ICP5** (non inclus) ; alimentation 10-39 V DC non incluse | **69,90 €** (Audiophonics) ; ICP5 : **24,75-29,95 €** (Soundimports) | « tout-en-un » idéal pour une enceinte active 2 voies stéréo ou un 2.1. Un avis client signale que l'entrée I2S remplace le Bluetooth |
| **Wondom JAB4** | ADAU1701 + TPA3118 | 4 × 30 W / 8 Ω | idem | page Audiophonics (prix non relevé) | pour le PC ou de petites enceintes |
| **Wondom APM2** | ADAU1701 (carte « noyau » seule) | 2 entrées, 4 sorties analogiques | SigmaStudio + ICP | environ 25 € HT (Farnell, par 10) | à associer à des amplis séparés |
| **Dayton Audio DSP-408** | ADAU1701 en boîtier | 4 entrées, 8 sorties | logiciel PC/app | 169 € indicatif (on-mag) ; 215-259 € chez Masori et Soundimports | boîtier fini ; alimentation US (adaptateur nécessaire) |
| **ADAU1452** (Analog Devices) | DSP 32 bits, 294,9 MHz, **6 144 instructions par échantillon** à 48 kHz, ASRC, S/PDIF | aucun convertisseur intégré : CAN/CNA externes (ex. CS42448, 6 in / 8 out) | SigmaStudio | puce : environ 8-9 $ ; carte ADAU1452 + CS42448 (Chine) : environ 70 £ (OnBuy) ; carte d'évaluation officielle : 244-298 € HT, **obsolète** | 6 fois plus puissant que l'ADAU1701 : des filtres 3 voies stéréo ou multicanal, du FIR court |
| **miniDSP 2x4 HD** | SHARC/ADAU (boîtier) | 2 entrées, 4 sorties, USB audio, Toslink | plugins miniDSP (sans SigmaStudio) | **239-279 €** (Masori, Audiophonics) | référence « grand public » du filtrage actif 2 voies ou de l'intégration de caissons |
| **miniDSP Flex Eight / Flex HT** | SHARC ADSP21489 | 8 sorties ; Flex HT : **HDMI ARC/eARC + USB, 8 canaux LPCM**, sans décodage Dolby/DTS | plugins + Dirac Live (option) | Flex HT : environ **662-800 €** (Soundimports) ; Flex HTx : 1 299 € (Masori) | processeur 7.1 « LPCM seulement », la source doit décoder |
| **miniDSP Flex HT+ / HTx+** (annoncés en novembre 2026) | SHARC 400 MHz | **décodent Dolby Atmos, TrueHD, DD+, DTS:X, DTS-HD MA** depuis l'HDMI eARC ; **8 canaux** ; Dirac Live (bande limitée incluse) | — | **1 099 € / 1 699 €** (on-mag, 17/11/2026) | 8 canaux seulement : au mieux un 5.1.2 ou un 7.1 |
| **miniDSP Tide16** | — | **16 canaux** décodés depuis l'HDMI, jusqu'à 9.1.6 ; Dirac Live, Bass Control et ART inclus | — | **3 500 $** à son lancement ; prix européen non confirmé (fiches Audiophonics et Soundimports) | processeur Atmos complet à associer à des amplis séparés. Pas d'upmixer, d'après le support miniDSP |
| **PC + logiciel** (Equalizer APO sous Windows, CamillaDSP sous Linux) | CPU du PC | autant de sorties que la carte son | configuration texte ou interface | gratuit | un 2 voies FIR en 2 048 points prend moins de 2 % d'un cœur (diyAudio, forum). Il faut un pilote qui expose vraiment les 8 canaux |

Sources : fiches Analog Devices, Audiophonics, Soundimports, Masori, on-mag, StereoNET, support miniDSP ; forums diyAudio (signalés comme tels).

### 2.3 Passif vs actif/DSP : comparaison

| Critère | Filtre passif | DSP + amplis multiples |
|---|---|---|
| Coût du filtre lui-même | 15-250 €/enceinte (estimation, §1.5) | 25-280 € pour 2-4 voies (carte + programmateur), mutualisable |
| Coût de l'amplification | 1 canal par enceinte (AVR) | **1 canal par HP** : ×2 en 2 voies, ×3 en 3 voies |
| Réglage | figé, à refaire au fer à souder | logiciel, illimité, réversible |
| Qualité de filtrage possible | bonne, mais coûteuse aux ordres élevés | excellente (pentes raides, retards, PEQ) |
| Correction de pièce | par l'AVR | intégrée (PEQ, Dirac sur miniDSP) |
| Compatibilité | n'importe quel ampli A/V | demande une source ligne et une alimentation 230 V par enceinte ou un bloc central |
| Courbe d'apprentissage | conception du filtre (simulation) | conception + **outil logiciel** (SigmaStudio, plugins) + gestion des gains et des niveaux |
| Risques | erreur de valeur → tonalité ; rarement destructif | **bruit de souffle** au tweeter (niveaux mal réglés), « plop » à la mise sous tension, programme effacé ou erroné → risque pour les tweeters |
| Pertinence par branche | **branche B** (obligatoire si AVR passif) | **branche A** (naturel), hybride possible : AVR avec sorties pré-ampli → DSP → amplis |

**Formule hybride à connaître** : on peut garder un filtre passif dans chaque enceinte *et* un DSP global pour la correction de pièce et le caisson (miniDSP 2x4 HD entre la sortie caisson de l'AVR et un ou deux caissons, usage courant). C'est le meilleur rapport efficacité/complexité en branche B.

---

## 3. Amplification

### 3.1 Classes d'amplification (vulgarisation)

| Classe | Principe simplifié | Rendement | Chaleur | Usage DIY |
|---|---|---|---|---|
| **AB** | transistors qui « suivent » le signal en continu | 50-60 % à pleine puissance, bien moins en usage réel (estimation, valeurs classiques) | gros dissipateurs, transformateur lourd | encore présent dans les AVR (étages de sortie) et les kits « audiophiles » ; coûteux et lourd en multicanal |
| **D** | transistors en commutation rapide (centaines de kHz) + filtre de sortie | **> 90 %** (fiche TPA3255 Audiophonics : « efficacité > 90 % ») | petit dissipateur, alimentation à découpage légère | **le standard du DIY multicanal** : petit, froid, peu cher ; les bons modules mesurent aussi bien ou mieux que l'AB |

Le principe d'un classe D intégré (TPA3116, TPA3255) est le **pont (BTL)** : les deux bornes de sortie HP sont actives. **Il ne faut jamais relier entre elles les bornes « − » de plusieurs canaux, ni les relier à la masse** (piège classique lors de la mesure ou du branchement d'un caisson par entrée haut niveau). Cela se déduit du fonctionnement en pont des TPA31xx ; à vérifier sur la notice de chaque module.

### 3.2 Modules et puces courantes

| Puce / module | Puissance (constructeur ou revendeur) | Alimentation | Prix constaté (TTC) | Niveau | Remarques |
|---|---|---|---|---|---|
| **TPA3116D2** (TI) — cartes XH-M543, Wondom AA-AB32178… | 2 × 50 W / 4 Ω (2 × 30 W / 8 Ω) ; les « 2 × 120 W » chinois sont des valeurs crête fantaisistes | 12-24 V DC | XH-M543 : **11-12 €** (rcl.lt, eBay) ; Audiophonics 2.1 : **18,90 €** ; Wondom AA-AB32178 : **26,90 €** | entrée | idéal sur PC, pour les surround, l'Atmos et la petite puissance ; qualité variable selon le fabricant de la carte |
| **TPA3255** (TI) | Audiophonics : 2 × 160 W / 4 Ω à 1 % THD (2 × 80 W / 8 Ω) ; Wondom AAM8 (2 puces) : 2 × 300 W / 4 Ω | 24-48 V DC | carte Audiophonics : **49,90 €** ; Wondom AAM8 : **89 €** ; cartes chinoises « 2 × 300 W » : **24-42 €** port compris (eBay, Fruugo) | milieu | la puce la plus utilisée en DIY « sérieux ». Mesures publiées : Fosi V3, environ 140 W / 4 Ω à 0,02 % THD sur une alimentation de 48 V (relais forum de mesures ASR) ; SINAD de 95 dB à 5 W / 4 Ω sur une carte DIY (diyAudio) |
| **TPA3244** — Wondom **GAB8** | **10 canaux × 50 W / 4 Ω** (3 sorties dédiées au caisson), configurations 7.3 / 7.1 / 6.2 / 5.1 / 4.2 | 15-30 V DC (non fournie) | **79 €** (Audiophonics) | entrée-milieu | **entrée USB-C 7.1 intégrée** (24 bits / 48 kHz, sans pilote) : un **« ampli PC 7.1 » quasi clé en main**. Pas de DSP ni de bass management documentés : à vérifier |
| **IRS2092** (Infineon) | pilote de classe D discret ; cartes 2 × 100-500 W | symétrique ±35-80 V | cartes chinoises de 30 à 100 € (estimation, non relevé) | milieu | demande une alimentation symétrique (transformateur ou SMPS) : plus complexe |
| **ICEpower 125ASX2** | 2 × 120-215 W / 4 Ω ou 1 × 450 W en pont, **alimentation secteur intégrée** | 230 V AC direct | environ **105 €** (Soundimports, listing de marque ; des prix supérieurs existent ailleurs) ; ICEpower 250ASX2 : 2 × 230 W | milieu-haut | module **avec alimentation intégrée** : pas d'alimentation à concevoir, mais le module est relié au 230 V |
| **Hypex NC252MP** (Ncore) | 2 × 250 W / 4 Ω, alimentation intégrée | 230 V AC | **214,83-259,95 €** (Soundimports) | haut | performances de référence ; NCx252MP (NcoreX) dans les amplis finis Audiophonics à partir de 439 € (reconditionné) |
| **Purifi 1ET400A** | 1 × 425 W | alimentation externe | prix non relevé (Audiohum) | très haut | état de l'art de la mesure ; investissement par canal élevé |
| **Hypex FusionAmp FA123 / FA253** | plaque **3 voies avec DSP** : FA123 2 × 125 W + 100 W ; FA253 2 × 250 W + 100 W | 230 V intégré | FA123 : **413-500 €** ; FA253 : **537-650 €** (Soundimports, Masori) | haut | « enceinte active haut de gamme clé en main » : DSP + 3 amplis + alimentation dans une plaque arrière |

### 3.3 Puissance réellement nécessaire

**Règles physiques** (Sound & Vision, theatercalc, Extron) :
- la **sensibilité** d'une enceinte est le niveau à 1 m pour 1 W (ou 2,83 V) : 84-90 dB pour une enceinte DIY classique ;
- **doubler la puissance = +3 dB** seulement ; décupler = +10 dB ;
- **doubler la distance = −6 dB** en champ libre. En pièce, les réflexions compensent une partie de cette perte (« gain de pièce », compté ici à +3 dB pour les satellites et +8 dB pour le caisson, estimation) ;
- la **référence cinéma** (Dolby/THX) correspond à 85 dB moyen et **105 dB en crête par canal**, avec **115 dB** pour le canal LFE (Sound & Vision) ; la plupart des foyers écoutent **10 à 15 dB en dessous** (theatercalc).

Formule : `P (W) = 10^((SPL visé − sensibilité + 20·log10(distance) − gain de pièce) / 10)`

| Scénario (calcul, estimation) | 90 dB crête | 95 dB crête | 100 dB crête | 105 dB crête (référence) |
|---|---|---|---|---|
| Salon, 3 m, enceinte 87 dB, +3 dB de pièce | 9 W | 28 W | 90 W | **285 W** |
| Salon, 2,5 m, enceinte 87 dB | 6 W | 20 W | 62 W | 198 W |
| Salon, 3 m, enceinte 90 dB | 5 W | 14 W | 45 W | 143 W |
| **PC**, 0,8 m, enceinte 84 dB, sans gain | 2,5 W | 8 W | 25 W | — |

| Caisson (calcul, estimation) : 3 m, 88 dB/1 W/1 m, +8 dB de gain de pièce | 105 dB | 110 dB | 115 dB (référence LFE) |
|---|---|---|---|
| Puissance | 71 W | 226 W | **715 W** |

**Lecture pratique** :
- **Avec bass management à 80 Hz**, les satellites ne reçoivent plus le grave, qui concentre l'essentiel de l'énergie et de l'excursion. Les crêtes de 105 dB restent rares. **50-100 W/canal** sous 4-8 Ω en salon et **10-30 W/canal** sur PC sont des cibles réalistes. Un TPA3255 (80-160 W) couvre largement le salon, un TPA3116 (30-50 W) le PC et les surround/Atmos.
- La sensibilité pèse lourd : **+3 dB de sensibilité divise par deux la puissance requise** (Sound & Vision). Pour un AVR d'entrée de gamme (« 80 W par canal » annoncés sur 2 canaux, beaucoup moins tous canaux en charge), des enceintes de 88-90 dB sont plus confortables que des 84-85 dB.
- Le **caisson** est le vrai consommateur de puissance : 250-700 W pour viser 110-115 dB, d'où les plaques de 250 à 1 200 W. C'est aussi pour cela que deux caissons aident : chacun gagne environ 3 dB quand ils jouent ensemble (règle générale, voir R1).

### 3.4 Plaques d'ampli pour caisson

Une « plaque » est un module à monter à l'arrière du caisson. Elle contient l'alimentation 230 V, l'ampli, un passe-bas réglable, la phase et la mise en veille automatique, parfois un DSP.

| Modèle | Puissance | Fonctions | Prix constaté (TTC) |
|---|---|---|---|
| Wondom AA-AB31282 (module, pas une plaque) | 1 × 200 W / 3 Ω | ampli seul, 15-36 V DC | prix non affiché |
| Monacor SAM-200D | 200-280 W / 4 Ω | plaque complète | **180-259 €** (Soundimports, Audiophonics) |
| Monacor SAM-300D | 300 W / 4 Ω (420 W au total) | plaque complète | **192-250 €** (Hifisound, Soundimports) |
| Dayton SPA250DSP | 250 W / 4 Ω | DSP : 5 PEQ, réglage par logiciel PC, sorties filtrées passe-haut | **369 €** neuf (Audiophonics) ; 329 € reconditionné |
| Dayton SPA300-D (boîtier de table, pas une plaque) | 300 W RMS | passe-bas 40-200 Hz 18 dB/oct, phase, auto-veille, +6 dB à 30 Hz | **239,91 €** |
| Dayton SPA500DSP / SPA1200DSP | 500 / 1 200 W | DSP | pages Audiophonics (prix non relevé) |
| miniDSP PWR-ICE125 / ICE250 | 450 / 630 W / 4 Ω | ICEpower ASX2 + DSP | pages Audiophonics (prix non relevé) |
| Hypex FusionAmp FA501 / FA502 (gamme) | jusqu'à 500 W | DSP complet | voir R8 (prix non relevé ici) |

**En branche B**, la plaque se branche sur la sortie « Sub/LFE » de l'AVR. Le passe-bas de la plaque est alors réglé au maximum (ou désactivé), car le bass management est fait par l'AVR. Un **caisson passif + ampli externe** (ampli « pro » ou TPA3255 en pont) est une alternative moins chère mais moins intégrée.

### 3.5 Amplis multicanaux finis (repères)

À titre de comparaison pour la branche A ou une approche hybride : Emotiva BasX A7 (7 × 90 W) à 899 £ chez Richer Sounds ; Emotiva XPA-7 Gen3 (classe AB) bien plus cher. Un AVR complet de 7 canaux coûte moins cher qu'un ampli de puissance 7 canaux de marque : **l'amplification multicanal du commerce est donc bon marché lorsqu'elle est intégrée à un AVR**. Le DIY n'y gagne que pour des canaux supplémentaires (Atmos, 2e caisson) ou pour des enceintes actives multi-voies.

---

## 4. Décodage multicanal depuis un PC

### 4.1 Les sorties possibles

| Sortie PC | Ce qu'elle transporte | Canaux max | Matériel requis côté enceintes | Remarques |
|---|---|---|---|---|
| **Analogique carte mère** (Realtek, jacks 3,5 mm vert / noir / orange / gris) | PCM décodé par le PC | **7.1** (8 canaux) | amplis (ou enceintes actives) à entrées ligne | gratuit ; qualité variable (bruit possible) ; bass management médiocre ou absent dans le pilote |
| **Carte son USB 7.1** : Creative Sound Blaster X4 | idem | 7.1 analogique | idem | **122-149 €** ; 114 dB SNR (fabricant) |
| ASUS Xonar U7 MKII | idem | 7.1 | idem | **88-138 €** (revendeurs UE) ; 49 € d'occasion |
| **Interface audio pro** Behringer UMC1820 | idem, pilote ASIO/WDM | **10 sorties ligne** jack 6,35 mm | idem (sorties symétriques) | **169 €** (Thomann FR) ; vérifier que le pilote Windows expose bien 8 canaux « WDM » aux jeux et lecteurs (limite signalée sur certaines interfaces pro) |
| **USB vers ampli 7.1 intégré** : Wondom GAB8 | PCM 7.1, 24/48 | 10 canaux amplifiés × 50 W | HP directement (passifs) | **79 €** + alimentation 15-30 V |
| **USB 8 canaux vers DSP** : miniDSP Flex HT | PCM 8 canaux | 8 | amplis | 662-800 € ; ajoute Dirac et bass management |
| **HDMI (GPU) vers AVR** | **LPCM jusqu'à 7.1** ; bitstream Dolby TrueHD/Atmos, DTS-HD MA/DTS:X | 8 PCM (HDMI 1.x) | **ampli A/V ou processeur** | solution standard de la branche B ; l'AVR doit annoncer ses capacités (EDID) |
| **DisplayPort natif** | PCM 8 canaux, **pas de bitstream** | 8 | écran ou adaptateur | un adaptateur actif DP→HDMI **ne laisse pas passer le bitstream HD** |
| **S/PDIF optique ou coaxial** | **PCM stéréo** ; Dolby Digital 5.1 (640 kbit/s) ; DTS 5.1 (1,5 Mbit/s) | 5.1 **compressé** | ampli ou décodeur | les jeux n'y sortent du 5.1 que via un encodeur temps réel (Dolby Digital Live / DTS Interactive). Ces options ne sont plus exposées par défaut dans les pilotes Realtek récents (déblocages non officiels) |
| **HDMI ARC** (TV → barre/AVR) | PCM 2.0, DD/DD+ (Atmos DD+ possible), DTS | 5.1 compressé, stéréo PCM | — | ce n'est pas une sortie PC : ARC/eARC ne concernent pas les cartes graphiques |
| **HDMI eARC** | LPCM jusqu'à 32 canaux (HDMI 2.1), TrueHD/Atmos, DTS-HD/DTS:X | 7.1.4 et plus (encodé) | AVR ou processeur eARC | via la TV |

Sources : r-htpc wiki « Audio » (synthèse de référence de la communauté HTPC) ; fiches Creative, ASUS, Thomann, Audiophonics ; forums TechPowerUp et Steam (Dolby Digital Live).

**Points critiques pour la branche A « PC »** :
1. **Bass management** : en sortie analogique ou USB directe, **aucun AVR ne redirige le grave des 5 ou 7 enceintes vers le caisson**. Avec des satellites coupés à 80 Hz, il faut le faire ailleurs : dans le PC (Equalizer APO sous Windows, CamillaDSP sous Linux), dans un DSP (miniDSP, ADAU1452), ou en partie dans la plaque du caisson (entrées haut niveau, avec sortie passe-haut pour les seules frontales). C'est le point technique le plus souvent oublié dans un « 5.1 PC DIY ».
2. **Configuration Windows** : déclarer « 5.1 » ou « 7.1 » dans le panneau Son. Les jeux mixent alors nativement en 5.1/7.1 PCM. Les films (TrueHD/DTS-HD) sont décodés **par le logiciel de lecture** (VLC, MPC-HC, Kodi… qui embarquent les décodeurs du cœur 7.1) et sortis en PCM 7.1. Les métadonnées Atmos et DTS:X (hauteur, objets) sont alors **ignorées** et seul le « lit » 7.1 est restitué (déduit des capacités LPCM 7.1 ; à vérifier selon le lecteur).
3. **Extracteurs HDMI** (OREI, DVDO, J-Tech…) : ils récupèrent l'audio d'une liaison HDMI. Les modèles relevés sortent le 7.1 **uniquement sur une sortie HDMI « audio »** (vers un AVR) ; leurs sorties analogiques et optiques restent en **stéréo PCM ou 5.1 compressé**. Les boîtiers « HDMI → 8 × RCA » transmettent en général **seulement le LPCM 7.1**, sans décoder TrueHD ni DTS-HD (AVPro Edge, Muxlab, listings vendeurs). **Ils ne remplacent pas un décodeur Atmos.** Leur usage pertinent : sortir l'audio d'une console ou d'une box vers un AVR ancien sans HDMI 2.1.

### 4.2 Le PC comme source de la branche B (ampli A/V)

PC → HDMI (carte graphique) → AVR → TV (ou écran) : c'est la configuration la plus complète.
- **PCM 7.1** pour les jeux et tout le reste. L'AVR peut **upmixer** vers les enceintes de hauteur (Dolby Surround, DTS Neural:X) : on obtient des effets « en hauteur » sans contenu Atmos.
- **Bitstream** (le PC transmet le flux encodé sans le décoder) des films TrueHD/Atmos et DTS-HD/DTS:X, en mode exclusif WASAPI. Le réglage « haut-parleurs » de Windows est alors ignoré (r-htpc).
- **Dolby Atmos for home theater** pour les jeux compatibles « spatial sound » : voir §5.3.
- Conseil de la communauté : brancher le PC **directement sur l'AVR** plutôt que de passer par l'ARC/eARC de la TV (perte de formats, latence).

---

## 5. Dolby Atmos et DTS:X : ce que cela suppose

### 5.1 Canaux vs objets (vulgarisation)

- **Format à canaux** (5.1, 7.1) : chaque piste du film correspond à une enceinte précise.
- **Format à objets** (Atmos, DTS:X) : le film contient un **« lit »** de canaux (jusqu'à 7.1.2 en Atmos) et des **objets** sonores accompagnés de **coordonnées 3D (métadonnées)**. À la lecture, un **moteur de rendu** (« renderer ») calcule, pour *votre* disposition (5.1.2, 7.1.4, 9.1.6…), ce que doit jouer chaque enceinte. Un même film s'adapte donc à 7, 11 ou 16 enceintes.
- Conséquence : il faut **un décodeur + renderer sous licence** au bout de la chaîne, qui connaisse le nombre et la position des enceintes.

### 5.2 Licences : pourquoi le DIY ne peut pas décoder l'Atmos

- Dolby ne licencie ses technologies qu'à des **entreprises** (fabricants d'appareils grand public, sous forme de puces ou de logiciel). La procédure demande des informations financières sur la société et des frais de licence initiaux (professional.dolby.com, « Getting licensed », « Apply for a consumer license »).
- Les **puces déjà « décodeur Dolby »** ne sont vendues qu'à des **licenciés** ou à leurs agents d'achat autorisés (Dolby handbook, « Selling to an OEM's authorized purchasing agent »). Même les échantillons d'évaluation sont limités à 25 puces par OEM.
- Côté forums DIY (diyAudio) : les cartes SHARC « Melody » avec codecs en ROM sont réservées aux détenteurs de licence. Il n'existe **aucun décodeur Atmos libre et légal** (avis de forum, cohérent avec les conditions Dolby). Même situation pour DTS:X (licence Xperi/DTS).
- **Conclusion** : pour tout système « .2 » ou « .4 » (5.1.2, 7.1.4, 7.2.4), il faut **acheter un décodeur du commerce**, quel que soit le degré de DIY du reste.

### 5.3 Windows : Dolby Access, Windows Sonic, DTS Sound Unbound

| Mode « Spatial sound » de Windows | Sortie | Pour des enceintes ? | Coût | Ce qui se passe |
|---|---|---|---|---|
| **Windows Sonic for Headphones** | casque (stéréo binaurale) | **non** | gratuit | virtualisation au casque seulement |
| **Dolby Atmos for Headphones** | casque | non | add-on payant dans Dolby Access | idem, version Dolby |
| **Dolby Atmos for home theater** | **HDMI** vers AVR, barre de son ou TV Atmos | **oui, mais via un AVR Atmos** | **gratuit** (application Dolby Access) | Windows **encode en temps réel** les sons des jeux et applications « spatial sound » (lit 7.1.4 + 20 objets dynamiques) dans un flux Dolby (MAT), que **l'AVR décode**. L'AVR affiche « Multi-In » ou « Dolby MAT » (r-htpc) |
| **DTS:X for home theater** | HDMI vers AVR DTS:X | oui, via un AVR | application DTS Sound Unbound | lit 8.1.4.4, 32 objets dynamiques (Windows 22621 et ultérieurs) |
| **DTS Headphone:X** | casque | non | payant | — |

Source : Microsoft Learn, « Spatial Sound for app developers » (mis à jour le 15/04/2026) ; Dolby, page Dolby Access ; r-htpc wiki.
- L'option « Dolby Atmos for home theater » **n'apparaît que si l'appareil HDMI branché déclare l'Atmos** (Microsoft Q&A). Une chaîne PC → TV → eARC peut la faire disparaître.
- Le lit statique du mode Atmos home theater est de **12 canaux (7.1.4)**. Celui des modes casque va jusqu'à 17 (8.1.4.4).
- **Pour une branche A sans AVR** (PC → carte son → amplis DIY) : **pas d'Atmos ni de hauteur**, au maximum **7.1 PCM**.

### 5.4 Les décodeurs du commerce : options et prix

| Option | Canaux décodés | Pré-sorties pour amplis DIY | Prix constaté | Remarques |
|---|---|---|---|---|
| **AVR d'entrée de gamme Atmos** : Denon AVR-X1800H | 7.2 ou 5.1.2 (7 canaux amplifiés) | **sorties caisson seulement** (pas de pré-sorties complètes, d'après des comparateurs contradictoires : à vérifier dans la notice) | **589-649 €** (Amazon DE, LDLC) | branche B 5.1.2 minimum ; voir R5 |
| AVR milieu de gamme : Marantz Cinema 70s | 7.2 | **pré-sorties 7.2** | **705-849 €** (Fnac, LDLC, Darty ; remplacé par une « Série 2 ») | permet de piloter des amplis ou enceintes actives DIY sur certains canaux |
| AVR 9.4 / 11.4 : Denon AVC-X3800H | 9 canaux amplifiés, **11.4 en traitement** (7.1.4 avec 2 canaux d'ampli externes) | **pré-sorties 11.4** | **1 290-1 800 €** ; remplacé par le X3900H | point d'entrée du **7.1.4 / 7.2.4** « tout-AVR » ou hybride |
| Processeur miniDSP Flex HT+ / HTx+ | Atmos, DTS:X, **8 canaux** | 8 sorties RCA ou symétriques | **1 099 / 1 699 €** | pour la **branche A salon** (amplis DIY) jusqu'au 5.1.2 ou 7.1 |
| Processeur miniDSP Tide16 | **16 canaux**, jusqu'à 9.1.6 | 16 sorties | environ **3 500 $** (prix UE non confirmé) | branche A salon 7.1.4 / 7.2.4 entièrement DIY côté amplis ; coût du décodeur élevé |
| Barre de son Atmos | — | non | voir R5 | sans objet pour le DIY |

**Point clé pour la question centrale (coût)** : en Atmos, **le décodeur est un poste incompressible** (≈ 600 € pour du 5.1.2, ≈ 1 300-1 800 € pour du 7.1.4 avec pré-sorties). Le DIY de l'amplification n'évite pas ce poste, il s'y ajoute. Pour la branche A salon, un « AVR avec pré-sorties + amplis DIY » coûte en général **plus** qu'un AVR seul (estimation, à chiffrer en S1). Le DIY ne devient intéressant que pour des enceintes **actives multi-voies avec DSP**, qui visent une qualité supérieure.

---

## 6. Alimentation, protection, mise sous tension, sécurité 230 V

### 6.1 Architectures d'alimentation (de la plus sûre à la plus exigeante)

| Niveau | Solution | Exemple et prix | Sécurité | Commentaire |
|---|---|---|---|---|
| 1 — **le plus sûr** | **bloc externe certifié** (type alimentation de portable), 24-48 V DC, l'appareil DIY ne voit que de la très basse tension | blocs 24 V / 5 A, 48 V / 5 A (environ 25-60 €, estimation) | **aucune manipulation du 230 V** | idéal pour le PC, le GAB8, les TPA3116/3255 de moins de 150 W |
| 2 | **alimentation à découpage « open frame »** dans le boîtier | Mean Well **LRS-350-36** (36 V, 9,7 A, 350 W) : **49,90 €** (Audiophonics) | 230 V présent dans le boîtier | demande : embase IEC avec fusible et interrupteur, **mise à la terre** du châssis métallique et de la borne PE de l'alimentation, capot sur les bornes, gaines thermo, serre-câbles, distances d'isolement |
| 3 | **module ampli à alimentation intégrée** (ICEpower ASX2, Hypex NC252MP, plaques Hypex ou Monacor, plaques de caisson) | 105-650 € | 230 V câblé sur le module | câblage secteur réduit à l'embase et au module ; boîtier et terre restent à soigner |
| 4 | **alimentation linéaire** (transformateur torique + redresseur + condensateurs) | — | 230 V + condensateurs chargés | lourde et coûteuse ; utile pour les amplis AB ou IRS2092 symétriques ; courant d'appel → soft-start |

Règles simples de dimensionnement (estimation) : un ampli classe D consomme en moyenne une fraction de sa puissance nominale. En home-cinéma, une alimentation d'environ **50-60 % de la somme des puissances nominales** suffit grâce au faible facteur de crête moyen ; les condensateurs absorbent les crêtes. Il faut respecter la **plage de tension** du module : la puissance dépend du carré de la tension (TPA3255 : 2 × 160 W à 4 Ω seulement près de 40-48 V).

### 6.2 Protection des haut-parleurs et mise sous tension

- **« Plop » à l'allumage ou à l'extinction** : surtout avec les DSP, qui démarrent sans programme pendant quelques centaines de ms, et avec les amplis AB. Solution : **temporisation par relais** (sortie HP connectée 2-5 s après la mise sous tension, déconnectée à l'extinction).
- **Protection contre le continu (DC)** : si un ampli tombe en panne, une tension continue en sortie brûle les bobines (tweeter en premier). Les modules à relais détectent le DC (seuil de 2-3 V selon un avis client) et coupent.
  - Modules Audiophonics : LJM 15 A **8,90 €** ; module temporisation + protection V1.1 **12,90 €** ; modules UPC1237 (puce NEC dédiée).
  - **Attention** : la plupart de ces modules sont conçus pour des amplis **à masse commune** (AB). Sur des classe D en pont (BTL), il faut un module compatible ou se contenter des protections internes de la puce (TPA3255 : surtension, surintensité, court-circuit selon le fabricant du module).
- **Protection du tweeter en passif** : condensateur série (toujours présent) ; éventuellement une résistance ou une ampoule (pratique ancienne, peu utilisée aujourd'hui).
- **DSP** : programmer **d'abord** les passe-hauts des tweeters, vérifier à bas niveau, enregistrer le programme en EEPROM (auto-boot), et le tester une fois l'alimentation coupée puis rétablie.
- **Bruit, ronflette et boucles de masse** : le PC + des amplis alimentés séparément + l'antenne TV forment des boucles de masse classiques. Remèdes : entrées symétriques, isolateur USB ou ligne, alimentation unique (estimation, pratique courante).

### 6.3 Cadre réglementaire (France/UE)

- **Directive Basse Tension 2014/35/UE** : s'applique aux matériels de 50 à 1 000 V alternatif. Elle impose au fabricant qui **met sur le marché** le respect des exigences de sécurité et le marquage CE (EUR-Lex, DGE).
- **Usage personnel** : selon le **Guide bleu** de la Commission (2022), un produit fabriqué pour son propre usage n'est en principe pas « mis sur le marché ». Un appareil DIY **non vendu et non donné** ne relève donc pas de l'obligation CE. Exception : les textes qui couvrent explicitement la fabrication pour usage propre (machines, ATEX…, pas la basse tension). **Vendre ou donner l'appareil** (revente d'occasion comprise) peut faire de son auteur un « fabricant » soumis aux obligations (interprétation de secondes sources juridiques ; à confirmer sur le texte du Guide bleu).
- Les obligations de **CEM** (perturbations électromagnétiques) suivent la même logique. Un classe D mal câblé peut cependant perturber la radio ou le Wi-Fi.
- **Responsabilité et assurance** : en cas d'incendie, l'assureur peut contester la prise en charge d'un appareil artisanal non conforme (point à vérifier dans le contrat ; estimation).
- **Bonnes pratiques minimales** (estimation, issues des normes de sécurité des appareils audio de type EN 62368-1) : appareil de **classe I** (châssis métallique relié à la terre) ou **classe II** (double isolation, boîtier isolant) ; fusible adapté côté primaire ; serre-câble ; aucun conducteur 230 V accessible ; ventilation ; pas de 230 V dans une enceinte sans capot interne (vibrations, laine de verre).

### 6.4 Recommandation pédagogique (sans orientation de projet)

Pour quelqu'un qui ne maîtrise pas l'électronique : la combinaison **« blocs externes certifiés + modules classe D basse tension »** (niveau 1) ou **« modules à alimentation intégrée »** (niveau 3) supprime l'essentiel du risque électrique. **Concevoir sa propre alimentation secteur** n'apporte quasiment aucune économie (une Mean Well de 350 W coûte 50 €). Les arbitrages faire / acheter sont détaillés en R4.

---

## 7. Synthèse par branche (ce que chaque branche implique en électronique)

| Élément | Branche A — PC (5.1 / 7.1) | Branche A — salon actif (jusqu'à 7.2.4) | Branche B — passif + AVR |
|---|---|---|---|
| Décodage | logiciel du PC (PCM 7.1 max, pas d'Atmos) | **décodeur du commerce obligatoire** (AVR à pré-sorties, Flex HT+, Tide16) | AVR (inclus) |
| Bass management | **à faire soi-même** (Equalizer APO, CamillaDSP ou DSP) | décodeur, ou DSP | AVR |
| Filtrage | passif dans chaque enceinte, ou DSP + amplis multiples | idem ; DSP « naturel » | **passif** (6-25 composants par enceinte) |
| Amplification | TPA3116 / GAB8 / JAB5 (10-50 W/canal suffisent) | TPA3255, ICEpower, Hypex (50-150 W/canal) + plaque caisson | AVR + plaque caisson |
| 230 V | évitable (blocs externes) | présent (plusieurs amplis), à traiter avec soin | seulement la plaque du caisson |
| Coût électronique indicatif (estimation, hors HP et coffrets) | **100-400 €** (carte son ou GAB8, amplis, alimentations, éventuel DSP) | **1 500-5 000 €+** (décodeur 1 100-3 500 €, amplis 300-1 500 €) | **600-1 800 €** (AVR 5.1.2 à 7.1.4) + **150-1 300 €** de filtres + plaque caisson 180-650 € |

---

## Hypothèses et incertitudes

1. **Puissance nécessaire** : calculs en champ libre avec un gain de pièce forfaitaire (+3 dB satellites, +8 dB caisson). Le gain réel dépend de la pièce, du placement et de la fréquence ; la sensibilité « 2,83 V » d'une enceinte 4 Ω surestime son rendement par watt. Ces chiffres sont des **ordres de grandeur**.
2. **Nombre et coût des composants de filtre** : fourchettes construites à partir d'un exemple publié (Zaph, 15 composants, prix de 2009) et de prix unitaires 2026 (Audiophonics, Soundimports). Le nombre réel dépend entièrement des HP et des mesures ; plusieurs références relevées sont en fin de série.
3. **Prix** : relevés le 04/12/2026 via des pages de revendeurs ou des extraits de recherche. Certains prix sont barrés ou promotionnels (Soundimports, Masori) ; d'autres n'ont pas pu être lus (prix « à déterminer »). Plusieurs AVR cités (Denon X1800H, X3800H, Marantz Cinema 70s) sont **remplacés ou en fin de série** : les successeurs sont à chiffrer en R5.
4. **Pré-sorties du Denon AVR-X1800H** : sources contradictoires (comparateurs). À vérifier dans la notice officielle avant de conclure à l'impossibilité de piloter des amplis externes.
5. **Wondom GAB8** : présence d'un DSP ou d'un bass management non documentée sur la fiche consultée.
6. **Décodage logiciel PC** : l'affirmation selon laquelle les lecteurs logiciels décodent le cœur 7.1 de TrueHD et DTS-HD MA en ignorant les objets Atmos et DTS:X repose sur la logique des formats et sur la documentation r-htpc. Le comportement exact dépend du lecteur.
7. **Réglementation** : l'exemption « usage propre » est tirée de commentaires juridiques du Guide bleu 2022, pas du texte intégral lu directement. Ceci n'est pas un avis juridique.
8. **Mesures d'amplis** : les valeurs pour le TPA3255 (Fosi V3, cartes DIY) proviennent de relais de forums (diyAudio, Audioholics) et du blog Archimago, pas des fiches ASR originales, qui n'ont pas été lues.
9. **miniDSP Flex HT+ / Tide16** : produits très récents (novembre 2026) ; prix européens et disponibilité à confirmer.

---

## Sources

Toutes consultées le 04/12/2026.

**Filtres passifs et composants**
- Son-Vidéo, « Bien choisir ses enceintes : le filtrage » : https://www.son-video.com/guide/bien-choisir-ses-enceintes-le-filtrage
- Audioholics, « Filter crossover types for loudspeakers » : https://www.audioholics.com/loudspeaker-design/filter-crossover-types-for-loudspeakers
- Wikipédia, « Linkwitz–Riley filter » : https://en.wikipedia.org/wiki/Linkwitz%E2%80%93Riley_filter
- Parts Express, Crossover FAQ : https://www.parts-express.com/crossover-faq
- Zaph|Audio, SB Acoustics 2-way parts list : https://zaphaudio.com/DLR/sb_parts_list.html
- Audiofanzine (forum), « Filtres passifs pour enceintes, les bons composants » : https://fr.audiofanzine.com/construction-d-enceintes/forums/t.527037,filtres-passifs-pour-enceintes-les-bons-composants.html
- Audiophonics, Intertechnik LU44/30-AG 1 mH : https://www.audiophonics.fr/fr/bobines-intertechnik-self-air-true-silver/intertechnik-lu44-30-ag-self-a-air-cuivre-argent-08mm-1mh-p-4598.html
- Audiophonics, Mundorf F71 3,3 mH : https://www.audiophonics.fr/en/bobines-mundorf-selfs-ferrite-f71/mundorf-f71-varnished-wire-ferrite-core-self-071mm-33mh-p-5673.html
- Audiophonics, Mundorf L300 3,3 mH : https://www.audiophonics.fr/fr/mundorf-mcoil-l/mundorf-l300-self-a-air-3mm-33mh-p-5114.html
- Audiophonics, Jantzen Cross-Cap 10 µF : https://www.audiophonics.fr/fr/condensateurs-cross-cap/jantzen-audio-cross-cap-condensateur-400v-10f-p-11770.html
- Audiophonics, Jantzen EleCap 33 µF : https://www.audiophonics.fr/fr/jantzen-elecap/jantzen-audio-elecap-condensateur-electrolytique-100v-33f-5-p-15474.html
- Audiophonics, Mundorf E-Cap 33 µF : https://www.audiophonics.fr/fr/mundorf-ecap/mundorf-e-cap-ecap100-br100-raw-condensateur-100vdc-32vac-33f-p-4266.html
- Soundimports, Intertechnik MOX10 : https://www.soundimports.eu/en/it-intertechnik-mox10-6-8.html ; https://www.soundimports.eu/en/it-intertechnik-mox10-18.html ; Mundorf MR10 : https://www.soundimports.eu/en/mundorf-mr10-10.html

**DSP**
- Analog Devices ADAU1701 : https://www.analog.com/en/products/adau1701.html (page inaccessible en direct, 503 ; données via le résumé de recherche et la fiche technique reproduite sur https://elcodis.com/parts/582077/ADAU1701JSTZ_p30.html)
- Analog Devices ADAU1452 : https://www.analog.com/en/products/adau1452.html (503 en direct ; données via le résumé de recherche) ; fiche technique : https://www-cce.cldnet.analog.com/media/en/technical-documentation/data-sheets/ADAU1452_1451_1450.pdf
- Audiophonics, Wondom JAB5 : https://www.audiophonics.fr/fr/modules-amplificateurs/wondom-jab5-aa-ja33286-module-amplificateur-class-d-bluetooth-50-dsp-adau1701-4x100w-6-ohm-p-15064.html
- Audiophonics, Wondom JAB4 : https://www.audiophonics.fr/en/amplifier-boards/wondom-jab4-aa-ja33285-amplifier-board-4-ways-tpa3118-bluetooth-50-dsp-adau1701-4x30w-8-ohm-p-15454.html
- Soundimports, Sure ICP5 : https://www.soundimports.eu/nl/sure-electronics-icp5.html
- Farnell, Sure APM2 : https://ie.farnell.com/multicomp-pro/sure-apm2/kernel-board-digital-audio-processor/dp/4199608
- OnBuy, carte ADAU1452 + CS42448 : https://www.onbuy.com/gb/p/adau1452-dsp-development-board-cs42448-6-in-8-out-decoder-board-support-spii2c~p245188623/
- DigiKey, EVAL-ADAU1452REVBZ : https://www.digikey.fr/en/products/detail/analog-devices-inc/EVAL-ADAU1452REVBZ/9809249
- Masori, miniDSP 2x4 HD : https://masori.de/en/products/2x4-hd ; Audiophonics : https://www.audiophonics.fr/fr/dsp-processeurs-av/minidsp-2x4-hd-intefacefiltre-numerique-firdac-24bit-192khz-p-10813.html
- Audiophonics / on-mag / Soundimports / Masori, Dayton DSP-408 : https://www.audiophonics.fr/fr/dsp-processeurs-av/dayton-audio-dsp-408-4x8-processeur-audio-numerique-dsp-adau1701-sigmadsp-2556bit-4-vers-8-canaux-p-13043.html ; https://on-mag.fr/index.php/video-hd/news/home-cinema/18100-dayton-audio-dsp-408-un-mini-dsp-pour-ameliorer-le-rendu-de-votre-installation ; https://masori.de/en/collections/homehifi-sale/products/dsp-408
- Soundimports, miniDSP Flex HT : https://www.soundimports.eu/en/minidsp-flex-ht.html ; Masori Flex HTx : https://masori.de/en/products/flex-htx-8x8
- Support miniDSP, « What is the Flex HT and what it isn't » : https://support.minidsp.com/support/solutions/articles/47001241416-what-is-the-minidsp-flex-ht-and-what-it-isn-t-
- on-mag, « miniDSP Flex HT+ et HTx+ » (17/11/2026) : https://on-mag.fr/index.php/multiroom/news/29180-minidsp-flex-ht-et-htx-deux-nouveaux-processeurs-compacts-dolby-atmos-et-dts-x-sur-8-canaux
- StereoNET, miniDSP Tide16 : https://www.stereonet.com/hi/news/minidsp-tide16-is-a-potent-atmos-av-processor ; Audiophonics Tide16 : https://www.audiophonics.fr/fr/preamplificateurs-et-processeurs-audio-video/minidsp-tide16-p-22348.html ; support miniDSP Tide16 : https://support.minidsp.com/support/solutions/articles/47001284751-tide16-facts-from-the-horse-s-mouth
- diyAudio (forum), Equalizer APO / CamillaDSP comme filtre actif : https://www.diyaudio.com/community/goto/post?id=6298371 ; CamillaDSP : https://github.com/spfenwick/camilladsp

**Amplification**
- Audiophonics, carte TPA3255 2 × 160 W : https://www.audiophonics.fr/en/amplifier-boards/amplifier-board-class-d-tpa3255-2x160w-4-ohm-p-16657.html
- Audiophonics, Wondom AAM8 : https://www.audiophonics.fr/en/amplifier-boards/wondom-aa-ab32495-aam8-p-22086.html
- Audiophonics, Wondom GAB8 : https://www.audiophonics.fr/en/amplifier-boards/wondom-gab8-p-18755.html
- Audiophonics, TPA3116D2 2.1 : https://www.audiophonics.fr/en/amplifier-boards/tpa3116d2-amplifier-module-class-d-2x50w-100w-volume-control-p-13068.html ; Wondom AA-AB32178 : https://www.audiophonics.fr/en/amplifier-boards/wondom-aa-ab32178-amplifier-module-tpa3116-class-d-2-x-50-watts-4-ohms-p-10052.html
- rcl.lt, XH-M543 : https://rcl.lt/en/products/aba062-digital-audio-amplifier-xh-m543-2x120-w-24-vdc-tpa3116d2
- Fruugo, TPA3255 2 × 300 W : https://www.fruugo.ie/tpa3255-2x300w-stereo-hifi-digital-power-amplifier-board-600w-class-d-audio-sound-amp-for-car-speaker-subwoofer-home/p-288554658
- Soundimports, ICEpower : https://www.soundimports.eu/en/brands/icepower/ ; Audiophonics 125ASX2 : https://www.audiophonics.fr/en/amplifier-boards/icepower-125asx2-class-d-stereo-mono-amplifier-module-2x215w-1x450w-4-p-17318.html
- Soundimports, Hypex NC252MP : https://www.soundimports.eu/en/nc252mp-2x250w-amp-board.html
- Audiohum, Purifi 1ET400A : https://www.audiohum.com/fr/composants-diy-hum/kits/kits-electroniques/purifi-1et400a-1x425w
- Soundimports / Masori, Hypex FusionAmp : https://www.soundimports.eu/nl/fa123.html ; https://www.soundimports.eu/en/fa253.html ; https://masori.de/en/products/fa253
- Archimago, mesures d'amplis classe D (TPA3255) : https://archimago.blogspot.com/2024/12/part-ii-3e-audio-a5-stereo-and-a7-mono.html?m=0
- diyAudio (forum), comparatif SINAD de cartes TPA3255 : https://www.diyaudio.com/community/goto/post?id=6523818
- Audioholics (forum), Fosi V3 : https://forums.audioholics.com/forums/goto/post?id=1615981
- Sound & Vision, « How Much Power Is Enough? » : https://www.soundandvision.com/content/how-much-power-enough
- theatercalc, AV Receiver Power Calculator : https://theatercalc.com/calculators/av-receiver-power
- Acoustic Frontiers, calculateur SPL et puissance : https://acousticfrontiers.com/blogs/articles/amplifier-power-spl-calculator-for-home-theater-thx-reference-level
- Extron, Inverse Square Law : https://www.extron.com/calculators/inverse-square-law/
- Audiophonics, Dayton SPA250DSP : https://www.audiophonics.fr/fr/modules-subwoofer/dayton-audio-spa250dsp-module-amplificateur-class-d-dsp-pour-subwoofer-250w-p-12542.html ; SPA300-D : https://www.audiophonics.fr/fr/modules-subwoofer/dayton-audio-spa300-d-amplificateur-class-d-pour-subwoofer-300w-20hz-200hz-p-16606.html
- Audiophonics / Soundimports / Hifisound, Monacor SAM-200D / 300D : https://www.audiophonics.fr/fr/modules-subwoofer/monacor-sam200d-module-actif-subwoofer-digital-280w-ohms-p-7721.html ; https://www.soundimports.eu/en/monacor-sam-200d.html ; https://soundimports.eu/en/monacor-sam-300d.html ; https://www.hifisound.de/Do-it-yourself-Products/Active-Modul-Amplifier/Monacor-SAM-200D-Digital-Subwoofer-Module.html
- Richer Sounds, Emotiva BasX A7 : https://www.richersounds.com/emotiva-basx-a7-black-rhpv/

**Décodage et PC**
- r-htpc wiki, « Audio » : https://r-htpc.github.io/wiki/audio
- Microsoft Learn, « Spatial Sound for app developers » (maj 15/04/2026) : https://learn.microsoft.com/windows/win32/coreaudio/spatial-sound
- Microsoft Q&A, option « Dolby Atmos for home theater » absente : https://learn.microsoft.com/en-in/answers/questions/5909641/why-does-not-appear-the-dolby-atmos-for-home-theat
- Dolby, Dolby Access : https://www.dolby.com/es/apps/dolby-access-gaming ; Dolby Games, Atmos sur PC : https://games.dolby.com/atmos/pc
- Dolby, licences : https://professional.dolby.com/licensing/ ; https://professional.dolby.com/en-in/licensing/apply-license-consumer ; https://handbook.dolby.com/imp/accessing-sqi-sqr/purchasing-agent ; https://handbook.dolby.com/imp/evm/
- diyAudio (forum), Atmos sans AVR / licence : https://www.diyaudio.com/community/goto/post?id=7417125 ; https://www.diyaudio.com/community/goto/post?id=7706112
- TechPowerUp (forum) et GitHub, Dolby Digital Live / DTS Interactive sur Realtek : https://www.github.com/Loliconera/Unlocked-Dolby-Digital-Live-DTS-Interactive-for-Realtek-HD-Audio-Drivers-for-Windows-10-and-11 ; Steam : https://steamcommunity.com/discussions/forum/1/1700541698698273841
- Extracteurs HDMI : OREI BK-931 (B&H) https://www.bhphotovideo.com/c/product/1988306-REG/orei_bk_931_8k_hdmi_earc_optical.html ; DVDO AUDIOE-2 https://www.bhphotovideo.com/c/product/1851965-REG/dvdo_dvdo_audioe_2_8k_hdmi_2_1_audio.html ; AVPro Edge AC-AVDM : https://www.avproglobal.com/ac-avdm-auhd.html ; Muxlab 500439 : https://www.bhphotovideo.com/c/product/1403012-REG/muxlab_500439_hdmi_audio_extractor_with.html
- Cartes son : Thomann FR, Behringer UMC1820 https://www.thomann.fr/behringer_umc1820.htm ; aio.lv, Sound Blaster X4 https://aio.lv/en/product--creative-70sb181500000--11199076.md ; mac4ever (lancement de la X4 à 149 €) https://www.mac4ever.com/audio/164344-sound-blaster-x4-creative-renouvelle-sa-carte-son-usb-c-24-bits-192-khz-a-149 ; Starcart, ASUS Xonar U7 MKII https://starcart.com/en-FI/electronics-computers-components-audio-external/Asus-Xonar-U7-MKII/e44aab23-5e9f-4fd3-b20c-d447d3459868
- AVR : LDLC, Denon AVR-X1800H DAB https://www.ldlc.com/fiche/PB00727550.html ; PCGH (offre à 589 €) https://www.pcgameshardware.de/AV-Receiver-Hardware-131981/News/Denon-Heimkino-Dolby-Atmos-8K-4K-Bestpreis-1552580/ ; Denon AVC-X3800H https://www.denon.com/fr-fr/product/av-receivers/avc-x3800h/AVCX3800H.html ; Son-Vidéo AVC-X3800H https://www.son-video.com/article/haute-fidelite-amplificateurs-amplis-home-cinema/denon/avc-x3800h ; Fnac, Marantz Cinema 70s https://www.fnac.com/Amplificateur-Home-Cinema-Marantz-Cinema-70S-Noir/a17552465/w-4 ; zkelectronics (comparateur X2800H/X1800H) https://www.zkelectronics.com/compare/denon-avr-x2800h/denon-avr-x1800h/

**Alimentation, protection, réglementation**
- Audiophonics, Mean Well LRS-350-36 : https://www.audiophonics.fr/fr/alimentations-smps/mean-well-lrs-350-36-module-d-alimentation-a-decoupage-smps-36v-97a-350w-p-12169.html
- Audiophonics, modules de protection : https://www.audiophonics.fr/fr/softstart-et-protection/ljm-module-de-protection-stereo-pour-haut-parleur-15a-p-12724.html ; https://www.audiophonics.fr/fr/softstart-et-protection/module-temporisation-et-protection-stereo-pour-haut-parleur-v11-p-4152.html ; https://www.audiophonics.fr/fr/accessoires-alimentation/module-d-alimentation-protection-haut-parleur-p-14977.html
- EUR-Lex, synthèse de la directive 2014/35/UE : https://eur-lex.europa.eu/FR/legal-content/summary/electrical-equipment-designed-for-use-within-certain-voltage-limits.html
- DGE, Matériels électriques basse tension : https://www.entreprises.gouv.fr/fr/echanges-commerciaux-et-reglementation/libre-circulation-des-produits/materiels-electriques-basse-tension
- Commission européenne, Guide bleu 2022 (annonce) : https://single-market-economy.ec.europa.eu/news/blue-guide-implementation-product-rules-2022-published-2022-06-29_en ; commentaires : Cooley https://products.cooley.com/2022/07/08/the-new-blue-eu-updates-key-blue-guide-to-products-laws/ ; SGS https://sgs.com/en/news/2022/08/safeguards-10222-eu-revises-blue-guide

## Sources bloquées

- Analog Devices, pages produit ADAU1701 et ADAU1452 : HTTP 503 en accès direct (données reprises des extraits de recherche et des fiches techniques reproduites).
- Creative, page produit Sound Blaster X4 (en.creative.com) : HTTP 403.
- Galaxus.fr, Sound Blaster X4 : HTTP 503.
- Audio Science Review, fiches de mesure des amplis TPA3255 (Fosi V3) : non trouvées par la recherche, chiffres repris de relais de forums. À consulter manuellement.
- Prix non lisibles (« à déterminer » ou absents de l'extrait) : Purifi 1ET400A (Audiohum), Wondom AA-AB31282, Dayton SPA500DSP/SPA1200DSP, miniDSP PWR-ICE, Tide16 en euros.
