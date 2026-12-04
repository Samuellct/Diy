# R1 — Fondamentaux : rôles des enceintes, normes de placement, gestion du grave

> Section R1 de l'étude de faisabilité « Système d'enceintes home-cinéma DIY » (branches A active/PC et B passive + ampli A/V).
> Rédaction : décembre 2026. Sources consultées le 04/12/2026 sauf mention contraire.
> Pas de recommandation d'orientation finale (règle 4 du cadrage). Cette section ne contient pas de prix : elle fixe le **cahier des charges acoustique par canal**, dont découlent les choix de HP (R2), d'électronique (R3/R4) et les coûts (R8/S1).

---

## Résumé (10 lignes)

1. Les références de placement sont l'ITU-R BS.775-3 (5.1) et les guides Dolby Atmos (5.1.2 → 9.1.6) : frontales à ±22–30°, centrale à 0°, surround à 110–120° en 5.x ou 90–110° en 7.x, arrières à 135–150°, larges (wides) à 50–70°, toutes à hauteur d'oreille (environ 1,2 m assis).
2. Hauteur Atmos : les enceintes de plafond sont visées à 45° d'élévation (plage 30–55°) pour top front/top rear, et à 65–100° (idéal 80°) pour top middle. Elles sont alignées sur les frontales G/D. Avec un plafond à 2,50 m, l'écart avant/arrière vaut environ ±1,3 m autour de la tête.
3. Les modules « Dolby Atmos Enabled » (up-firing) demandent un plafond plat et réfléchissant de 2,3 à 4,3 m (idéal 2,3–3,66 m) et au moins 0,9 m de distance à l'auditeur (idéal 1,5 m). Ils ne sont pas pleine bande. Leur rendu est jugé plus diffus et plus discuté que celui des enceintes de plafond.
4. DTS:X ne fixe pas de disposition : il s'adapte aux positions déclarées dans l'ampli A/V. En DTS:X « grand public », la limite est de 12 canaux (7.1.4). Une disposition conforme Dolby convient donc aussi à DTS:X. Auro-3D est le seul format qui impose des hauteurs murales à environ 30°.
5. Le centre porte l'essentiel des dialogues. Il doit avoir le même timbre que G/D et une bonne dispersion horizontale. Le format horizontal MTM (deux boomers encadrant le tweeter) produit des interférences (« lobing ») mesurables hors axe.
6. Le timbre matching (même tweeter, même médium, même voicing) est prioritaire pour L/C/R, recommandé par Dolby pour les hauteurs, et moins critique pour les surround. Côté DIY, on peut donc **réutiliser un même design pour plusieurs canaux**.
7. Gestion du grave : coupure standard à 80 Hz. Le LFE est limité à 120 Hz, lu avec +10 dB de gain, et l'ITU le décrit comme un « enrichissement ». Le caisson reçoit LFE + grave redirigé : toutes les enceintes réglées « Small » n'ont besoin de descendre qu'à environ 60–80 Hz. C'est le levier technique majeur pour réduire la taille et le coût des satellites.
8. Niveau de référence cinéma : 105 dB SPL crête par canal, 115 dB pour le LFE. En salon, on écoute typiquement 10 à 15 dB plus bas. À 3 m, une enceinte de 87 dB/2,83 V demande environ 280 W pour la référence, mais seulement environ 30 W à −10 dB (calcul).
9. Deux caissons : selon Welti (Harman), deux caissons au milieu de murs opposés donnent presque le résultat de quatre en homogénéité d'un siège à l'autre, avec un meilleur rendement. Au-delà de quatre, aucun gain n'est justifié. Avec un seul siège principal, le gain est surtout un gain de SPL et de souplesse.
10. Passer de 5.x à 7.x n'a de sens qu'avec de l'espace derrière la zone d'écoute (ordre de grandeur : 1–1,5 m ou plus, estimation) et une pièce moyenne à grande. Dans un salon où le canapé est contre le mur, 5.1.2 ou 5.1.4 apportent plus que 7.1.

---

## 1. Nomenclature et logique des formats

### 1.1 Notation X.Y.Z

