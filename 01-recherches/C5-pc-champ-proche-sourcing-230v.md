# C5 — Scénario A-PC au bureau (champ proche), sourcing hors UE et câblage secteur DIY

> Complément demandé par S2 (trous T6 et T14, priorités P2 et P3) et cadré par les décisions D9 (câblage 230 V accepté), D11 (sourcing hors UE en variante) et D13 (PC au bureau, écoute à moins de 1 m).
> Recherches du 04/12/2026. Prix TTC en euros, marché France/UE, sauf mention. Toute valeur non sourcée est marquée « estimation » ou « calcul ».
> Ce rapport ne recommande aucune des trois orientations finales (kit PC, système préamplifié, kit passif + ampli A/V).

---

## Résumé (≤ 10 lignes)

1. **Au bureau (0,6-1 m), le besoin change d'échelle.** 100 dB crête à 0,8 m demandent 10-25 W par satellite (calcul). La limite vient de l'excursion des petits HP sous 120 Hz, pas de la puissance. Une coupure à 120-150 Hz vers un caisson de 20-25 cm posé sous le bureau est la solution cohérente.
2. **Le large bande de 7-9 cm** (Visaton FRS 8 M 13,50 €, Dayton ND91-4 33,90 €, RS75-4 36,90 €, Tang Band W3-881SJF 38,90 €) ou le **petit coaxial** (Dayton CX120-8 41,95 €, SB12PFC25-4-COAX 56,95 €) évite le problème de raccordement vertical d'un 2 voies écouté de près.
3. **La chaîne la moins chère** : USB → Wondom GAB8 (7.1 en USB, 10 × 50 W, 79 €) avec un bloc 24 V externe et le bass management dans **Equalizer APO**. Sa syntaxe (Channel, Copy, HPQ/LPQ, Delay) permet de le faire. **La combinaison n'a encore été testée par personne** : aucun retour publié n'a été trouvé.
4. **Coût d'un 5.1 de bureau DIY** (calcul) : **≈ 410 €** en éco, **≈ 820 €** en médian, **≈ 2 350 €** en ambitieux. Ajouter **109 €** pour un micro UMIK-1 et **+60 / +135 / +310 €** pour passer en 7.1. Le chiffre de 1 123 € de S1 §6.3 correspondait à des satellites de 13 cm et à un caisson de 30 cm, donc à du matériel de salon.
5. **Repères du commerce** : Logitech Z906 à 249,99-379,95 € selon la date et le vendeur. **Aucun 5.1 Edifier n'est vendu en France** (le S760D est arrêté). Le DIY éco coûte autant ou un peu plus que le Z906. Le DIY médian vise une catégorie que le commerce PC ne propose pas.
6. **Atmos sur PC** : seulement **en HDMI vers un appareil qui décode l'Atmos** (« Dolby Atmos for home theater », Dolby Access, gratuit). Une chaîne USB ou analogique s'arrête au **7.1 PCM**, sans enceintes de hauteur.
7. **Hors UE (D11)** : depuis le 01/07/2026, droit forfaitaire de **3 € par catégorie** pour les colis de 150 € ou moins. Depuis le 01/11/2026, **2 € de frais de traitement par catégorie**, quelle que soit la valeur. La TVA de 20 % reste due (IOSS). Le gain réel est **nul à −25 %** sur les modules et les HP de marque, et de **−30 à −50 %** sur les cartes nues et la petite fourniture. Pas de SAV en pratique.
8. **230 V (D9)** : une Mean Well LRS-350 (≈ 40-50 €, isolation entrée/sortie de 3,75 kV) coûte 3 à 4 fois moins qu'une alimentation linéaire à transformateur torique de 300 VA (≈ 180-230 € tout compris, calcul). Le DIY secteur exige une terre au châssis, un fusible, de l'isolation et des contrôles. Au bureau, un **bloc externe de 24 V suffit et évite tout 230 V**.

---

## 1. Scénario A-PC au bureau (D13)

### 1.1 Ce qui change en champ proche

| Paramètre | Salon (R1, R3) | Bureau, 0,6-1 m (ce rapport) | Conséquence |
|---|---|---|---|
| Distance d'écoute | 2,5-3,5 m | 0,6-1 m | −10 à −13 dB de perte de distance par rapport au salon (calcul : 20·log(3/0,8) = 11,5 dB) |
| Puissance par satellite (100 dB crête) | 60-285 W (R3 §3.3) | **10-25 W** (tableau 1.2) | un module TPA3116 ou TPA3244 suffit |
| Limite physique | puissance, compression | **excursion du cône sous 120 Hz** (tableau 1.3) | coupure à 120-150 Hz au lieu de 80 Hz |
| Directivité verticale | peu sensible à 3 m | **très sensible** : à 0,8 m, quelques cm de hauteur de tête changent l'angle vers chaque HP d'un 2 voies (R1 §9, estimation) | large bande ou coaxial (source quasi ponctuelle) |
| Réflexion sur le plateau | — | filtre en peigne par la réflexion sur le bureau (estimation : creux dans le médium) | satellites surélevés ou inclinés vers les oreilles (pieds de 10-15 cm) |
| Placement ITU (R1 §8.2) | angles ±30°, ±110° | **mêmes angles** à petite échelle : L/R à environ 0,8 m l'un de l'autre, surround derrière le siège sur pieds ou au mur | la centrale tient sous l'écran ; on peut la remplacer par une centrale fantôme |
| Caisson | 30-38 cm, 110-115 dB | **20-25 cm** sous le bureau, près de l'auditeur | la proximité et les parois apportent du gain (estimation : +3 à +6 dB) |
| Atmos / hauteurs | possible via un AVR | peu pertinent physiquement (R1 §8.2) ; possible seulement en HDMI (§1.6) | 5.1 ou 7.1 « à plat » |

### 1.2 Puissance nécessaire (calcul, R3 §3.3, sans gain de pièce, distance 0,8 m)

`P = 10^((SPL − sensibilité + 20·log10(0,8)) / 10)`

| Sensibilité du satellite | 90 dB crête | 95 dB crête | 100 dB crête | 105 dB crête |
|---|---|---|---|---|
| 84 dB/1 W/1 m | 2,5 W | 8 W | 26 W | 81 W |
| 86 dB | 1,6 W | 5 W | 16 W | 51 W |
| 88 dB | 1,0 W | 3 W | 10 W | 32 W |

Au bureau, une écoute à **85 dB moyen avec des crêtes de 95-100 dB** est déjà forte (estimation). Les 50 W sous 4 Ω du GAB8, ou environ 25 W sous 8 Ω, couvrent ce besoin avec de la marge. Ce n'est pas l'ampli qui limite le système, ce sont les HP (§1.3).

### 1.3 Limite d'excursion : à quelle fréquence couper (calcul)

SPL maximal limité par Xmax à 0,8 m, HP sur un plateau (demi-espace) : `p = ρ·(2πf)²·Sd·Xmax / (4π·r)`.