| Chiffre | Signification | Exemple 7.2.4 |
|---|---|---|
| X | enceintes « au niveau de l'auditeur » (L, C, R, surround, arrière, larges) | 7 = L, C, R, SL, SR, SBL, SBR |
| Y | sorties caisson de basse (pas un canal du programme : Dolby Atmos ne génère **qu'un seul signal LFE**) | 2 = deux caissons alimentés par le même signal, éventuellement égalisés séparément |
| Z | enceintes de hauteur (plafond, murales hautes ou modules réfléchissants) | 4 = top front G/D + top rear G/D |

- Dolby, *Home Theater Installation Guidelines* (déc. 2018) : « Dolby Atmos technology generates a single Low-Frequency Effects (LFE) signal ». Plusieurs sorties caisson relèvent donc du choix du constructeur de l'ampli.
- **Les enceintes vont par paires**, sauf le centre et le centre arrière : « all speakers in a Dolby Atmos playback system (listener level, overhead, and Dolby Atmos enabled) must be added in pairs ».
- Chez Denon/Marantz, le Dolby Atmos n'est pas pris en charge en 5.1 ou moins sans hauteurs, sauf avec le « Speaker Virtualizer ». DTS:X est sélectionnable quelle que soit la configuration.

### 1.2 Canaux vs objets

- **5.1 / 7.1 (Dolby Digital, DTS, Dolby TrueHD, DTS-HD MA)** : formats à canaux. Chaque piste correspond à une position normalisée.
- **Dolby Atmos / DTS:X** : formats à objets. Un « lit » (bed) de canaux est complété par des objets positionnés en 3D. Le **rendu vers les enceintes réelles** est calculé par le processeur (AVR) selon la disposition déclarée. Les objets sont « full-range » : une enceinte de hauteur peut recevoir n'importe quel son, y compris du grave, d'où l'importance de la gestion du grave (§5).
- Conséquence pour l'étude : le décodage et le rendu Atmos/DTS:X restent dans un ampli A/V ou un processeur sous licence (détails en R3). Une enceinte DIY n'a **aucune contrainte « Atmos »** propre, sauf les modules réfléchissants (§3.4), qui ont des exigences de directivité et de filtrage spécifiques.

---

## 2. Normes et recommandations de placement

### 2.1 Règles générales (ITU-R BS.775-3 et Dolby)

| Paramètre | Recommandation | Source |
|---|---|---|
| Frontales G/D | extrémités d'un arc de 60° (±30°) ; Dolby et Denon donnent ±22–30° | ITU-R BS.775-3 ; Dolby setup guides ; manuel Denon |
| Centre | 0°, oreille si écran acoustiquement transparent ; sinon « immédiatement au-dessus ou au-dessous de l'image » | ITU-R BS.775-3 |
| Surround (5.x) | 100–120° (ITU) ; 110–120° (Dolby 5.1.2/5.1.4) ; « précision non nécessaire » | ITU-R BS.775-3 ; Dolby 5.1.2 PDF |
| Surround latérales (7.x) | 90–110° | Dolby 7.1.2/7.1.4/9.1.6 PDF ; Denon |
| Surround arrière (7.x) | 135–150° | idem |
| Larges (wides, 9.x) | 50–70° | Dolby 9.1.6 PDF |
| Hauteur des enceintes « niveau auditeur » | même hauteur, typiquement 1,2 m (oreille assise, ITU-R BS.1116) ; surround/arrières si besoin plus haut, mais **≤ 1,25 × la hauteur des frontales** | Dolby Guidelines 2018 |
| Distances | idéalement équidistantes ; sinon compensation par retard (réglage « distance » de l'AVR) ; surround pas plus proches que les frontales sans retard | ITU ; Dolby |
| Surround dipôles | « not recommended for Dolby Atmos playback » | Dolby Guidelines 2018 |
| Plus de 2 surround par côté | répartis symétriquement entre 60° et 150° (ITU, note 4), avec réduction de gain (note 5) | ITU-R BS.775-3 |

### 2.2 Tableau des configurations Dolby Atmos (guides officiels Dolby, PDF « Home Theater Speaker Guide »)

Angles en azimut depuis la position d'écoute (0° = centre écran). Les élévations sont mesurées depuis l'oreille de l'auditeur, dans le plan vertical avant-arrière (vue de profil).

| Configuration | L/R | C | Surround | Arrières | Larges | Hauteurs (élévation) | Canaux amplifiés |
|---|---|---|---|---|---|---|---|
| 5.1 | 22–30° | 0° | 110–120° | — | — | — | 5 |
| 5.1.2 (plafond) | 22–30° | 0° | 110–120° | — | — | 2 × **top middle** : 65–100°, idéal 80° | 7 |
| 5.1.4 (plafond) | 22–30° | 0° | 110–120° | — | — | top front 30–55° (idéal 45°) + top rear 125–150° (idéal 135°) | 9 |
| 5.1.4 (Atmos Enabled) | 22–30° | 0° | 110–120° | — | — | modules sur L/R et sur surround | 9 |
| 7.1 | 22–30° | 0° | 90–110° | 135–150° | — | — | 7 |
| 7.1.2 (plafond) | 22–30° | 0° | 90–110° | 135–150° | — | 2 × top middle 65–100° (idéal 80°) | 9 |
| 7.1.4 (plafond) — référence Dolby | 22–30° | 0° | 90–110° | 135–150° | — | top front 30–55° (45°) ; top rear 125–150° (135°) | 11 |
| 9.1.6 | 22–30° | 0° | 90–110° | 135–150° | 50–70° | top front 30–55° (45°) ; top middle 70–110° (90°) ; top rear 125–150° (135°) | 15 |

Lecture des PDF Dolby 5.1.2, 5.1.4 Atmos Enabled, 7.1.2, 7.1.4 et 9.1.6 (dolby.com/siteassets) :
- **En latéral**, les enceintes de plafond sont **alignées sur les frontales G/D** : les PDF montrent une ligne pointillée verticale depuis L/R. Le guide 2018 précise : largeur ≈ celle des enceintes à ±30°, soit « 0.5 to 0.7 of the width of the overall layout ».
- **Hauteur du plafond** : hauteur H3 de 2 à 3 fois celle des enceintes du niveau auditeur, soit environ 2,4–3,6 m si les enceintes sont à 1,2 m.
- **Centrage** : « keep the overhead arrangement centered, front to back, over the listening area ».
- **Dispersion** : une enceinte de plafond à large dispersion (environ ±45° de 100 Hz à 10 kHz) peut être montée face vers le bas. Sinon, il faut un modèle orientable dirigé vers le point d'écoute.
- **Calibrage** : chaque canal pleine bande est réglé au même niveau, 79–82 dB SPL (pondération C) au point d'écoute, avec un bruit rose à −20 dBFS. Le caisson est réglé pour que le grave redirigé ait le même niveau.

### 2.3 Conversion en distances pratiques (calcul)

Hypothèse : oreille à 1,20 m, plafond à 2,50 m, soit 1,30 m entre l'oreille et le plafond. Décalage horizontal = 1,30 / tan(élévation).

| Élévation | Décalage avant (top front) ou arrière (top rear) par rapport à la tête | Écart total top front ↔ top rear |
|---|---|---|
| 30° (min.) | 2,25 m | 4,5 m |
| 45° (idéal) | 1,30 m | 2,6 m |
| 55° (max.) | 0,91 m | 1,8 m |
| top middle 80° | 0,23 m (quasi à l'aplomb) | — |

Plafond à 2,30 m (1,10 m au-dessus de l'oreille) : décalage de 1,10 m à 45°. Une enceinte à l'aplomb n'est alors qu'à 1,1 m de la tête, ce qui provoque un **effet de proximité** (on localise l'enceinte). Dolby cite précisément ce cas (plafond bas) comme situation où les modules réfléchissants peuvent être préférables.

Implication pratique : en 5.1.2 (top middle), une seule paire au-dessus du canapé suffit. En x.1.4, il faut environ 2,6 m de profondeur utile au plafond, centrée sur la tête. C'est souvent impossible si le canapé est contre le mur du fond : le top rear finit alors à 0–1 m derrière la tête, sur le mur arrière ou en « rear height ».

### 2.4 Placement des modules « Dolby Atmos Enabled » (up-firing)

D'après les Guidelines Dolby (2018) :
- Plafond **plat** (ni incliné ni voûté), **réfléchissant** (placo, plâtre, bois), hauteur 2,3–4,3 m, idéale 2,3–3,66 m. Remplacer les dalles acoustiques au point de réflexion.
- Module au niveau de l'oreille ou un peu au-dessus, **jamais au-delà de la moitié de la hauteur du mur**.
- Distance aux auditeurs ≥ 0,9 m, idéalement ≥ 1,5 m.
- Placé sur les frontales et les surround (idéalement les arrières), ou à moins de 0,9 m de celles-ci. Avec deux modules seulement, ils vont à l'avant.
- **Câblage séparé** vers les sorties « height » de l'AVR : relier les bornes height aux bornes principales est explicitement exclu.
- **Pas pleine bande** : régler la gestion du grave en conséquence. La distance déclarée doit inclure le trajet enceinte → plafond → auditeur, car l'autocalibrage se trompe parfois.
- Dolby spécifie l'angle du HP dans le coffret, la directivité et la réponse, y compris un **filtre de « height cue »** (filtrage psychoacoustique qui renforce l'impression d'élévation). D'après la lecture du brevet par Audioholics, l'angle est d'environ 10–30° par rapport à la verticale, 20° étant l'exemple courant. Le filtre exact n'est pas publié en clair : un module DIY « Atmos Enabled » serait donc une **approximation non certifiée** (voir Hypothèses).
- Avis divergents : Dolby juge le rendu « slightly more diffuse », parfois préférable. SVS (fabricant) écrit « we're not fans of the up-firing speaker concept » : réflexion de plafond inconstante, sweet spot réduit, plafond de 8–9 pieds (2,4–2,7 m) requis. SVS préfère des enceintes en direct (plafond ou murales hautes orientées).

### 2.5 Front height / rear height (murales hautes)

- Guidelines Dolby §4 : front height (Lfh/Rfh) **sur le mur avant**, dans l'alignement des L/R à environ ±30° horizontal. Si l'enceinte est au plafond, elle doit rester très près du mur avant, à environ 45° d'élévation. Rear height : même principe sur le mur arrière (environ 135°).
- Les AVR acceptent généralement front height, top front, top middle, top rear, rear height et Dolby Enabled comme positions de hauteur. Denon y ajoute surround height, center height et top surround (Auro-3D, DTS:X Pro).
- **Intérêt DIY** : une enceinte murale haute orientée vers le point d'écoute est une petite enceinte classique (pas d'encastrement, pas de découpe de plafond). Elle constitue souvent le compromis le plus simple à fabriquer, et elle sert à la fois Atmos (via « front height ») et Auro-3D.

### 2.6 DTS:X et DTS:X Pro

- DTS:X est **agnostique en disposition** : le rendu se fait vers les positions déclarées dans l'AVR. Selon le manuel Denon, « DTS:X can be selected regardless of the speaker configuration ».
- La version grand public d'origine est limitée à **12 canaux discrets simultanés**, soit 7.1.4 en pratique (Trinnov). **DTS:X Pro** lève cette limite : jusqu'à 30.2 ou 32 sorties sur les processeurs haut de gamme (Trinnov Altitude), avec l'upmixer Neural:X sur toutes les enceintes. Il ajoute des positions au-dessus de l'écran (Lh/Ch/Rh) et sous l'écran. Sur les AVR grand public, la limite réelle est le nombre de canaux traités : environ 11 à 13 en milieu de gamme, à vérifier en R5.
- **Aucun guide de placement DTS officiel n'a été trouvé** sur dts.com lors de cette recherche. Les manuels d'AVR (Denon/Marantz) servent de référence. **Une disposition conforme Dolby est donc compatible DTS:X.**
- **Auro-3D** (pour mémoire) : couche haute à environ **30° d'élévation, sur les murs** plutôt qu'au plafond, plus un « Top/Voice of God » au zénith. Trinnov signale que les positions de hauteur ne font pas consensus entre Auro, Dolby et DTS. Un compromis multi-format consiste en front height murales à 30–45° plus top middle ou top rear au plafond.

---

## 3. Rôle et exigences de chaque enceinte

### 3.1 Tableau de synthèse

Bande passante indiquée **avec gestion du grave à 80 Hz**, toutes enceintes réglées « Small ». Les SPL sont des crêtes au point d'écoute : « réf. » = niveau de référence cinéma (THX/SMPTE), « salon » = −10 dB.

| Canal | Rôle principal | Bande passante utile | SPL crête cible (réf. / salon) | Directivité recherchée | Timbre matching | Priorité budget (indicative) |
|---|---|---|---|---|---|---|
| **Frontales G/D** | Musique stéréo, scène sonore, effets panoramiques, une grande partie de la bande-son | f3 ≤ 60–70 Hz → 20 kHz (si « Large » : jusqu'à 30–40 Hz) | 105 / 95 dB | large et régulière en horizontal (±30–45° sans accident), verticale contrôlée | **référence** du système | très haute |
| **Centrale** | Environ 60 à 80 % des dialogues, ancrage à l'écran, effets centrés | idem frontales (f3 ≤ 60–80 Hz) | 105 / 95 dB (canal le plus sollicité) | **large en horizontal** (canapé à 3 places = ±20–30°) ; éviter le MTM horizontal mal filtré | **identique ou quasi identique** à G/D (même tweeter et même médium) | très haute |
| **Surround latérales** | Ambiances, enveloppement, effets latéraux ; en 5.1 porte aussi l'arrière | f3 ≤ 80 Hz → 16–20 kHz | 105 / 95 dB (souvent moins utilisé) | large dispersion (Toole : directivité horizontale large et uniforme) ; monopôle (Dolby déconseille les dipôles en Atmos) | même famille souhaitable (au minimum même tweeter) | moyenne |
| **Surround arrière** (7.x) | Effets arrière, continuité des panoramiques latéral → arrière | f3 ≤ 80 Hz | 105 / 95 dB | large | même famille que les surround | moyenne-basse |
| **Larges** (9.x) | Combler l'écart frontales ↔ surround (50–70°) | f3 ≤ 80 Hz | idem surround | large | famille L/R | basse (rare en salon) |
| **Hauteur plafond** (top) | Objets en hauteur, survols, pluie, ambiance « dôme » | f3 ≤ 80–120 Hz (selon taille) ; Dolby demande de « complement the frequency response, output, and power-handling » du niveau inférieur | 105 / 95 dB (sollicitation moyenne plus faible) | **large** (≈ ±45° de 100 Hz à 10 kHz pour un montage face au sol), sinon orientable | « as closely as possible » aux principales (Dolby) | moyenne |
| **Hauteur murale** (front/rear height) | idem, depuis le mur | f3 ≤ 80–120 Hz | idem | orientée vers le point d'écoute | famille surround | moyenne |
| **Module up-firing** (Atmos Enabled) | Hauteur virtuelle par réflexion au plafond | souvent ≥ 150–180 Hz (pas pleine bande, Dolby) | limité | **étroite**, dirigée vers le plafond ; filtre de « height cue » | difficile (le chemin réfléchi colore le son) | basse en qualité, haute en commodité |
| **Caisson(s)** | LFE (≤ 120 Hz, +10 dB) + grave redirigé de tous les canaux | ~20 Hz → 80–120 Hz | LFE 115 dB ; somme LFE + grave redirigé > 115 dB possible ; en salon environ 105–110 dB | omnidirectionnel (de fait sous 100 Hz) | non applicable : placement et égalisation priment | haute (impact sur la sensation « cinéma ») |

Notes :
- Les valeurs « f3 » sont des **ordres de grandeur d'ingénierie** (estimation). Pour qu'un filtre passe-haut à 80 Hz de l'AVR se raccorde proprement, il faut que l'enceinte soit encore proche de la linéarité à 80 Hz. Une chute naturelle en clos à environ 60–80 Hz convient bien, car la pente naturelle se combine au filtre de l'AVR.
- **SPL réf. 105 dB par canal et 115 dB LFE** : THX (85 dB moyen + 20 dB de marge), cité par plusieurs sources secondaires. La page THX elle-même était bloquée (403).

### 3.2 Frontales G/D

- Elles portent la musique stéréo et donc l'**usage PC/hi-fi** (branche A). Leur qualité détermine la perception globale.
- Format : colonne (grave intégré, possibilité de « Large »), bibliothèque sur pied, ou murale/encastrée (écran mural). Avec un caisson et une coupure à 80 Hz, une bibliothèque de 13–17 cm suffit en salon.
- Hauteur : tweeter à l'oreille (≈ 1,1–1,2 m), orientation (« toe-in ») vers la zone d'écoute.
- **Directivité** : la recherche Harman/Toole (préférence d'écoute corrélée à la régularité de la réponse hors axe, mesures « spinorama » CTA-2034-A) plaide pour une réponse hors axe régulière, plus que pour une largeur maximale. C'est un critère de conception à reporter en R2 (choix du tweeter et du guide d'onde, fréquence de coupure).

### 3.3 Centrale

- **Canal le plus important en film** : dialogues. ITU : au-dessus ou au-dessous de l'image si l'écran n'est pas transparent. Il faut l'incliner vers les oreilles si elle est sous l'écran ou en hauteur.
- **Problème du MTM horizontal** (boomer–tweeter–boomer couchés) : hors axe, les deux boomers sont à des distances différentes de l'auditeur, ce qui crée des interférences (« lobing »). Audioholics a mesuré, sur un MTM à 250 $, des crêtes de +4 dB et des creux au-delà de −10 dB dans la zone de raccordement, entre 0 et 40° hors axe. Facteurs aggravants : grand entraxe des boomers et coupure haute.
- Solutions classiques : centre identique aux G/D posé verticalement (idéal pour le timbre), deux voies à un boomer, trois voies avec médium au-dessus du tweeter (« raised tweeter », W-M/T-W), MTM avec coupure basse et petits boomers. Cette question de conception est à approfondir en R2.
- **Variante « phantom center »** (pas de centre, dialogues répartis sur G/D) : possible dans l'AVR, mais l'ancrage hors du point idéal se dégrade. C'est une option de dépannage, pas une économie neutre.

### 3.4 Surround latérales et arrière

- 5.1 : les surround à 110–120° jouent à la fois le latéral et l'arrière. En 7.1, les latérales passent à 90–110° et les arrières à 135–150°.
- Toole (*Sound Reproduction*, conférences Harman) critique le placement des surround **derrière** les auditeurs (en 5.1) et défend une **directivité horizontale large et uniforme**. Il met en doute la spécification THX des surround dipôles. Dolby, de son côté, déconseille les dipôles pour l'Atmos.
- Hauteur : idéalement celle des frontales. Une position plus haute est tolérée (≤ 1,25 ×), ce qui facilite le passage de câbles et la cohabitation avec le mobilier.
- Les surround reçoivent souvent moins d'énergie moyenne que L/C/R. On peut y mettre des **HP plus petits et moins chers**, à condition de garder le même tweeter (timbre) et un raccord propre à 80 Hz.

### 3.5 Hauteurs : plafond, mural, up-firing — comparatif

| Critère | Encastré plafond | Saillie plafond / murale haute orientée | Module up-firing (Atmos Enabled) |
|---|---|---|---|
| Qualité de localisation en hauteur | meilleure (direct) | très bonne | variable (dépend du plafond) |
| Contraintes de pièce | plafond creux (placo sur ossature), non béton ; travaux, câbles | fixation murale/plafond, câbles apparents ou goulotte | plafond plat réfléchissant 2,3–4,3 m ; aucun perçage |
| Locataire / dalle béton | difficile | possible | **idéal** |
| Timbre matching | possible (même tweeter) | facile (même design que surround) | difficile |
| Complexité DIY | coffret arrière fermé conseillé (volume, isolation), découpe, grille, fixation à griffes | **faible** (petite enceinte classique + support) | moyenne-haute (angle, filtre de « height cue » non publié) |
| Bande passante | dépend du volume arrière | petite enceinte : f3 environ 80–120 Hz | ≥ 150–180 Hz typique |

Le guide Dolby rappelle par ailleurs qu'« installing all of the speakers in the ceiling will not give the optimal experience » : la séparation entre couche basse et couche haute est nécessaire.

### 3.6 Caisson(s) de basse

- Le caisson ne reproduit pas « le canal .1 » seul : il reçoit **LFE + grave redirigé** de toutes les enceintes « Small ». ITU-R BS.775-3 : « The sub-woofer is connected to a bass management system, not to the LFE channel ».
- Sous environ 80–100 Hz, la localisation du caisson devient difficile. Le placement est alors dicté par les **modes de la pièce** (ondes stationnaires) et non par l'image sonore.
- Exigence SPL : le LFE peut atteindre 115 dB crête à la référence, et la somme cohérente avec le grave redirigé peut dépasser cette valeur. Un forum Audioholics avance environ 120 dB en phase ; c'est une source forum et un cas extrême. En salon à −10/−15 dB, il faut viser **≈ 100–110 dB crête au point d'écoute jusqu'à 25–30 Hz** (estimation). Le gain de pièce (renfort naturel du grave dans les petites pièces fermées) aide sous environ 40 Hz.
- Les exigences mécaniques et la taille (clos vs reflex, volume, 25/30/38 cm) relèvent de R2.

---

## 4. Timbre matching (homogénéité tonale)

**Définition** : quand un son se déplace d'une enceinte à l'autre (panoramique), son timbre ne doit pas changer. La cause principale d'un changement est une différence de réponse dans le **médium-aigu** (environ 500 Hz–10 kHz) et de directivité, donc surtout le **tweeter**, la fréquence de coupure et le voicing du filtre.

| Paire d'enceintes | Importance | Commentaire |
|---|---|---|
| L ↔ C ↔ R | **critique** | panoramiques frontaux constants, dialogues ; idéal = trois enceintes identiques |
| L/R ↔ surround | importante | panoramiques avant → côté ; même tweeter au minimum |
| Surround ↔ arrières | importante | mêmes modèles souhaitables |
| Niveau bas ↔ hauteurs | recommandée par Dolby (« timbre matched as closely as possible ») | les objets se déplacent en 3D |
| Satellites ↔ caisson | peu pertinente | sous 80 Hz, le timbre dépend de la pièce ; ce qui compte : raccord de phase et de niveau |

Nuances :
- Toole qualifie de « douteuse » la **fonction de traitement** « timbre matching » de THX (une égalisation appliquée aux surround). C'est différent du principe d'homogénéité des enceintes, qui reste consensuel pour L/C/R.
- Les règles reposent surtout sur l'expérience (forums, fabricants) ; aucune étude contrôlée n'a été trouvée. L'égalisation de l'AVR (Audyssey, Dirac, YPAO, ARC) corrige la réponse en amplitude au point d'écoute, mais **ne corrige pas les différences de directivité**.
- **Implication DIY / coût** (renvoi R7) : un même design (même tweeter, même filtre de base) décliné pour L/R, C et surround, voire en version murale pour les hauteurs, assure le timbre matching **et** réduit l'ingénierie, les erreurs et le coût (achats groupés, un seul filtre à mettre au point). Avec un DSP actif (branche A), l'homogénéité s'obtient plus facilement par égalisation de chaque voie, mais la directivité reste fixée par la mécanique.

---

## 5. Gestion du grave (bass management) et LFE

### 5.1 Principes

| Élément | Valeur / règle | Source |
|---|---|---|
| LFE : bande | ≤ 120 Hz (ITU : 20–120 Hz ; certains : 3–120 Hz) | ITU-R BS.775-3 |
| LFE : gain | **+10 dB** à la restitution par rapport aux canaux principaux (film, DVD, Blu-ray) | ITU-R BS.775-3, note 1 |
| LFE : statut | « at most, an enhancement » ; les canaux principaux doivent contenir tout l'essentiel ; le LFE est écarté en downmix stéréo | ITU-R BS.775-3, annexe 7 |
| Coupure standard « Small » | 80 Hz (recommandation THX historique, retenue par la quasi-totalité des AVR) ; justification : sous environ 80 Hz, la direction n'est plus perçue | Sound & Vision (via résumé de recherche) ; manuels AVR |
| Coupures plus hautes | 100–150 Hz pour petits satellites ou modules up-firing (Dolby : « not full range ») | Dolby Guidelines 2018 |
| Calibrage | même SPL par canal (79–82 dB C à −20 dBFS bruit rose) ; caisson calé sur le grave redirigé | Dolby Guidelines 2018 |
| Plusieurs caissons | même signal ; alignement temporel par distance individuelle ; égalisation de l'ensemble (Audyssey Sub EQ HT, Dirac ART/Bass Control…) | interview Welti/Voecks ; Denon |

### 5.2 Pourquoi c'est central pour le DIY

1. **Taille et coût des satellites** : avec une coupure à 80 Hz, toutes les enceintes, frontales comprises, peuvent être des bibliothèques compactes. Le grave profond (le poste le plus coûteux en volume, en HP et en puissance) est concentré dans 1 ou 2 caissons. La branche A (active) bénéficie du même effet : de petits amplis sur les satellites, et un ampli puissant pour le caisson uniquement.
2. **Puissance** : sous 80 Hz se trouve la majorité de l'énergie d'une bande-son. Retirer cette bande des satellites réduit fortement la puissance et l'excursion qu'on leur demande.
3. **Placement** : le caisson se place pour la pièce, les satellites pour l'image.
4. **Branche A / PC** : un système actif DIY doit **réimplémenter** la gestion du grave (somme des canaux sous 80 Hz + LFE +10 dB → caisson, passe-haut sur les satellites), sauf si la source la fait. Sur PC, les pilotes de cartes son ne gèrent pas toujours correctement la gestion du grave. Une carte DSP multicanal ou l'ampli A/V le font. Détails en R3.

### 5.3 Pièges fréquents

- Enceintes « Large » sans caisson : le LFE est alors renvoyé vers les frontales (selon l'AVR) ou perdu. L'ITU rappelle que cette perte n'est « pas incorrecte », mais l'effet cinéma est amoindri.
- Coupure trop basse sur de petites enceintes : distorsion et compression.
- Coupure trop haute (> 120 Hz) avec un seul caisson excentré : le caisson devient localisable.
- Double filtrage : filtre passe-bas interne du caisson laissé actif **en plus** de celui de l'AVR. Il faut le désactiver (position « LFE/bypass »), sinon la phase et la réponse se dégradent autour de 80 Hz. C'est un point de conception pour les plaques d'ampli de caisson (R3/R8).

---

## 6. Exigences de niveau (SPL) et de puissance — ordres de grandeur

### 6.1 Formule et hypothèses (calcul)

SPL au point d'écoute ≈ sensibilité (dB/2,83 V/1 m, assimilée à 1 W sous 8 Ω) + 10·log10(P) − 20·log10(d) + gain de pièce.
Hypothèses : gain de pièce de +3 dB à 2–3 m dans un salon moyennement amorti (estimation), canal seul, sans compression thermique. Les crêtes sont des transitoires : la puissance continue nécessaire est bien plus faible, mais l'ampli doit pouvoir **délivrer** ces crêtes sans écrêter.

### 6.2 Puissance crête nécessaire par canal (calcul)

| Distance | Sensibilité | 105 dB crête (référence) | 95 dB crête (−10 dB, salon) | 90 dB crête (−15 dB) |
|---|---|---|---|---|
| 3 m | 84 dB | ≈ 570 W | ≈ 57 W | ≈ 18 W |
| 3 m | 87 dB | ≈ 285 W | ≈ 28 W | ≈ 9 W |
| 3 m | 90 dB | ≈ 140 W | ≈ 14 W | ≈ 4,5 W |
| 2 m | 84 dB | ≈ 250 W | ≈ 25 W | ≈ 8 W |
| 2 m | 87 dB | ≈ 125 W | ≈ 13 W | ≈ 4 W |
| 2 m | 90 dB | ≈ 63 W | ≈ 6 W | ≈ 2 W |
| 0,8 m (bureau PC, sans gain de pièce) | 84 dB | ≈ 13 W | ≈ 1,3 W | ≈ 0,4 W |

Lecture :
- **Salon, branche B** : un AVR milieu de gamme, avec ses 80–100 W « annoncés » par canal (réellement moins en multicanal chargé, voir R5), suffit pour des enceintes de 86–88 dB à 3 m et une écoute à −10 dB. La **référence intégrale** n'est accessible qu'avec des enceintes sensibles (≥ 90 dB) ou une amplification externe. C'est un compromis à signaler : la sensibilité des HP est un paramètre qui pèse sur le coût de l'électronique.
- **Branche A** : à 2–3 m, des modules de classe D de 30 à 100 W par canal couvrent l'usage salon raisonnable. Sur un bureau PC, 10 à 20 W par canal suffisent largement. Le vrai besoin de puissance est dans le **caisson** (100 à 500 W selon la taille et la charge, voir R2/R3).
- Le centre est le canal le plus sollicité. On peut lui prévoir une marge de tenue en puissance et un boomer d'excursion suffisante.

### 6.3 Caisson : ajout d'un second caisson (physique de base, calcul)

- Deux caissons identiques, au même signal et à la même tension, sommés en phase aux basses fréquences : **+6 dB** de SPL (dont +3 dB dus au doublement de puissance électrique). À SPL égal, chaque caisson travaille 6 dB plus bas : moins d'excursion, moins de distorsion. Voecks (Revel/Harman) souligne aussi la baisse de distorsion et de compression.
- Welti signale que le « LF factor » (rendement dans l'extrême grave) **baisse** pour certaines configurations à nombreux caissons, en particulier aux milieux des quatre murs (annulation de modes).

---

## 7. Intérêt réel d'un 2e caisson

### 7.1 Résultats de Welti (Harman, *Subwoofers: Optimum Number and Locations*, livre blanc, AES 113e conv. préprint #5602, 2002)

Conditions : pièce rectangulaire, zone d'écoute au centre ou au centre-arrière, caissons cohérents, égalisés sur la moyenne spatiale (avec un contrôle sans égalisation).
- « Four subwoofers are enough to get the best results of any configuration tried. **Two subwoofers is very nearly as good and has very good low frequency support as well.** »
- « Two subwoofers, at **opposing wall midpoints**, performs very nearly as well as four at the midpoints and gives a much better LF factor. » « If cost and aesthetics are considered, subwoofers at 2 wall midpoints is preferred. »
- Plus de quatre : « certainly no justification ».
- Interview Welti/Voecks (Secrets of Home Theater) : un seul caisson en coin est régulièrement le **pire** en homogénéité d'un siège à l'autre. Deux caissons en diagonale déçoivent (« not as good as the wall midpoints »).
- Denon propose « 2 devant » ou « 1 devant + 1 derrière » (milieux de murs) : c'est cohérent.

### 7.2 Quand le 2e caisson se justifie (synthèse, estimation)

| Situation | Gain d'un 2e caisson | Commentaire |
|---|---|---|
| Une seule place d'écoute (bureau PC, fauteuil) | faible à moyen (SPL, marge) | un caisson bien placé (méthode « crawl » + mesure REW) et une égalisation suffisent souvent |
| Canapé 3 places, 1 rang, salon 15–25 m² | **moyen à fort** (homogénéité) | creux et bosses de ±10 dB d'une place à l'autre sont courants avec un caisson ; deux caissons aux milieux de murs opposés (ou avant/arrière) réduisent l'écart |
| Pièce > 30 m², 2 rangs | fort | 2 caissons minimum, 4 pour une homogénéité optimale |
| Caisson DIY de taille limitée (contrainte esthétique) | fort | deux petits caissons valent souvent mieux qu'un gros en SPL **et** en homogénéité ; levier de coût et de faisabilité à chiffrer en S1 |

Côté coûts (renvoi S1) : un second caisson DIY identique représente un coût marginal (HP + panneaux + ampli). Mais il impose un **ampli A/V à deux sorties caisson** (ou un séparateur en Y : le signal est alors identique, sans égalisation séparée) et une **méthode de mesure** (micro de mesure + REW, voir R2).

---

## 8. 5.x vs 7.x vs .2/.4 selon la pièce

### 8.1 Ce qu'apporte chaque étape

| Passage | Gain perçu (consensus des sources) | Condition principale |
|---|---|---|
| 2.1 → 5.1 | **fort** : centre (dialogues), enveloppement | place pour 2 surround à 110–120° |
| 5.1 → 7.1 | modeste à moyen : panoramiques latéral → arrière plus continus, zone d'écoute élargie | **espace derrière la zone d'écoute** ; peu de contenus mixés nativement en 7.1 (l'upmixer Dolby Surround ou Neural:X remplit les canaux) |
| 5.1 → 5.1.2 | **fort** (plus grand saut « immersif » selon de nombreux retours) | plafond utilisable ou murales hautes |
| x.1.2 → x.1.4 | moyen à fort : mouvements avant ↔ arrière en hauteur | profondeur de plafond ≈ 2,6 m centrée sur la tête (§2.3) |
| 7.1.4 → 9.1.6 | faible en salon, réel en salle dédiée | grande pièce, AVR 15+ canaux |
| x.1 → x.2 | homogénéité du grave entre places, SPL | plusieurs places assises ; AVR à 2 sorties caisson |

### 8.2 Grille indicative par taille de pièce (synthèse, estimation à valider en S1/S2)

| Pièce / implantation | Configurations cohérentes | Remarques |
|---|---|---|
| Bureau PC (écoute à 0,6–1 m) | 2.1, 5.1 en champ proche | les angles ITU restent valables à petite échelle ; surround sur pieds ou au mur derrière le siège ; hauteur peu pertinente ; Atmos sur PC via HDMI vers AVR uniquement (R3) |
| Salon < 15–20 m², canapé contre le mur arrière | 5.1, **5.1.2** (top middle ou front height) | 7.1 peu utile : arrières impossibles à 135–150° ; surround à 110–120°, éventuellement légèrement surélevées |
| Salon 20–30 m², canapé à 1–1,5 m ou plus du mur | 5.1.4 ou 7.1.2 ; 7.1.4 si plafond profond et place derrière | 7.1 si l'arrière est dégagé ; 2 caissons conseillés si canapé 3 places |
| Salle dédiée > 30 m² ou 2 rangs | **7.1.4 / 7.2.4** (référence Dolby), 9.1.6 | 2 à 4 caissons |

Sources de la grille : Bose et Home Cinema Guide (5.1 pour un salon standard, 7.1 pour les grandes pièces ou salles dédiées ; inutile si les arrières ne tiennent pas derrière le siège) ; forums Audioholics et What Hi-Fi (retours d'A/B tests : pas de gain avec environ 1 m entre latérales et arrières ; gain avec 2–3 m) ; contraintes géométriques Dolby (§2). **Les seuils en m² sont une estimation de synthèse, pas une norme.**

### 8.3 Conséquences sur le nombre de canaux à fabriquer et à amplifier

| Config | Enceintes satellites | Caissons | Canaux amplifiés (hors caisson) |
|---|---|---|---|
| 5.1 | 5 | 1 | 5 |
| 5.1.2 | 7 | 1 | 7 |
| 7.1 | 7 | 1 | 7 |
| 7.2 | 7 | 2 | 7 |
| 5.1.4 | 9 | 1 | 9 |
| 7.1.4 | 11 | 1 | 11 |
| 7.2.4 | 11 | 2 | 11 |

Ce comptage alimente directement S1. Le nombre de canaux amplifiés détermine la gamme d'AVR (branche B : 7, 9 ou 11 canaux amplifiés, ou ampli de puissance externe) et le nombre de modules ampli et de canaux DSP (branche A).

---

## 9. Points spécifiques aux deux branches

### Branche A (active / préamplifiée, PC)
- Les angles et rôles restent identiques. Pour du 5.1/7.1 analogique ou USB depuis un PC, les fonctions d'un AVR doivent être **réimplémentées** : **gestion du grave**, **retards par distance**, **niveaux par canal**, et idéalement égalisation. Cela plaide pour un DSP multicanal (R3/R4).
- Atmos ou DTS:X « réel » (avec hauteurs) supposent un décodeur et un renderer sous licence. Ce n'est pas réalisable en DIY. Sur PC, il existe des sorties virtualisées (Windows Sonic, Dolby Access pour casque ou enceintes) ou une sortie HDMI bitstream vers un AVR (R3).
- En champ proche (bureau), les exigences de SPL et de puissance s'effondrent (§6.2). La qualité de la directivité et l'homogénéité restent en revanche pleinement audibles.

### Branche B (passive + AVR)
- L'AVR apporte décodage, rendu, gestion du grave, distances, niveaux et autocalibrage. Les enceintes DIY doivent seulement respecter : **impédance compatible** (souvent 6–8 Ω nominal, éviter les creux sous 3–4 Ω, voir R3), **sensibilité suffisante** (§6), **raccord à 80 Hz**.
- La disposition Dolby (§2.2) sert à la fois pour Atmos et DTS:X. Une seule implantation à prévoir.

---

## 10. Questions transverses à soumettre au porteur (décisions techniques, pas d'orientation)

1. Géométrie de la pièce cible : surface, hauteur et nature du plafond (placo creux / béton / dalles), distance canapé ↔ mur arrière, nombre de places et de rangs. Ces données conditionnent le choix entre 5.x et 7.x, plafond, murale ou up-firing, et le nombre de caissons.
2. Type d'enceintes de hauteur acceptable : encastrées (travaux), saillie ou murales hautes, ou modules up-firing (aucune intervention sur le plafond, qualité moindre, DIY non certifiable).
3. Format des frontales : colonnes (« Large » possible) ou bibliothèques avec coupure à 80 Hz (plus compactes, moins chères, mais dépendance au caisson).
4. Centre : écran mural ou TV sur meuble, écran acoustiquement transparent (projection) ? Cela décide entre un centre identique aux G/D (vertical) et un centre horizontal spécifique.
5. Niveau d'écoute visé : « référence » ou salon (−10/−15 dB). Ce choix décide de la sensibilité requise et de la puissance (AVR seul ou amplification additionnelle).
6. Acceptation d'un 2e caisson (place, esthétique) et d'un AVR à deux sorties caisson indépendantes.
7. Une seule famille de design pour tous les satellites (timbre et coût), ou une différenciation L/C/R « haut de gamme » et surround/hauteurs « économiques » ?
8. Usage PC : écoute en champ proche au bureau, ou PC relié par HDMI au système du salon ? Le cahier des charges des enceintes change (taille, SPL, directivité verticale).
9. Mesure : le porteur accepte-t-il d'acquérir et d'apprendre une chaîne de mesure (micro + REW) pour placer et égaliser les caissons et vérifier le raccord à 80 Hz ? Ce point est quasi indispensable dès qu'il y a deux caissons.

---

## Hypothèses et incertitudes

- **Angles Dolby** : lus sur les schémas des PDF officiels « Home Theater Speaker Guide » (5.1.2, 5.1.4 Enabled, 7.1.2, 7.1.4, 9.1.6), car les pages web Dolby ne donnent pas les chiffres en texte. Les autres configurations (5.1.4 plafond, 9.1.2/9.1.4) sont déduites par cohérence. Les angles du top middle en 9.1.6 sont lus sur le schéma : environ 70–110°.
- **Guidelines Dolby** : la version utilisée est celle de déc. 2018 (miroir displaydaily.com, PDF copyright 2016). Dolby ne propose plus de version plus récente en accès direct ; l'existence d'une révision ultérieure n'a pas pu être vérifiée.
- **DTS:X** : pas de guide de placement officiel DTS trouvé. Les affirmations reposent sur Trinnov (partenaire DTS:X Pro) et sur les manuels Denon/Marantz. La limite de 12 canaux concerne le DTS:X d'origine ; la prise en charge de DTS:X Pro et le nombre de canaux traités varient selon le modèle d'AVR (à vérifier en R5).
- **Niveaux de référence THX** (85/105/115 dB) : cités via des sources secondaires (forums, Sound & Vision, extraits de recherche). Les pages THX et Sound & Vision ont renvoyé une erreur 403 et n'ont pas pu être lues directement.
- **Coupure à 80 Hz** : standard de fait (THX, AVR). Sa justification psychoacoustique est rapportée par Sound & Vision (page bloquée, information issue d'un extrait de recherche).
- **Tableaux de puissance (§6.2)** : calcul théorique en champ libre avec +3 dB de gain de pièce supposé. L'erreur réelle est de ±3 dB selon la pièce, la directivité et le nombre de canaux sommés. La puissance « catalogue » des AVR multicanal n'est pas comparable directement (R5).
- **Bandes passantes et SPL par canal (§3.1)** : ordres de grandeur d'ingénierie (estimation), non issus d'une norme grand public. La norme cinéma Dolby (cahier des charges des enceintes de salle) n'a pas pu être lue : le lien PDF renvoie une page HTML.
- **Welti 2002** : simulations en pièce rectangulaire, zone d'écoute centrale ou centre-arrière. Les résultats ne sont pas directement transposables à une pièce en L ou ouverte sur une cuisine (cas fréquent des salons). La transposition se fait par mesure.
- **Module up-firing DIY** : le filtre de « height cue » Dolby n'est pas documenté publiquement. Un module DIY serait donc une approximation sans garantie de résultat. Les produits « Dolby Atmos Enabled » sont certifiés par Dolby.
- **Grille « taille de pièce » (§8.2)** et seuils de distance derrière le canapé : synthèse de sources grand public et de forums, **estimation**.
- **Part des dialogues au centre (60–80 %)** : ordre de grandeur courant non sourcé précisément (estimation).

---

## Sources

Toutes consultées le 04/12/2026.

Normes et guides officiels :
- Dolby Laboratories, *Dolby Atmos Home Theater Installation Guidelines*, déc. 2018 (PDF, miroir) — https://displaydaily.com/wp-content/uploads/2014/10/dolby-atmos-home-theater-installation-guidelines.pdf (autre miroir : https://www.arcam.co.uk/ugc/tor/AV40/Dolby%20Atmos%20Installation%20Guide/Dolby-Atmos-Home-Theater-Installation-Guidelines.pdf)
- Dolby, *Home Theater Speaker Guide* 5.1.2 Overhead — https://www.dolby.com/siteassets/about/support/guide/setup-guides/5.1.2-overhead-speaker-placement/5_1_2_overhead_speakers_setup.pdf
- Dolby, 5.1.4 Dolby Atmos Enabled — https://www.dolby.com/siteassets/about/support/guide/setup-guides/5.1.4-dolby-atmos-enabled-speaker-placement/5_1_4_atmos_enabled_speaker_setup.pdf
- Dolby, 7.1.2 Overhead — https://www.dolby.com/siteassets/about/support/guide/setup-guides/7.1.2-overhead-speaker-placement/7_1_2_overhead_speaker_setup.pdf
- Dolby, 7.1.4 Overhead — https://www.dolby.com/siteassets/about/support/guide/setup-guides/7.1.4-overhead-speaker-placement/7_1_4_overhead_speaker_setup.pdf
- Dolby, 9.1.6 Overhead — https://www.dolby.com/siteassets/about/support/guide/setup-guides/9.1.6-overhead-speaker-placement/9_1_6_overhead_speaker_setup.pdf
- Dolby, 4.1.2 Overhead — https://www.dolby.com/siteassets/about/support/guide/setup-guides/4.1.2-overhead-speakers-setup/4_1_2_overhead_speaker_setup.pdf
- Dolby, page d'index des guides — https://www.dolby.com/about/support/guide/speaker-setup-guides/ ; page 7.1.4 — https://www.dolby.com/us/en/guide/speaker-setup-guides/7.1.4-overhead-speaker-setup-guide.html
- ITU-R BS.775-3 (08/2012), *Multichannel stereophonic sound system with and without accompanying picture* — https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.775-3-201208-P!!PDF-E.pdf

Constructeurs et processeurs :
- Denon, manuel AVR-X3800H, « Speaker installation » — https://manuals.denon.com/AVRX3800H/NA/en/DRDZSYpvilxnds.php
- Denon, manuel AVR-X4300H, « Speaker installation » — https://manuals.denon.com/AVRX4300h/NA/EN/GFNFSYawzxoxsr.php
- Trinnov, « What is the difference between DTS:X and DTS:X Pro » — https://trinnov.com/en/blog/posts/what-is-the-difference-between-dts-x-and-dts-x-pro
- Trinnov, « Dolby Atmos, DTS:X, Auro-3D, IMAX: what are the differences » — https://trinnov.com/en/blog/posts/dolby-atmos-dts-x-auro-3d-imax-what-are-the-differences
- Trinnov, *Guide de placement des caissons de grave (WaveForming)*, FR, hébergé par HCFR — https://www.homecinema-fr.com/wp-content/uploads/2023/10/Trinnov_Subwoofer_Placement_Guide_FR.pdf
- SVS, « Intro to Dolby Atmos Speakers » — https://www.svsound.com/blogs/speaker-setup-and-tuning/75358787-intro-to-dolby-atmos
- Focal Pro, « Guidelines for Dolby Atmos installation » (extrait de recherche : centre acoustique des hauteurs ≥ 2,4 m, 45°) — https://www.focal.com/en/pro/dolby-atmos

Recherche et mesures :
- T. Welti (Harman), *Subwoofers: Optimum Number and Locations* (livre blanc ; AES préprint 5602) — https://www.harman.com/Documents/multsubs.pdf (lu via Firecrawl, accès direct en erreur TLS ou 503)
- T. Welti, AES Convention Paper 8748 (2012), *Optimal Configurations for Subwoofers in Rooms Considering Seat to Seat Variation and Low Frequency Efficiency* — https://aes2.org/publications/elibrary-page/?id=16490 (résumé)
- T. Welti, A. Devantier, *Low-Frequency Optimization Using Multiple Subwoofers*, AES 2006 — https://aes2.org/publications/elibrary-page/?id=13680 (résumé)
- Secrets of Home Theater & HiFi, « An interview with Todd Welti and Kevin Voecks » — https://hometheaterhifi.com/technical/technical-reviews/an-interview-with-todd-welti-and-kevin-voecks/
- F. Toole, *Sound Reproduction* (4e éd., Toole/Olive/Welti, Routledge) — https://www.routledge.com/Sound-Reproduction-The-Acoustics-and-Psychoacoustics-of-Loudspeakers-Rooms-and-Headphones/Toole-Olive-Welti/p/book/9781032761930 ; compte rendu Enjoy the Music — https://www.enjoythemusic.com/magazine/bas/0609
- Audioholics, « Vertical vs Horizontal Center Channel Speaker Designs » (mesures de lobing MTM ; extraits de recherche, page en 403) — https://www.audioholics.com/loudspeaker-design/vertical-vs-horizontal-speaker-designs
- Audioholics, « What Are Dolby Atmos-Enabled Speakers? » (angle 10–30° du brevet ; extrait de recherche) — https://www.audioholics.com/dolby-atmos-elevation-speaker

Grand public et forums (signalés comme tels) :
- Bose, « 5.1 vs 7.1 surround sound » — https://www.bose.com/stories/5-1-vs-7-1
- The Home Cinema Guide, « 5.1 vs 7.1 » — https://www.the-home-cinema-guide.com/5-1-vs-7-1.html
- Forums Audioholics « 5.1 vs 7.1 THE FINAL BATTLE » — https://forums.audioholics.com/forums/goto/post?id=1065935 (forum)
- Forum What Hi-Fi « Is 7.1 really worth it? » — https://forums.whathifi.com/threads/is-7-1-really-worth-it.31143/latest (forum)
- Forums Audioholics/diyAudio sur la référence THX et la somme LFE + grave redirigé — https://www.diyaudio.com/community/threads/thx-reference-spl-total-or-per-speaker.239137 (forum)
- Discussions sur le timbre matching (forums Audioholics, cinemaconfig.com) — https://cinemaconfig.com/reference/timbre-matching ; https://forums.audioholics.com/forums/threads/definition-of-timbre-matching.21829/latest (forum)
- Son-Vidéo, guide Dolby Atmos (extrait de recherche : plafond plat, sans poutres) — https://www.son-video.com/guide/dolby-atmos-le-son-home-cinema-en-3d
- Easylounge, « Comment choisir un caisson de basses » (extrait de recherche) — https://www.easylounge.com/blogs/guides/comment-choisir-caisson-de-basses

## Sources bloquées (demande d'accès manuel souhaitable)

| Source | Problème | Intérêt |
|---|---|---|
| https://www.thx.com/blog/what-is-the-reference-level/ | HTTP 403 | définition primaire du niveau de référence 85/105/115 dB |
| https://www.soundandvision.com/content/bass-management-and-lfe-channel | HTTP 403 | justification de la coupure à 80 Hz, LFE |
| https://www.audioholics.com/audio-technologies/immersive-audio-loudspeaker-layouts et https://audioholics.com/audio-technologies/dolby-atmos-best-setup-practices | HTTP 403 | comparatif des dispositions Atmos/DTS:X/Auro, critique des modules réfléchissants |
| https://www.audioholics.com/loudspeaker-design/vertical-vs-horizontal-speaker-designs | HTTP 403 (vu via extraits de recherche uniquement) | mesures de lobing du centre |
| https://www.son-video.com/guide/pourquoi-utiliser-deux-caissons-de-basses | HTTP 403 | guide FR sur les deux caissons |
| https://trinnov.com/fr/downloads-library/guide-de-positionnement-des-enceintes-francais | fichier > 10 Mo (WebFetch) | guide de positionnement multi-format (Atmos/DTS:X/Auro) avec angles |
| https://professional.dolby.com/siteassets/cinema-products---documents/dolby-atmos-specifications.pdf | renvoie une page HTML au lieu du PDF | exigences Dolby (bande passante, SPL) des enceintes de salle |
| https://harman.com/Documents/LoudspeakersandRoomsPt3.pdf | HTTP 503 / certificat TLS | conférences de Toole sur le multicanal (surround, timbre, grave) |
| Guide de placement officiel DTS:X | introuvable sur dts.com | angles DTS officiels, s'ils existent |
| Tentative de lecture via navigateur Playwright | refusée par le classificateur de permissions de la session | contournement des 403 non effectué |