| HP | Sd × Xmax | 60 Hz | 80 Hz | 100 Hz | 120 Hz | 150 Hz |
|---|---|---|---|---|---|---|
| 7-8 cm, Sd ≈ 30 cm², Xmax 0,5 mm (Tang Band W3-881SJF selon la fiche Audiophonics) | 1,5 cm³ | 68 dB | 73 dB | 77 dB | 80 dB | 84 dB |
| 7-8 cm, Xmax 2 mm (valeur typique d'un large bande moderne, estimation) | 6 cm³ | 80 dB | 85 dB | 89 dB | 92 dB | 96 dB |
| 7-8 cm, Xmax 3 mm | 9 cm³ | 84 dB | 89 dB | 93 dB | 96 dB | 100 dB |
| Caisson 20 cm, Sd ≈ 214 cm², Xmax 8,8 mm (Dayton DCS205-4) | 188 cm³ | 110 dB | 115 dB | — | — | — |
| Caisson 25 cm, Sd ≈ 330 cm², Xmax 6 mm (ordre de grandeur PCS10-4, estimation) | 198 cm³ | 111 dB | 116 dB | — | — | — |

Valeurs à 30 et 40 Hz pour les caissons de 20 et 25 cm : **98-104 dB** à 0,8 m, avant le gain du coin sous le bureau. C'est suffisant au bureau. En salon, il faut du 30-38 cm (C4).

**Lecture :**
- Un 3″ coupé à 80 Hz sature autour de **85 dB** : il ne peut pas suivre les crêtes d'un film. Coupé à **120-150 Hz** avec un filtre du 4e ordre, il atteint 92-100 dB. La coupure « standard » de 80 Hz (R1 §5) n'est donc **pas** adaptée aux satellites de 7-9 cm.
- Au-dessus d'environ 120 Hz, on commence à localiser le caisson (R1 §5.3). Au bureau, il est à moins de 1 m et à peu près centré sous l'écran, ce qui rend la coupure haute acceptable (estimation à valider à l'écoute).
- L'Xmax de 0,5 mm affiché pour le W3-881SJF paraît bas pour ce modèle. Il faut vérifier sur la fiche Tang Band avant de le retenir.

### 1.4 Satellites compacts : haut-parleurs candidats (7-12 cm)

| Type | HP | Ø | Caractéristiques (fiche revendeur) | Prix unitaire | Source (04/12/2026) |
|---|---|---|---|---|---|
| Large bande éco | **Visaton FRS 8 M** (8 Ω) | 8 cm | 88 dB, 100 Hz-20 kHz, 30 W (une autre fiche donne 84 dB) | **13,50 €** (Thomann FR) ; 14,40 € (Musicstore) ; 14,95 € (Bürklin) | thomann.fr, musicstore.de, buerklin.com |
| Large bande éco-médian | **Dayton ND91-4** (aluminium) | 9 cm | 86 dB, 65 Hz-17 kHz, 30 W | **33,90 €** | Audiophonics |
| Large bande éco-médian | **Dayton RS75-4** Reference | 7 cm | 85 dB, 170 Hz-20 kHz, 15 W | **36,90 €** (Audiophonics) ; 38,45 € (Soundimports, avec un prix remisé de 31,78 € vu) | Audiophonics, Soundimports |
| Large bande médian | **Tang Band W3-881SJF** | 7,6 cm | 88 dB annoncés (85 dB sur la fiche), Fs 100 Hz, 15 W, Xmax 0,5 mm (à vérifier) | **38,90 €** (Audiophonics, « derniers articles ») ; Soundimports ≈ 36,45 € HT | Audiophonics, Soundimports |
| Large bande médian | **Fountek FR88EX** | 3″ | 15 W, F3 de 79 Hz en reflex | **59,95 €** (Soundimports, en rupture) | Soundimports |
| Large bande haut | **Markaudio Alpair 5** (3e génération) | 5 cm environ | 90 Hz-25 kHz, 15 W, 4 Ω | **99 €** (Masori.de, prix « Cyber Week », peut-être temporaire) | masori.de |
| Coaxial éco | **Dayton CX120-8** | 10-12 cm | 2 voies coaxial, filtre à prévoir | **41,95 €** (prix remisé de 34,67 € vu) | Soundimports ; R8 §1.4 |
| Coaxial médian | **SB Acoustics SB12PFC25-4-COAX** | 10-12 cm | 2 voies coaxial | **56,95 €** (47,07 € remisé vu) | Soundimports |
| Coaxial médian | SB12PACR25-4-COAX | 12 cm | 2 voies coaxial | 68,45 € (stock contradictoire) | Soundimports |
| Référence 2 voies (salon, pour mémoire) | SB13PFC25-4 + ND25FA-4 | 13 cm | conception de R8 §9.1 | 82 € l'enceinte | R8 |

**Large bande ou coaxial au bureau** (synthèse, estimation) :

| Critère | Large bande 7-9 cm | Coaxial 10-12 cm | 2 voies classique 13 cm |
|---|---|---|---|
| Raccordement vertical à moins de 1 m | aucun (une seule source) | bon (centres confondus) | sensible à la hauteur de tête |
| Filtre | aucun ; passe-haut et égalisation dans le PC | filtre passif simple (estimation 10-25 €) ou deux canaux d'ampli + DSP | filtre complet (12-50 €, R8) |
| Aigu au-delà de 12-15 kHz | souvent en baisse hors axe ; égalisable dans l'axe | bon | bon |
| Grave (coupure) | 120-150 Hz | 100-120 Hz | 80-100 Hz |
| Volume de la caisse (estimation) | 1-2,5 L | 3-5 L | 6-10 L |
| Encombrement sur un bureau | minimal | moyen | important |

### 1.5 Chaîne électronique : options et limites

| Bloc | Option | Prix | Ce que ça fait | Limites (sources) |
|---|---|---|---|---|
| **Sortie PC** | 7.1 analogique de la carte mère (Realtek) | 0 € | 8 canaux PCM sur 4 jacks | qualité et bruit variables ; boucles de masse possibles avec plusieurs amplis (R3 §4.1, §6.2) |
| | carte USB 7.1 : StarTech 49,95 € ; Xonar U7 MKII 88-138 € ; Sound Blaster X4 122-149 € | 50-149 € | 8 canaux analogiques | pilote propriétaire ; vérifier qu'Equalizer APO s'installe sur le périphérique (pas d'ASIO) |
| | Wondom UCM-D2A (USB → 8 sorties analogiques) | 57,90 € | module nu | à mettre en boîtier ; même vérification APO |
| | Behringer UMC1820 | 169 € | 10 sorties symétriques (moins de boucles de masse) | **8 canaux WDM non vérifiés** (R3, S2) ; APO ne fonctionne pas en ASIO |
| **Sortie + ampli** | **Wondom GAB8** (5 × TPA3244) | **79 €** (Audiophonics, « derniers articles ») ; 99,95 € (Soundimports) | **USB-C UAC 2.0** 7.1 (sans pilote), **10 × 50 W**, configurations **7.3 / 5.3 / 7.1 / 5.1**, alimentation **15-30 V**, ventilateur fourni, garantie d'1 an (manuel manuals.plus) | aucun DSP ni bass management décrit ; ventilateur (bruit au bureau à vérifier) ; aucun test publié avec Equalizer APO |
| **Ampli seul** | 4 × module TPA3116 stéréo | 4 × 7,90 € (sans marque) ; 4 × 26,90 € (Wondom AA-AB32178) | 8 canaux de 50 W sous 4 Ω | entrées asymétriques ; un bloc par module ou une alimentation commune |
| | Fosi Audio HT4S (4.1) | 139 € | 5 × 30 W | 4.1 seulement : il faut un module de plus pour un 5.1 |
| **Bass management, égalisation, retards** | **Equalizer APO** (gratuit) | 0 € | voir §1.5.1 | APO ne gère que 9 canaux au plus (8 confirmés par le développeur) ; le périphérique doit être déclaré en 7.1 dans Windows ; un utilisateur rapporte une interface USB limitée à 2 canaux (ticket SourceForge #283) ; ne fonctionne pas en ASIO |
| | DSP matériel : Wondom ADAU1701 19,90-42,90 € ; miniDSP 2x4 HD 269,95-279 € | 20-279 € | filtrage indépendant du PC | ajoute des conversions ; utile si le PC n'est pas la seule source |
| **Mesure** | miniDSP UMIK-1 | 109 € | REW, filtres d'égalisation à exporter vers APO | — |

#### 1.5.1 Bass management dans Equalizer APO : principe et exemple (non testé)

La référence de configuration d'Equalizer APO (SourceForge, consultée le 04/12/2026) donne :
- les canaux 7.1 **L, R, C, LFE, RL, RR, SL, SR** (le caisson s'appelle **LFE**, pas « SUB ») ;
- `Copy:` qui remplace un canal par une somme de canaux avec des **coefficients multiplicatifs seulement** ;
- les filtres `HPQ` / `LPQ` (fréquence et Q) ;
- `Delay:` en ms et `Preamp:` en dB ;
- `Convolution:` (fichier WAV) depuis la version 1.0.

Exemple de principe pour un 7.1 coupé à 120 Hz (non testé, à valider par mesure). Un Linkwitz-Riley du 4e ordre s'obtient en enchaînant deux filtres de Butterworth du 2e ordre (Q = 0,707) :

```
Preamp: -10 dB
Copy: LFE=3.16*LFE+L+R+C+SL+SR+RL+RR
Channel: L R C SL SR RL RR
Filter: ON HPQ Fc 120 Hz Q 0.707
Filter: ON HPQ Fc 120 Hz Q 0.707
Channel: LFE
Filter: ON LPQ Fc 120 Hz Q 0.707
Filter: ON LPQ Fc 120 Hz Q 0.707
Channel: all
```

- Le facteur **3,16 (+10 dB)** recrée le gain que l'AVR applique normalement au canal LFE (R1 §5.1). Le préampli de −10 dB laisse de la marge, puisque la somme de huit canaux peut écrêter (estimation à ajuster).
- `Delay:` aligne les distances : au bureau, les écarts de 10-30 cm valent **0,3-0,9 ms** (calcul : 1 ms ≈ 34 cm).
- Windows ne prévoit qu'**une seule fréquence de coupure** dans son modèle de bass management (Microsoft Learn). APO permet une coupure par canal.
- **Risque connu** : un pilote de carte son qui fait son propre traitement peut court-circuiter APO sur le LFE (forum, cas d'une X-Fi). C'est le test prioritaire P3 de S2 : vérifier les 8 canaux, le routage et le LFE avec REW sur le matériel choisi.

### 1.6 Atmos sur PC : ce qui est possible

| Chaîne | Hauteurs | Coût du décodage | Source |
|---|---|---|---|
| PC → USB ou analogique → amplis DIY (GAB8, TPA3116…) | **non** : 7.1 PCM au plus ; Atmos et DTS:X joués comme un lit 7.1 | 0 € | R3 §4.1, §5.3 ; S1 §3.7 |
| PC → HDMI (carte graphique) → AVR Atmos | **oui** : « Dolby Atmos for home theater », lit 7.1.4 + 20 objets dynamiques, application **Dolby Access gratuite** ; DTS:X for home theater (lit 8.1.4.4) | AVR 5.1.2 neuf ≈ 589-649 € (X1800H, R3 §5.4) | Microsoft Learn (15/04/2026), R3 §5.3 |
| PC → HDMI → AVR 7.1 d'occasion sans Atmos | non ; 7.1 LPCM, bass management et correction de l'AVR | 110-230 € (R4, S2) | R4 §2.2 |
| Windows Sonic / Dolby Atmos for Headphones | virtualisation **au casque seulement** | 0 € / payant | R3 §5.3 |

Points pratiques :
- L'option Atmos n'apparaît que si l'appareil HDMI branché annonce l'Atmos (R3 §5.3). Au bureau, l'AVR est vu comme un deuxième écran. Il faut faire passer la vidéo par lui ou utiliser une deuxième sortie HDMI (contrainte connue des HTPC, estimation).
- Avec un AVR, la configuration revient à « kit passif + ampli A/V » posé sur le bureau. Ce n'est plus la chaîne USB décrite plus haut.

### 1.7 Coûts du 5.1 / 7.1 de bureau DIY (calcul à partir des prix ci-dessus et de R8)

**Satellite (par enceinte, clos de 1,5-3 L, 0,25-0,3 m² de panneau)**

| Poste | Éco | Médian | Ambitieux |
|---|---|---|---|
| HP | Visaton FRS 8 M 14 € | Dayton ND91-4 / RS75-4 / TB W3-881SJF ≈ 37 € | Markaudio Alpair 5 99 € (ou coaxial SB12PFC25 57 € + filtre 25 €) |
| Panneau | MDF 0,25 m² × 22,6 € = 5,65 € (R8 §3) | 6 € | contreplaqué 0,3 m² × 43,6 € = 13 € |
| Amortissant, colle, vis, câble | 4 € | 6 € | 8 € |
| Bornier | 2,95 € | 5 € | 10 € |
| Finition (D14) | peinture 4 € | vinyle 8 € | placage 15 € |
| Grille, pieds de bureau | — | 5 € | 10 € |
| **Total par satellite** | **≈ 31 €** | **≈ 67 €** | **≈ 155 €** |

**Caisson de bureau**

| Poste | Éco | Médian | Ambitieux |
|---|---|---|---|
| HP | Dayton PCS10-4, 25 cm, 59,95 € (R8 §1.6) | Dayton DCS205-4, 20 cm, 92,90 € (clos de 5,4 L, F3 78 Hz ; reflex de 13,6 L accordé à 48 Hz, fiche Audiophonics) | Dayton RSS265HF-4, 25 cm, 259,95 € |
| Ampli | canal caisson du GAB8 (50 W), 0 € | Wondom AA-AB31282, 1 × 200 W, 39,90 € | Hypex FA251 (DSP), 349,95 € |
| Coffret, évent, amortissant, finition | 40 € | 55 € | 80 € |
| **Total caisson** | **≈ 100 €** | **≈ 190 €** | **≈ 690 €** |

**Électronique**

| Poste | Éco | Médian | Ambitieux |
|---|---|---|---|
| Sortie + ampli | GAB8 79 € | UCM-D2A 57,90 € + 4 × Wondom AA-AB32178 107,60 € | Behringer UMC1820 169 € + 4 × 3E Audio 260-2-29A PFFB 499,60 € |
| Alimentation | bloc externe 24 V 6 A 26,90 € (aucun 230 V) | bloc externe 24 V 10 A 46,90 € | Mean Well LRS-350-48 39,90 € + embase et fusible 12 € (230 V, §3) |
| Boîtier, connectique | 30 € | 50 € | 100 € |
| DSP | Equalizer APO 0 € | Equalizer APO 0 € | Equalizer APO 0 € (la FA251 traite le caisson) |
| Câbles HP et modulation | 20 € | 30 € | 60 € |
| **Total électronique** | **≈ 156 €** | **≈ 292 €** | **≈ 880 €** |

**Totaux (hors micro de mesure à 109 €)**

| Configuration | Éco | Médian | Ambitieux |
|---|---|---|---|
| **5.1 bureau** (5 satellites + 1 caisson + électronique) | 5 × 31 + 100 + 156 = **≈ 411 €** | 5 × 67 + 190 + 292 = **≈ 817 €** | 5 × 155 + 690 + 880 = **≈ 2 345 €** |
| **7.1 bureau** (+2 satellites ; l'ampli éco et médian a déjà les canaux) | **≈ 473 €** | **≈ 951 €** | **≈ 2 655 €** |
| Avec micro UMIK-1 (5.1) | ≈ 520 € | ≈ 926 € | ≈ 2 454 € |
| Variante « carte mère + 4 × TPA3116 sans marque » au lieu du GAB8 (5.1 éco) | ≈ 31,60 € + bloc 26,90 € + boîtier 30 € + câbles 20 € au lieu de 156 € : **≈ 364 €** | — | — |

Différences avec S1 : la variante « bureau » de S1 §6.3 (1 123 €) reprenait des satellites de salon (13 cm, 2 voies) et un caisson de 30 cm avec plaque d'ampli. Le scénario D13 propre coûte **2,5 à 3 fois moins** en éco. **S1 v2 doit reprendre ces lignes.**

Temps (D19, indicatif) : 15-30 h pour 5 satellites, un caisson et le réglage APO (estimation).

### 1.8 Comparaison avec le commerce

| Produit | Prix constaté | Composition | Ce qu'il a / n'a pas | Source |
|---|---|---|---|---|
| **Logitech Z906** | **279,99 €** (au lieu de 349,99 €, logitech.com FR, « peu de stock ») ; 249,99 € (Logitech BE) ; 348,31 € (Amazon.fr, 14/11/2026) ; 379,95 € (LDLC, R5) ; moyenne sur 90 jours de 291,60 € (Kulturegeek) | 5 satellites de 7,6 cm + caisson, 500 W RMS annoncés, THX | décodeur DD/DTS, entrées optique, coaxiale et 6 canaux analogiques ; **ni HDMI ni Atmos** ; aucune mesure indépendante (R5) | logitech.com, comparateur-gamer.fr, kulturegeek.fr, LDLC |
| **Edifier** | **aucun 5.1 vendu en France** ; le S760D (5.1) est arrêté, dernier prix relevé 499,94 € ; l'offre actuelle va du 2.0 au 2.1 (MR5 249,95 €, S360DB…) | — | — | comparateur-gamer.fr, LDLC, R5 |
| SteelSeries Arena 9 | ≈ 599 € | 5.1 gaming, USB, surround sans fil | — | R5 |
| Teufel Consono 35 Concept Surround | 449,99 € (promotion) | 5.1 avec carte son USB-C | — | R5 |
| **DIY bureau éco** | ≈ 411 € (≈ 364 € avec la carte mère) | 5 × large bande 8 cm + caisson 25 cm + GAB8 | 7.1 possible ; égalisation par mesure ; pas de décodeur DD/DTS matériel (le PC décode) | ce rapport |
| **DIY bureau médian** | ≈ 817 € | large bande ou coaxial « hi-fi » + caisson 20 cm reflex | idem | ce rapport |

Lecture (sans orientation) :
- **Éco** : le DIY coûte autant que le Z906, ou de 30 à 160 € de plus selon la promotion. Il apporte le 7.1, l'égalisation et des HP identifiés. Il n'apporte pas de HP nettement meilleurs que ceux du Z906 : aucune mesure du Z906 n'est publiée, donc la comparaison de qualité reste ouverte.
- **Médian et ambitieux** : le commerce PC n'a pas d'équivalent 5.1 ou 7.1 « hi-fi » avec entrée USB. Le seul repère est la paire de moniteurs 2.0/2.1 de 250-700 € (R5).
- Le Z906 décode le DD/DTS en optique (consoles, TV). Le DIY USB dépend du PC pour le décodage.

---

## 2. Sourcing hors UE (D11)

### 2.1 Règles douanières et TVA au 04/12/2026 (France)

| Mesure | Depuis | Montant | Champ | Source |
|---|---|---|---|---|
| **Droit de douane forfaitaire UE** | **01/07/2026**, mesure temporaire jusqu'au **01/07/2028** | **3 € par catégorie d'article** | ventes à distance de **150 € ou moins** venant de pays hors UE | douane.gouv.fr « Petits colis : ce qui change » ; Commission européenne (29/06/2026) ; news.belgium.be |
| **Frais de traitement** | **01/11/2026** | **2 € par catégorie d'article** | **toute valeur** ; finance les contrôles | douane.gouv.fr |
| Taxe française « petits colis » (2 €) | 01/03/2026 | **abrogée le 01/07/2026** | — | douane.gouv.fr (une page d'aide de La Poste dit encore qu'elle s'applique : contradiction relevée) |
| Envoi de plus de 150 € | — | 2 € par catégorie **+ droits du tarif extérieur commun** (pour la position 8518 : 0-2,5 % selon des sources secondaires, R7 ; TARIC non lu) | — | douane.gouv.fr ; R7 §2.2 |
| **TVA à l'import** | depuis le 01/07/2021 | **20 %** dès le premier euro | 150 € ou moins : perçue à la commande par la plateforme ou le vendeur inscrit à l'**IOSS** ; plus de 150 € : perçue au dédouanement par le transporteur | La Poste (aide en ligne) ; réforme TVA e-commerce de 2021 (connaissance générale, non relue) |
| Frais du transporteur | — | « frais de gestion » de La Poste selon le mode de paiement ; 10-25 € en express (estimation, R7) | colis non dédouanés à la commande | La Poste ; R7 |
| Franchise de 45 € | — | — | **cadeaux entre particuliers** seulement, pas les achats | La Poste |

Règles d'application (douane.gouv.fr) :
- Deux articles **identiques** forment **une** catégorie ; deux articles différents en forment deux. Exemples officiels : un t-shirt de 20 € paie 3 + 2 = 5 € ; un t-shirt et un jouet (35 €) paient 6 + 4 = 10 € ; un casque de 250 € paie 2 € plus les droits du tarif extérieur commun. **Ces montants ne comprennent ni la TVA ni les frais du transporteur.**
- Sont redevables la plateforme, le vendeur ou le transporteur. La douane ne réclame rien directement aux particuliers et met en garde contre les arnaques. Le montant peut être inclus au paiement ou demandé à la livraison ; un refus peut bloquer le colis.
- Acheter sur un site « européen » n'exonère pas : ce qui compte, c'est que la marchandise soit **hors UE au moment de la vente**. Un article expédié depuis un entrepôt de l'UE (offres AliExpress « expédié depuis la France ou l'Allemagne », boutique UE de Fosi) ne paie rien de tout cela.
- Les envois **entre particuliers** ne sont pas concernés.

**Effet sur une commande type de petite électronique** (calcul) :

| Colis (moins de 150 €) | Catégories | Droit + frais | Part sur 60 € de marchandise |
|---|---|---|---|
| 4 cartes TPA3255 identiques | 1 | 5 € | +8 % |
| 1 ampli + 1 carte DSP + borniers + câble | 4 | 20 € | +33 % |
| 10 lots de petites fournitures différentes | 10 | 50 € | **+83 %** : à éviter |

Le nouveau régime pénalise donc les **paniers variés**. Il faut regrouper par article identique.

### 2.2 Délais et SAV

| Canal | Délai | SAV et retours | Source / statut |
|---|---|---|---|
| Revendeur UE (Audiophonics, Soundimports) | 2-4 jours ouvrés (Soundimports) | garantie légale de 2 ans, rétractation de 14 jours, interlocuteur en France ou aux Pays-Bas | R7 §2.1 |
| Boutique UE d'une marque chinoise (eu.fosiaudio.com) | préparation en 1-2 jours ouvrés, transport en 3-7 jours ouvrés ; port gratuit vers la France ; taxes incluses | entrepôts de retour dans l'UE | eu.fosiaudio.com (politique d'expédition et de retour) |
| AliExpress, vendeur dans l'UE | quelques jours (estimation) | protection acheteur de la plateforme | Dealabs (A07 MAX expédié d'Allemagne) |
| AliExpress depuis la Chine (Choice / standard) | 7-15 jours en Choice, 15-30 jours en standard (estimation ; « 15-30 jours » cité par Fosi pour les zones éloignées) | litige par la plateforme (remboursement) ; **retour en Chine souvent plus cher que l'article** ; garantie légale française difficile à faire valoir en pratique (estimation) | — |
| États-Unis (Parts Express, Madisound) | 1-3 semaines (estimation) | retour très coûteux | — |

### 2.3 Gains réalistes par famille de produits

| Article | UE (TTC) | Hors UE | Coût réel hors UE (frais 2026 inclus) | Gain | Source |
|---|---|---|---|---|---|
| Tweeter à ruban **Fountek NeoCD1.0** | **75,00 €** (Audiophonics) ; 89,95 € (Soundimports) | 80,69 € (AliExpress FR, vendeur « GHXAMP », à l'unité ; 94,74 € au plus bas sur 30 jours) | ≈ 85 € (+5 €) | **plus cher** | Audiophonics ; AliExpress (relevé du 04/12/2026) |
| **Fountek FR88EX** | 59,95 € (Soundimports, rupture) | 66,75 $ la paire chez un vendeur eBay américain, + 15,71 $ de port (épuisé) | ≈ 80-90 € la paire avec la TVA et les frais (estimation) | −25 à −35 % si disponible ; **offre instable** | Soundimports ; ebay.com |
| **Tang Band W3-881SJ(F)** | 38,90 € (Audiophonics, SJF) | 55,75 $ chez Parts Express (SJ, prix de liste de 79,99 $) | plus cher une fois le port et la TVA payés | **aucun** | Audiophonics ; parts-express.com |
| **SB Audience** (HP pro, groupe SB, fabriqués en Indonésie) | 199,95-369,95 € (Soundimports, 38 cm, C4) | — | — | ce n'est pas une marque chinoise ; distribuée normalement en UE ; **aucun intérêt** à passer par l'extérieur | C4 ; Soundimports |
| HP chinois sans marque | — | 14-35 $ (AliExpress, 3″ « HiFi ») | +5 € par catégorie | prix bas, mais **pas de paramètres T/S fiables** : il faut mesurer chaque HP (R7) | AliExpress (Firecrawl) |
| **Aiyima A07 MAX** (TPA3255) | 69 € (Audiophonics) | 49,99 € (AliExpress, expédié d'Allemagne, promotion Dealabs non datée) | 49,99 € (pas de douane, vendeur dans l'UE) | **−28 %** en promotion ; −10 à −25 % d'habitude (R7) | dealabs.com ; R8 §6.2 |
| **Fosi Audio** (V3, HT4S, TB10D) | 99-139 € (Audiophonics) ; V3 à 109-115 € (prix conseillé, Kirstein) | boutique UE de Fosi : taxes incluses, port gratuit | identique | **≈ 0-10 %** : c'est déjà un circuit UE | eu.fosiaudio.com ; Audiophonics |
| **Wondom APM2** (ADAU1701) | 19,90 € | 17,90 € | ≈ 23 € | **plus cher** | R7 §2.3 |
| **Wondom GAB8** | 79 € | non relevé hors UE | — | — | Audiophonics |
| Carte nue **TPA3255** | module à 49,90 € (Audiophonics) | 19-24 € | 24-29 € (une seule catégorie) | **−40 à −50 %** | R7 §2.3, R8 §6.1 |
| **3E Audio** (TPA3255 PFFB) | 124,90-129 € (Audiophonics) | non relevé | — | inconnu (boutique AliExpress non lue) | R8 |
| Petite fourniture (borniers, fiches, câble, connecteurs) | — | — | — | **−30 à −60 %** si le colis est groupé et peu varié (estimation, R7) | R7 |
| **Alimentation secteur** (Mean Well ou équivalent) | 24,57-79,90 € (Audiophonics) | variable | — | **à ne pas acheter hors circuit officiel** : contrefaçons de Mean Well et blocs sans certification (risque de sécurité, estimation) | — |

**Ordre de grandeur sur un projet** (calcul, estimation) :
- 5.1 de bureau éco (≈ 411 €) : seuls les petits modules et la fourniture se prêtent au hors UE. Gain probable : **10-40 €**, soit moins de 10 %.
- A actif salon médian (électronique de 707 €, S1 §3.6) : en remplaçant les JAB6 par des cartes TPA3255 nues et des DSP ADAU1701 génériques, l'électronique perd environ 150-250 € (−20 à −35 %), **sans SAV ni constance garantie**. Les HP de marque, eux, ne coûtent pas moins cher hors UE.

### 2.4 Fournisseurs

| Fournisseur | Pays | Produits utiles | Port / douane | Remarque |
|---|---|---|---|---|
| Audiophonics | FR | HP Dayton, Tang Band, Fountek, Visaton ; Wondom, Fosi, Aiyima, 3E Audio ; Mean Well ; protections | port offert dès 149 € | garantie en France ; beaucoup de fins de série |
| Soundimports | NL | HP SB Acoustics, SB Audience, Dayton, Fountek, Scan-Speak ; Hypex, Purifi, ICEpower ; Mean Well GST | 8,45 €, gratuit dès 199 € | −5 % dès 4 pièces identiques |
| Thomann / Musicstore | DE | Visaton, Behringer UMC1820 | — | garantie Thomann de 3 ans |
| Masori | DE | Markaudio, SB Acoustics | — | promotions ponctuelles |
| Lautsprechershop, Intertechnik | DE | kits, composants de filtre | — | R6 |
| RS Online, Bürklin, Mouser, Digikey | FR/DE/UE | **Mean Well d'origine**, transformateurs toriques (Talema, Block), embases IEC, fusibles | — | circuit sûr pour le secteur |
| eu.fosiaudio.com | boutique UE d'une marque chinoise | Fosi | taxes incluses, port gratuit | — |
| AliExpress (boutiques officielles Aiyima, Fosi, 3E Audio… et vendeurs de cartes nues) | CN (parfois entrepôt UE) | cartes TPA3255 / TPA3116, ADAU1701, petite fourniture | 3 € + 2 € par catégorie si moins de 150 € ; TVA par IOSS | regrouper par article identique |
| Parts Express, Madisound | US | Dayton, Tang Band, Markaudio (gamme complète) | TVA + 2 € + droits + frais du transporteur | utile seulement pour une référence introuvable en UE |
| Solen | CA | Tang Band, composants | idem | — |
| JLCPCB, LCSC | CN | PCB, composants (R4) | 3 € + 2 € par catégorie | R4 |

---

## 3. Branche A avec câblage secteur DIY (D9)

### 3.1 Alimentation à découpage ou linéaire : coûts

| Solution | Exemple | Prix | Ce qu'il faut ajouter | Total (calcul) | Source |
|---|---|---|---|---|---|
| **Bloc externe certifié** (aucun 230 V) | 24 V 6 A / 24 V 10 A / 48 V 5 A / Huntkey 48 V 10 A | 26,90 € / 46,90 € / 56,95-69 € / 109 € | rien | 27-109 € | R8 §6.6 |
| **Découpage open frame** | Mean Well **LRS-350-24** (24 V, 14,6 A), **-36**, **-48** | **39,90-49,90 €** | embase IEC avec fusible et interrupteur, câble, cosses, gaines, capot (estimation 12-20 €) | **≈ 55-70 €** pour 350 W | Audiophonics (R8) ; fiche LRS-350 |
| Découpage avec PFC | Mean Well RSP-320 / SE-600-36 | 89,95 € / 109 € | idem | 105-130 € | R8 §6.6 |
| **Linéaire à torique**, petit | torique 100 VA 2 × 24 V | 69,90 € | pont redresseur et condensateurs de filtrage (estimation 20-30 €), embase (12-20 €) | **≈ 100-120 €** pour 100 VA | Audiophonics (R8) |
| **Linéaire à torique, 300 VA** | Talema 2 × 25 V 300 VA (6 A) ; RS PRO 2 × 25 V | **114,89 € / 116,00 €** (96 € HT, RS Online FR) | redresseur et condensateurs (25-40 €), **soft-start** (Hypex 45,90 €) à cause du courant d'appel, embase, boîtier plus solide (2,3 kg) | **≈ 180-230 €** | fr.rs-online.com ; R8 |

Caractéristiques de la LRS-350-24 (fiche Mean Well reproduite) : tenue diélectrique de **3,75 kVAC entrée/sortie**, 2 kVAC entrée/terre (FG), 0,5 kVAC sortie/terre ; isolement de 100 MΩ sous 500 VDC ; norme **UL 62368-1**. Le fusible interne et la classe d'appareil n'ont pas été confirmés dans les extraits lus : il faut lire la fiche complète.

**Lecture technique (calcul et estimation) :**
- Pour un ampli classe D, le découpage revient **3 à 4 fois moins cher** à puissance égale, pèse moins et donne une tension **régulée**.
- Le linéaire non régulé suit le secteur (±10 %) et monte à vide. Avec un secondaire de 2 × 25 V en parallèle, on obtient environ 25 × 1,41 − 1,5 ≈ **34 V DC**, jusqu'à ≈ 37,5 V à +10 % de secteur et à vide (calcul). C'est compatible avec un TPA3255. Un secondaire de 35 V pour viser 48 V donne ≈ 48 V en nominal et **≈ 54 V à vide avec le secteur haut**, au-dessus de la plage recommandée du TPA3255 (au plus 51-53 V selon la fiche TI, à vérifier). C'est un piège fréquent.
- Le torique ne se justifie que pour des **amplis classe AB** ou des modules qui exigent une alimentation symétrique (Hypex UcD, IRS2092 : R3 §6.1). Pour eux, les alimentations symétriques à découpage Connex coûtent 74,91-104,90 € (R8).

### 3.2 Variante de la branche A sans 230 V (S2 T14 / P2) : écart chiffré

| Besoin | Avec 230 V câblé (S1) | Sans 230 V (blocs externes) | Écart (calcul) |
|---|---|---|---|
| Bureau 5.1 / 7.1 (≈ 100-150 W utiles) | inutile | bloc 24 V 6 A 26,90 € ou 10 A 46,90 € | **0 €** : le bureau n'a pas besoin du 230 V |
| A éco salon 5.1 : 3 cartes JAB5 (S1 : LRS-350-36 49,90 € + embase 12 €) | ≈ 62 € | 2 blocs 48 V 5 A (2 × 56,95 €) ou 1 Huntkey 48 V 10 A (109 €), sous réserve de la plage de tension de la JAB5 (non vérifiée) | **+47 à +52 €** |
| A médian salon 5.1 : 3 JAB6 (S1 : 2 × LRS-350-48 + 2 embases = 104 €) | ≈ 104 € | 3 × bloc 48 V 7-8 A (69-99 €) = 207-297 € | **+103 à +193 €** |
| A ambitieux (Hypex NC252MP, alimentation intégrée) | 230 V sur le module | impossible (module secteur) | — |
| Caissons à plaque d'ampli (toutes variantes) | 230 V câblé sur la plaque du commerce | identique : la plaque est un produit fini marqué CE | 0 € |

La variante « sans 230 V » coûte donc **0 € au bureau** et **+50 à +190 € en salon** (5.1). Au-delà de 300-500 W par boîtier, les blocs externes deviennent chers et encombrants, et l'alimentation interne s'impose.

### 3.3 Règles de sécurité pour un appareil secteur DIY à usage personnel

**Cadre (France/UE) :**

| Texte | Ce qu'il couvre | Pour un appareil DIY gardé chez soi | Source |
|---|---|---|---|
| **Directive basse tension 2014/35/UE** (50-1 000 V AC) | mise sur le marché : exigences de sécurité, marquage CE | le **Guide bleu 2022** maintient le principe : un produit fabriqué **pour son propre usage** n'est pas « mis sur le marché ». Un nouvel exemple du guide (fourniture à ses propres salariés) restreint cette exception. **Vendre ou donner l'appareil**, revente d'occasion comprise, peut faire de son auteur un fabricant | Guide bleu 2022 (analyses de cabinets : Cooley, Hogan Lovells, White & Case) ; R3 §6.3 |
| **NF C 15-100** | **installation électrique fixe** du logement : prises 2P+T, différentiel 30 mA sur tous les circuits | ne régit pas l'appareil lui-même. Elle impose que la **prise utilisée soit reliée à la terre et protégée par un différentiel de 30 mA**, ce qui conditionne l'efficacité de la mise à la terre d'un appareil de classe I | Legrand (guide NF C 15-100) ; arrêté du 03/08/2016 cité par ENGIE (non lu) |
| EN 62368-1 (sécurité des appareils audio et vidéo) | règles de conception (isolation, distances, échauffement) | non obligatoire pour l'usage personnel, mais c'est le **bon référentiel** | R3 §6.3 |
| Assurance habitation | responsabilité en cas d'incendie | un appareil artisanal non conforme peut faire contester la prise en charge (à vérifier dans le contrat) | R3 §6.3 |

**Règles pratiques** (synthèse de R3 §6.1-6.3 et de bonnes pratiques EN 62368-1 ; les valeurs numériques sont des estimations à confirmer sur les fiches) :

| Point | Règle |
|---|---|
| Classe de l'appareil | **Classe I** : châssis métallique relié à la terre. **Classe II** : boîtier isolant et double isolation, sans terre. Ne pas mélanger les deux. |
| Entrée secteur | embase IEC C14 avec **porte-fusible et interrupteur** ; fusible **temporisé (T)** sur la phase, calibré d'après le courant d'entrée et le courant d'appel de la fiche (de l'ordre de T2,5-T4 A pour 350 W, estimation) |
| Terre | fil vert/jaune **direct** de l'embase à une **vis dédiée** du châssis (cosse sertie, rondelle éventail, écrou freiné), puis à la borne FG de la Mean Well ; aucun autre fil sur cette vis ; contrôle de continuité de moins de 0,1 Ω (estimation) |
| Isolation | gaines thermorétractables sur chaque soudure et chaque faston 230 V ; **capot isolant** sur le bornier secteur de l'alimentation open frame ; serre-câble sur le cordon ; écart d'au moins quelques mm entre le 230 V et la basse tension, ainsi qu'avec le châssis (lignes de fuite selon EN 62368-1) |
| Câbles | 3 × 0,75-1 mm² de type H05 pour le primaire ; aucun conducteur 230 V accessible au doigt |
| Thermique | ventilation, alimentation non plaquée contre la laine de verre ; **pas de 230 V dans une enceinte** sans compartiment séparé (vibrations, poussière) |
| Mise en service | premier essai **avec une lampe à incandescence en série** ou un variac (limite le courant en cas de court-circuit) ; mesure des tensions à vide ; essai prolongé sous surveillance |
| Protection des HP | temporisation et protection DC (Audiophonics, 8,90-12,90 €), compatible avec les sorties en pont des classe D (R3 §6.2) |
| Achat | **Mean Well et transformateurs achetés en circuit officiel** (Audiophonics, RS, Mouser…) ; pas de bloc secteur sans certification venant de l'extérieur de l'UE |
| Contrôle | relecture du câblage par une personne habilitée avant la mise sous tension (option sans coût chiffré) |

---

## 4. Ce que ces compléments changent pour S1 v2 et le rapport final

| Point | Avant (S1/S2) | Après C5 |
|---|---|---|
| A-PC « bureau » éco | 1 123 € (matériel de salon) | **≈ 411 €** (5.1) / ≈ 473 € (7.1), + 109 € de micro |
| A-PC bureau médian et ambitieux | non chiffrés | ≈ 817 € / ≈ 2 345 € (5.1) |
| Coupure des satellites au bureau | 80 Hz implicite | **120-150 Hz** pour du 7-9 cm (limite d'excursion) |
| Bass management PC | « Equalizer APO, plausible » | syntaxe vérifiée (Channel, Copy, HPQ/LPQ, Delay) ; exemple fourni ; **test matériel encore à faire** |
| Variante sans 230 V | non chiffrée | 0 € au bureau ; +50 à +190 € en A salon 5.1 |
| Douane 2026 | non vérifiée (404) | **confirmée** sur douane.gouv.fr : 3 € et 2 € par catégorie, dates, exemples |
| Sourcing hors UE | −30-60 % sur la petite fourniture | confirmé pour les cartes nues et la fourniture ; **nul ou négatif** sur les HP de marque et les DSP Wondom ; Fosi est déjà vendu en circuit UE |

---

## Hypothèses et incertitudes

- **GAB8 + Equalizer APO** : aucune preuve publiée que les 8 canaux USB du GAB8 apparaissent dans APO et que le routage du LFE fonctionne. Le GAB8 est en « derniers articles » chez Audiophonics, avec une garantie d'1 an et un ventilateur dont le bruit au bureau est inconnu.
- **Exemple de configuration APO** : construit d'après la référence de configuration, non testé. Les gains (+10 dB sur le LFE, préampli de −10 dB) sont à ajuster par mesure.
- **Calculs d'excursion** : modèle de piston en demi-espace sans pertes. Les Sd et Xmax des 3″ sont typiques (estimation) sauf mention. Le gain apporté par le bureau et le coin est estimé.
- **Prix des HP large bande** : relevés dans des extraits de recherche web ou sur des fiches, avec des stocks souvent « derniers articles » ou en rupture (Fountek FR88EX, W3-881SJF). L'Alpair 5 à 99 € est un prix promotionnel. Le prix du Markaudio CHN-50 n'a pas été trouvé.
- **Coûts des coffrets, finitions et boîtiers** : estimations à partir de R8 (MDF à 22,6 €/m², contreplaqué à 43,6 €/m²).
- **Prix des Z906** : très variables (249,99-379,95 €). Aucun relevé exact du mois de décembre 2026.
- **Douane** : droits du tarif extérieur commun sur la position 8518 non lus dans TARIC (0-2,5 % selon des sources secondaires). Frais de gestion de La Poste non chiffrés. Contradiction entre pages de La Poste sur l'abrogation de la taxe française de 2 € : douane.gouv.fr (abrogation au 01/07/2026) fait foi ici.
- **Hors UE** : les prix AliExpress fluctuent chaque jour et dépendent du vendeur. Les offres « expédié depuis l'UE » changent le calcul (pas de douane). Les gains donnés sont des ordres de grandeur.
- **230 V** : calibres de fusible, distances d'isolement et seuils de continuité donnés à titre indicatif. La fiche complète de la LRS-350 (fusible interne, schéma) et le texte du Guide bleu n'ont pas été lus en entier. La compatibilité des cartes JAB5/JAB6 avec des blocs de 48 V n'a pas été vérifiée.
- **Tension maximale du TPA3255** (51-53 V) : valeur de mémoire, à vérifier sur la fiche Texas Instruments.

---

## Sources (consultées le 04/12/2026)

**Bureau, HP, électronique**
- Thomann FR, Visaton FRS 8 M : https://www.thomann.fr/visaton_frs_8m.htm ; Musicstore : https://musicstore.de/en_DE/EUR/Visaton-FRS-8-M-8-Ohm/art-PAH0020347-000 ; Bürklin : https://www.buerklin.com/en/p/visaton/acoustic-signal-transmitters/frs-8-m-8-ohm/38M690
- Audiophonics, Dayton ND91-4 : https://www.audiophonics.fr/fr/medium-bas-medium-large-bande/dayton-audio-nd91-4-haut-parleur-large-bande-aluminium-30w-4-ohm-86db-65hz-17khz-o9cm-p-11909.html
- Audiophonics, Dayton RS75-4 : https://www.audiophonics.fr/fr/medium-bas-medium-large-bande/dayton-audio-rs75-4-reference-haut-parleur-large-bande-15w-4-ohm-85db-170hz-20khz-o7cm-p-8493.html ; Soundimports : https://www.soundimports.eu/dayton-audio-rs75-4.html
- Audiophonics, Tang Band W3-881SJF : https://www.audiophonics.fr/en/midrange-midbass-full-range/tang-band-w3-881sjf-speaker-driver-full-range-15w-8-ohm-88db-100hz-20khz-o-76cm-p-9397.html ; Soundimports : https://www.soundimports.eu/tang-band-w3-881sjf.html ; Parts Express (W3-881SJ) : https://www.parts-express.com/Tang-Band-W3-881SJ-3-Cast-Frame-Neodymium-Driver-264-812
- Soundimports, Fountek FR88EX : https://www.soundimports.eu/en/fountek-fr88ex.html ; eBay (FR88EX) : https://www.ebay.com/p/Pair-Fountek-FR-88-EX-3-Neodymium-Full-Range-Driver-Speaker-8-Ohm-84-3-DB-1-Coil/1130100486
- Masori, Markaudio Alpair 5 : https://masori.de/en/collections/mitteltoner/products/alpair-5
- Soundimports, coaxiaux : https://www.soundimports.eu/en/cx120-8.html ; https://soundimports.eu/en/sb-acoustics-sb12pfc25-4-coax.html ; https://www.soundimports.eu/en/sb-acoustics-sb12pacr25-4-coax.html
- Audiophonics, Dayton DCS205-4 : https://www.audiophonics.fr/fr/hifi-dayton-audio/dayton-audio-dcs205-4-classic-haut-parleur-subwoofer-150w-4-ohm-89db-30hz-200hz-o20cm-p-12688.html
- Manuel du Wondom GAB8 (manuals.plus, lu via Firecrawl) : https://manuals.plus/m/7ec486c3b082d7ac8ee1648762012b1b5c3cf971f8613ee2b583afd56d5300dd
- Equalizer APO, référence de configuration : https://sourceforge.net/p/equalizerapo/wiki/Configuration%20reference/ ; ticket #283 (multicanal) : https://sourceforge.net/p/equalizerapo/tickets/283 ; ticket #205 (Copy) : https://sourceforge.net/p/equalizerapo/tickets/205 ; diyAudio, APO comme filtre : https://www.diyaudio.com/community/threads/can-equalizer-apo-function-as-a-crossover.262233/
- Microsoft Learn, bass management : https://learn.microsoft.com/en-us/windows-hardware/drivers/audio/bass-management
- Logitech Z906 : https://www.logitech.com/fr-fr/products/speakers/z906-surround-sound-system.980-000468.html ; https://www.logitech.com/fr-be/shop/p/z906-surround-sound-system.980-000468 ; comparateur-gamer : https://www.comparateur-gamer.fr/prix/logitech-z906-systeme-de-haut-parleurs-avec-son-surround-5-5053460694185 ; Kulturegeek : https://kulturegeek.fr/comparateur/produit/haut-parleurs-51-z906-41053 ; LDLC : https://www.ldlc.com/fiche/PB00113078.html
- Edifier : https://www.comparateur-gamer.fr/enceintes?marque=Edifier ; LDLC MR5 : https://www.ldlc.com/fiche/PB00696170.html
- Rapports internes : R1 §5, §8.2 ; R3 §3.3, §4, §5.3, §6 ; R4 §2.2, §3.2 ; R5 §3 ; R7 §2 ; R8 §1, §3, §6, §9 ; S1 §1.6, §3.6-3.7, §6.3 ; S2 ; C4.

**Douane, TVA, sourcing**
- Douane, « Petits colis : ce qui change pour vos achats en ligne » : https://www.douane.gouv.fr/petits-colis-ce-qui-change-pour-vos-achats-en-ligne
- Douane, actualité sur les importations de faible valeur (08/07/2026) : https://www.douane.gouv.fr/actualites/importations-de-faible-valeur-informations-reglementaires-destination-des-operateurs
- Commission européenne, droit de 3 € (29/06/2026) : https://commission.europa.eu/news-and-media/news/ensuring-fairness-and-safety-eur3-customs-duty-low-value-parcels-2026-06-29_fr
- info.gouv.fr, taxe petits colis : https://www.info.gouv.fr/actualite/taxe-sur-les-petits-colis-ce-qui-change ; Service-Public : https://www.service-public.gouv.fr/particuliers/actualites/A18985 ; news.belgium.be : https://news.belgium.be/fr/node/44310/pdf
- La Poste, droits et taxes à l'importation : https://aide.laposte.fr/contenu/de-l-etranger-et-l-outre-mer-vers-la-metropole-quels-sont-les-droits-et-taxes-a-payer-a-l-importation ; frais de gestion : https://aide.laposte.fr/professionnel/contenu/pourquoi-la-poste-applique-des-frais-de-gestion-a-l-importation ; cadeaux : https://aide.laposte.fr/contenu/dois-je-payer-des-droits-et-taxes-a-l-importation-si-je-recois-un-cadeau-ou-des-effets-personnels
- Parcelsapp, guide douane France : https://parcelsapp.com/fr/customs/france
- Fosi Audio, politique d'expédition UE : https://eu.fosiaudio.com/pages/shipping-policy ; retours : https://eu.fosiaudio.com/pages/return-policy
- Dealabs, Aiyima A07 MAX : https://www.dealabs.com/bons-plans/aiyima-a07-max-amplificateur-audio-domestique-300w-x2-tpa3255-classe-d-3361581
- Audiophonics, Fountek NeoCD1.0 : https://www.audiophonics.fr/en/tweeter/fountek-neo-cd10-speaker-driver-ribbon-tweeter-20w-5-ohm-90db-2000hz-40khz-o38cm-p-2865.html ; Soundimports : https://www.soundimports.eu/en/fountek-neocd10.html
- AliExpress FR, recherche « fountek speaker » (lue via Firecrawl) : https://www.aliexpress.com/w/wholesale-fountek-speaker.html ; annonce NeoCD1.0 : https://fr.aliexpress.com/item/1005012758808868.html
- Audiophonics, Fosi V3 : https://www.audiophonics.fr/fr/amplificateur-integre/fosi-audio-v3-amplificateur-stereo-class-d-tpa3255-2x225w-4-ohm-p-17954.html ; Kirstein : https://www.kirstein.de/fr/HiFi/Amplificateurs-hi-fi-et-recepteurs-AV/Amplificateur-HiFi-Stereo-Fosi-Audio-V3.html

**Secteur 230 V**
- RS Online FR, transformateurs toriques 300 VA : https://fr.rs-online.com/web/p/transformateurs-toriques/2238207 ; https://fr.rs-online.com/web/p/transformateurs-toriques/1233988 ; https://fr.rs-online.com/web/p/transformateurs-toriques/7529378
- Fiche Mean Well LRS-350 (copies) : https://www.led-card.com/PDF/LRS-350-24.pdf ; https://www.meanwellaustralia.com.au/sites/default/files/2025-05/MEAN%20WELL%20LRS-350%20DATA%20SHEET.pdf ; RS UK : https://uk.rs-online.com/web/p/switching-power-supplies/1065869
- Commission européenne, Guide bleu 2022 : https://single-market-economy.ec.europa.eu/news/blue-guide-implementation-product-rules-2022-published-2022-06-29_en ; analyses : https://products.cooley.com/2022/07/08/the-new-blue-eu-updates-key-blue-guide-to-products-laws/ ; https://www.hoganlovells.com/en/publications/new-eu-blue-guide-june-2022-long-awaited-how-does-it-shape-up ; https://www.whitecase.com/insight-alert/revised-eu-blue-guide-product-rules-zooms-e-commerce-modificationsrepairs-assembling
- Commission européenne, directive basse tension : https://single-market-economy.ec.europa.eu/sectors/electrical-and-electronic-engineering-industries-eei/low-voltage-directive-lvd_en
- Legrand, norme NF C 15-100 : https://www.legrand.fr/mon-projet/je-me-prepare/la-norme-nf-c-15-100 ; différentiel 30 mA : https://www.legrand.fr/questions-frequentes/a-quoi-sert-un-interrupteur-differentiel-de-30-ma ; ENGIE : https://particuliers.engie.fr/electricite/conseils-electricite/conseils-installation-electrique/comprendre-norme-nfc-15-100-norme-C15-100.html

Outils : WebSearch (fonctionnel pour cette section), WebFetch, Firecrawl (4 appels : 1 recherche, 2 lectures de page, et la lecture du manuel GAB8 comptée parmi elles).

---

## Sources bloquées

| Source | Problème | Information recherchée |
|---|---|---|
| doc.soundimports.nl, PDF du manuel GAB8 | HTTP 404 | modes 7.3 et 5.3, filtrage des sorties caisson, détails USB |
| manuals.plus (WebFetch) | HTTP 403 (lu en résumé seulement via Firecrawl) | tableau des performances électriques du GAB8 |
| Soundimports, catégorie des HP large bande | HTTP 404 (URL inconnue) | liste complète des 2-4″ et prix |
| Audiophonics, ND90-8, ND65-8, DC200-8 | prix absents des extraits | prix des large bande et du 20 cm éco |
| AliExpress, annonces Fountek / Tang Band d'origine, boutiques 3E Audio et Wondom | page de recherche dynamique sans les références voulues | gains réels sur les HP chinois de marque et sur les modules |
| TARIC (Commission européenne) | non consulté (déjà bloqué dans R7) | taux de droit des positions 8518 21/22/29/40 |
| Texte du Guide bleu 2022 (PDF de la Commission) | non lu en entier | formulation exacte de l'exception « usage propre » |
| Fiche complète Mean Well LRS-350 (meanwell.com) | lue en extraits seulement | fusible interne, raccordement FG, classe |
| Arrêté du 03/08/2016 (Légifrance) | non consulté | champ d'application exact de la NF C 15-100 |
| La Poste, grille des frais de gestion à l'import | non trouvée | montant pour un colis de plus de 150 € |
