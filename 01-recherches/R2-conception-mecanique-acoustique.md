# R2 — Conception mécanique et acoustique des enceintes DIY

*Rapport intermédiaire, étude de faisabilité « Système d'enceintes home-cinéma DIY ». Rédigé et sources consultées le 4 décembre 2026. Marché de référence : France/UE, prix TTC.*

---

## Résumé (≤ 10 lignes)

1. Un projet d'enceintes DIY se joue sur quatre choix : les haut-parleurs (HP), la charge (clos, reflex, radiateur passif…), le coffret (matériau, renforts, étanchéité) et la **mesure**. Sans mesure, le filtre est approximatif, et c'est la cause n°1 d'échec d'un premier projet.
2. Les paramètres Thiele-Small (Fs, Qts, Vas, Xmax, Sd) donnent le volume et la charge. Exemple calculé : un boomer SB Acoustics de 16,5 cm (Qts 0,42, Vas 27 L) demande environ 15 L en clos (Qtc 0,707, Fc ≈ 61 Hz). Un 30 cm Dayton UM12-22 (Qts 0,59, Vas 46,8 L) demande 56 L en clos à Qtc 0,8 (Fc ≈ 36 Hz) et 107 L à Qtc 0,707.
3. Si toutes les enceintes sont coupées à 80 Hz vers un caisson, des enceintes **closes et compactes** suffisent sur tous les canaux sauf le caisson. Le caisson, lui, concentre volume, bois, poids et coût du HP.
4. Le MDF 18-19 mm (22-25 mm pour un caisson), renforcé et collé à la colle vinylique, reste la référence prix/performance. Le contreplaqué bouleau est plus léger, plus rigide et plus cher (environ 40-55 €/m² contre environ 20-25 €/m² pour le MDF).
5. Surfaces de panneaux, renforts compris : environ 0,3 m² par satellite ou module Atmos, 0,7-0,9 m² par bibliothèque ou centrale, 1,5-2,2 m² par colonne, 1,1-1,5 m² par caisson clos, 2,3-4,3 m² par caisson reflex. Un 5.1 « bibliothèques » demande environ 5,3 m² ; un 7.2.4 avec colonnes environ 11,3 m².
6. Logiciels gratuits : WinISD (charges), VituixCAD 3 (filtres, diffraction, directivité), Boxsim (Visaton), Hornresp (pavillons), REW 5.31 (mesure). Matériel de mesure : UMIK-1 (109 € TTC), UMIK-2 (265 € TTC), DATS V3 (159,90 € TTC, impédance et T/S).
7. Erreurs typiques d'un premier projet : oublier la compensation de baffle step, faire confiance aux courbes des fabricants mesurées sur grand baffle, avoir des fuites d'air, sous-estimer le volume réel (HP, évent, renforts), placer des évents bruyants (vitesse d'air trop élevée), viser trop haut (3 voies, ligne de transmission) dès le premier coup.

---

## 1. Haut-parleurs : types et paramètres

### 1.1 Familles de haut-parleurs

| Type | Plage typique | Usage home-cinéma | Points forts | Limites |
|---|---|---|---|---|
| **Boomer / grave (woofer)** 16,5-25 cm | 30 Hz – 2-3 kHz | frontales, colonnes | sensibilité, débattement | directivité qui se resserre au-dessus d'environ 2-3 kHz pour un 16,5 cm |
| **Grave-médium** 10-16,5 cm | 50 Hz – 3-4 kHz | toutes les enceintes 2 voies, centrale | polyvalent | grave limité en clos compact (les canaux coupés à 80 Hz n'en ont pas besoin) |
| **Médium** 7,5-12 cm (cône ou dôme) | 300 Hz – 4 kHz | 3 voies (frontales, centrale) | dispersion, faible distorsion | un filtre en plus, coût et complexité |
| **Tweeter dôme** 19-28 mm (soie/textile, alu, béryllium…) | 1,5-20 kHz | universel | dispersion homogène horizontale et verticale | sensibilité et SPL moyens ; améliorable avec un guide d'ondes |
| **Tweeter ruban / AMT** | 2-20 kHz et plus | frontales, centrale | grande dispersion horizontale (si monté verticalement), faible masse | dispersion **verticale** étroite : la hauteur d'écoute devient critique ; coût |
| **Moteur à compression + pavillon / guide d'ondes** | 1-20 kHz | frontales, grandes pièces | sensibilité très élevée (> 100 dB), directivité contrôlée | encombrement, coloration si mal conçu |
| **Coaxial** (tweeter au centre du grave) | 60 Hz – 20 kHz | centrale, surround, plafond (Atmos) | source ponctuelle, dispersion symétrique, baffle compact, parfait encastré | gamme de choix réduite, intermodulation, filtre parfois délicat |
| **Large bande** 7,5-12 cm | 80 Hz – 15-18 kHz | surround, Atmos, PC | pas de filtre, cohérence | directivité qui se resserre dans l'aigu, SPL limité, grave faible (doit être coupé au caisson) |
| **HP de caisson** 25-46 cm, long débattement | 15-200 Hz | caisson | Xmax de 12-28 mm | volume de coffret, puissance d'ampli nécessaire |
| **Radiateur passif** | sous Fb | caissons compacts, petites enceintes | pas de bruit d'évent, petit volume | prix (souvent au niveau du HP actif), réglage par la masse |

Sources : discussions ribbon/AMT/dôme sur AVNirvana et diyAudio (avis de forum, à prendre comme tels) ; directivité des cônes (diyAudio, Acoustic Frontiers). Le diamètre d'un cône fixe la fréquence au-dessus de laquelle il se met à « beamer » : un 16,5 cm de 12,7 cm de diamètre émissif commence à se directiver vers 2,7 kHz. C'est pourquoi les 2 voies 16,5 cm sont filtrées vers 2-2,5 kHz.

### 1.2 Paramètres Thiele-Small : ce qu'il faut savoir lire

| Paramètre | Signification | Usage pratique |
|---|---|---|
| **Fs** (Hz) | résonance à l'air libre | limite basse « naturelle » ; un caisson vise Fs < 30 Hz |
| **Qts** (Qes, Qms) | amortissement total (électrique + mécanique) | Qts ≈ 0,3-0,45 : plutôt reflex ; Qts ≈ 0,4-0,7 : plutôt clos (règle indicative) |
| **EBP = Fs/Qes** | indice de charge | < 50 : clos ; 50-90 : les deux ; > 90 : reflex (indicatif) |
| **Vas** (L) | volume d'air de même compliance que la suspension | dimensionne le coffret (Vas grand → coffret grand) |
| **Sd** (cm²) | surface émissive | avec Xmax, donne le volume d'air déplacé Vd |
| **Xmax** (mm) | débattement linéaire (crête) | limite le SPL dans le grave ; les méthodes de mesure varient selon les fabricants |
| **Vd = Sd × Xmax** | volume déplacé | critère n°1 pour un caisson (SPL max à 20-30 Hz) |
| **Sensibilité** (dB/2,83 V/1 m) | rendement | en baffle infini ; en coffret réel il faut retirer jusqu'à environ 6 dB dans le bas-médium (baffle step, §3.5) |
| **Re, Le, Bl, Mms** | électrique et mécanique | Le (inductance) influence le filtre ; Mms et Bl sont utiles aux simulateurs |

Sources : Wikipedia « Thiele/Small parameters », Eminence « Understanding Loudspeaker Data », the12volt (seuils EBP). Les seuils varient selon les sources ; ce sont des points de départ, la simulation tranche.

**Formules utiles (clos)** : Vb = Vas / ((Qtc/Qts)² − 1) ; Fc = Fs × Qtc/Qts.

**Exemples calculés** à partir des fiches constructeur (calcul de l'auteur, à vérifier par simulation) :

| HP | Fs | Qts | Vas | Xmax | Clos Qtc 0,707 | Clos Qtc 0,8 | Clos Qtc 0,9 |
|---|---|---|---|---|---|---|---|
| SB Acoustics SB17NRX2C35-8 (16,5 cm papier) | 36,5 Hz | 0,42 | 27 L | 5,5 mm (11 mm crête à crête) | **14,7 L**, Fc 61 Hz | 10,3 L, Fc 70 Hz | 7,5 L, Fc 78 Hz |
| Dayton Audio UM12-22 (30 cm caisson) | 26,2 Hz | 0,59 | 46,8 L | 19 mm | 107 L, Fc 31 Hz | **56 L**, Fc 36 Hz | 35 L, Fc 40 Hz |

Remarques :
- Pour le UM12-22, Dayton indique aussi une charge **reflex de 2 pi³ (≈ 57 L net) pour F3 ≈ 25 Hz**. Les recommandations en clos publiées varient selon les sources (1,5 à 3 pi³), ce qui montre l'intérêt de simuler soi-même.
- Pour un canal filtré à 80 Hz, un SB17NRX en clos d'environ 10 L (Qtc ≈ 0,8, Fc ≈ 70 Hz) suffit : c'est la clé des enceintes compactes en home-cinéma.

### 1.3 Critères de choix par canal (vue mécanique et acoustique)

| Canal | Configuration typique DIY | Charge conseillée si bass management à 80 Hz | Points de vigilance |
|---|---|---|---|
| **Frontales G/D** | 2 voies 16,5 cm + dôme ; 2,5 voies ou 3 voies en colonne | clos 10-20 L ou reflex 18-30 L ; colonne 40-90 L si usage stéréo pleine bande | timbre de référence de tout le système ; sensibilité 86-90 dB |
| **Centrale** | idéalement la **même** que les frontales (ou même HP en version couchée) ; WTW (grave-tweeter-grave) horizontal ; 3 voies avec médium vertical ; coaxial | clos 15-35 L | un WTW couché crée des lobes horizontaux. C'est acceptable jusqu'à environ ±20-25° ; au-delà, préférer un 3 voies à médium/tweeter empilés ou un coaxial. Coupure WTW basse (< 2 kHz) |
| **Surround latérales / arrière** | 2 voies 10-13 cm, coaxial, ou version réduite des frontales | clos 4-10 L | même tweeter que les frontales pour l'homogénéité ; possibilité de bipôle/dipôle |
| **Hauteur Atmos (on-wall / top)** | coaxial 10-16,5 cm ou 2 voies 10 cm ; large bande possible | clos 3-8 L | coupure 100-120 Hz conseillée ; enceinte inclinée vers le point d'écoute |
| **Plafond encastré** | coaxial 16,5-20 cm avec back-box | **clos** (pas d'évent sans mesure) 8-15 L ; profondeur limitée (exemple de build : 115 mm hors tout) | étanchéité de la boîte et du plafond, isolation, poids sur le placo |
| **Up-firing (Dolby Enabled)** | large bande ou coaxial + filtre de « hauteur » | clos 2-5 L | filtre spécifique (notch vers 7 kHz) ; résultats très dépendants du plafond ; peu de références DIY |
| **Caisson(s)** | 25-46 cm longue course | clos (petites pièces, room gain) ou reflex/radiateur passif (SPL à 20 Hz) | voir §2.3 |

Sources : Audioholics (centrales MTM horizontal/vertical, articles accessibles via la recherche ; page directe bloquée en 403) ; forum Audioholics sur les back-boxes Atmos ; diyAudio (plafond coaxial en clos).

---

## 2. Charges acoustiques

### 2.1 Comparatif des charges

| Charge | Principe | Pente sous la coupure | Volume relatif | Avantages | Inconvénients | Difficulté DIY |
|---|---|---|---|---|---|---|
| **Clos** | coffret étanche | 12 dB/oct | 1 (référence) | réponse impulsionnelle propre, tolérant aux erreurs, pente douce qui se combine au gain de pièce, se corrige facilement par égalisation (transformée de Linkwitz) | moins de grave par litre, plus de puissance nécessaire | **faible** |
| **Bass-reflex** | évent accordé sur Fb | 24 dB/oct | 1,3-2× | +3 à +6 dB autour de Fb, moins d'excursion vers Fb | bruit d'évent (chuffing), résonances de tube, tolérance faible, le HP se décharge sous Fb (filtre passe-haut subsonique nécessaire) | moyenne |
| **Radiateur passif** | membrane lestée à la place de l'évent | 24 dB/oct, avec un creux à la résonance du radiateur | 1-1,5× | pas de bruit, petit coffret | coût ; le radiateur doit déplacer environ 2× le volume du HP actif (Xmax × Sd) ; réglage par la masse | moyenne |
| **Pavillon (horn) / guide d'ondes** | adaptation d'impédance acoustique | — | très grand en grave | sensibilité, contrôle de directivité | taille (pavillon grave rarement compatible avec un salon), simulation sous Hornresp | élevée (grave) ; moyenne (guide d'ondes d'aigu imprimé en 3D) |
| **Ligne de transmission / quart d'onde (TL, TQWT)** | conduit replié amorti | variable | 1,5-3× | grave étendu, peu de bruit | conception (feuilles MathCad de M. J. King, Hornresp), menuiserie complexe | **élevée** |
| **Passe-bande (4e/6e ordre)** | HP enfermé, sortie par évent | — | grand | efficacité dans une bande étroite | réponse « pointue », difficile à réussir | élevée |
| **Baffle plan / dipôle** | sans coffret | 6 dB/oct + égalisation | — | rendu « ouvert » | demande beaucoup de débattement et d'égalisation, placement loin des murs | moyenne |

Sources : ESP (R. Elliott, « Loudspeaker enclosure design »), Parts Express (radiateurs passifs, règle des 2×), AE Speakers (FAQ radiateurs passifs), diyAudio (ports, Hornresp), t-linespeakers.org (lignes de transmission).

### 2.2 Évents : règles de dimensionnement

- Longueur d'un évent cylindrique : L = 23 562,5 × D² × N / (V × F²) − k × D (D et L en cm, V en litres, F en Hz, k ≈ 0,73 pour une extrémité libre et une extrémité au ras du panneau). Exemple : 50 L, 35 Hz, un évent de 10 cm → environ 31 cm. Mesurer après fabrication : l'accord réel s'écarte souvent de quelques pourcents (Omni Calculator, diyAudio).
- **Vitesse d'air** maximale conseillée : environ 15-17 m/s pour éviter le bruit (WinISD, subwoofer-builder.com). Certains calculateurs tolèrent 22 m/s. Un évent évasé (flared) réduit nettement le bruit.
- Un évent rectangulaire (slot) demande plus de section qu'un rond à accord égal. Pour un caisson, la longueur d'évent devient vite un problème (évent replié, ou radiateur passif).
- Première résonance de tube : la placer au moins une octave au-dessus de la coupure passe-bas du caisson.
- Ne pas placer l'évent arrière contre un mur ni à côté du tweeter (ESP).

### 2.3 Cas particulier du caisson

| Critère | Clos | Reflex / radiateur passif |
|---|---|---|
| Volume (HP de 30 cm) | 35-110 L net selon le HP et le Qtc (exemple UM12-22 : 56 L à Qtc 0,8) | 60-150 L net (exemple UM12-22 : 57 L Dayton, F3 25 Hz ; les designs « gros SPL » montent à 120-150 L) |
| Grave à 20 Hz | moindre, compensé par le **gain de pièce** et l'égalisation | +6 à +9 dB dans l'infra-grave (mesure S&V sur un SVS PC-13 Ultra : 116,9 dB évents ouverts contre 108,2 dB évents bouchés entre 20 et 31,5 Hz) |
| Pièce adaptée | petite à moyenne (< 40-50 m²) | grande pièce, ou recherche de niveau maximal |
| Puissance d'ampli | élevée (300-1000 W pour un 30 cm en clos égalisé) | moindre à SPL égal |
| Risque DIY | faible | évent bruyant, protection subsonique obligatoire |

**Gain de pièce** (SVS) : il commence à la fréquence dont la demi-longueur d'onde égale la plus grande dimension de la pièce (environ 28 Hz pour 6,1 m, 35 Hz pour 4,9 m, 47 Hz pour 3,7 m) et apporte environ +7 à +9 dB par octave en dessous. Un clos (pente de 12 dB/oct) s'y combine naturellement ; un reflex profond peut devenir trop riche dans une petite pièce.

**Ordres de grandeur de volumes de caisson** (net, hors HP, renforts et évent) : 25 cm clos 25-50 L ; 30 cm clos 40-110 L ; 30 cm reflex 60-150 L ; 38 cm clos 60-120 L ; 38 cm reflex 150-250 L ; 46 cm reflex 250-400 L. Synthèse de l'auteur, à partir des fiches Dayton, des calculateurs (MTX, everycalculators) et des projets publiés ; **estimation**.

Plusieurs caissons, ou deux HP plutôt qu'un seul plus gros, lissent les modes de pièce : voir R1. Mécaniquement, deux caissons de 30 cm clos d'environ 60 L sont plus faciles à fabriquer, transporter et placer qu'un 46 cm reflex de 350 L.

---

## 3. Coffrets : matériaux, épaisseurs, renforts, assemblage

### 3.1 Matériaux

| Matériau | Densité (ordre de grandeur) | Prix France (TTC, constaté ou estimé) | Avantages | Inconvénients | Usage conseillé |
|---|---|---|---|---|---|
| **MDF (médium)** 16-25 mm | ≈ 700-750 kg/m³ (estimation usuelle) | ≈ 22,6 €/m² en 18 mm prédécoupé (Leroy Merlin, 160 × 80 cm à 28,90 €) ; Hornbach CH : 33,6 CHF/m² en 19 mm, plaque 2800 × 2070 | homogène, sans vides, épaisseur constante, bien amorti, se fraise bien, se peint bien | lourd (≈ 14 kg/m² en 19 mm), chants friables, craint l'eau, poussière toxique (aspiration et masque FFP2/FFP3), vis directes déconseillées | **référence** pour toutes les enceintes |
| **MDF hydrofuge** | idem | légèrement plus cher | stabilité à l'humidité | — | caves, home-cinéma en sous-sol |
| **HDF** 3-8 mm | ≈ 850-1000 kg/m³ | faible | très dense | trop fin pour des parois | fonds de guides, gabarits, contre-couche |
| **Contreplaqué bouleau** (type Baltic/Finnish birch, 15-18 mm) | ≈ 650-700 kg/m³ | ≈ 40-55 €/m² (feuillus 18 mm à 37,8-43,6 €/m² chez Bricodépôt et Castorama ; bouleau Hornbach CH 51-54 CHF/m²) | plus rigide et léger, tient les vis, chants décoratifs | plus cher, moins amorti, vides possibles (qualité B/BB) | caissons transportables, enceintes à chants apparents, PA |
| **Contreplaqué peuplier / pin** | 450-550 kg/m³ | ≈ 25-35 €/m² (estimation) | léger, bon marché | souple, voilé | à éviter pour des parois d'enceinte |
| **Aggloméré** | 600-700 kg/m³ | le moins cher | — | fragile, tient mal les vis, se délite (ESP le déconseille) | à éviter |
| **Impression 3D** (PLA+, PETG, PETG-CF, ASA) | — | quelques euros par pièce | guides d'ondes, adaptateurs, anneaux, grilles, petits coffrets satellites | PLA sensible à la chaleur et aux UV, gauchissement du PETG, parois à remplir ou à doubler | **pièces** (guides d'ondes, évents évasés, supports), pas de gros coffrets |
| **Béton, résine, alu, sandwich** | — | variable | inertie, rigidité | lourd, outillage spécifique | hors périmètre d'un premier projet |

Sources : forums diyAudio et Audioholics (MDF contre bouleau, avis de praticiens) ; article Headphonesty 2026 rapportant que renforts, amortissement, épaisseur et fixation des HP pèsent plus que le matériau lui-même ; ESP ; Audiofanzine (MDF 18-19 mm adapté, chants friables) ; prix Leroy Merlin, Castorama, Bricodépôt, Hornbach CH. Le prix détaillé par fournisseur relève de R8.

### 3.2 Épaisseurs recommandées (consensus de praticiens, estimation)

| Enceinte | Parois | Baffle avant | Remarques |
|---|---|---|---|
| Satellite / Atmos / surround (≤ 8 L) | 12-16 mm MDF | 16-19 mm | un renfort suffit souvent |
| Bibliothèque / centrale (10-35 L) | 18-19 mm | 19-25 mm, voire double épaisseur | 1-2 renforts « fenêtre » |
| Colonne (40-100 L) | 18-22 mm | 25-38 mm (doublage) | renforts tous les 15-25 cm, en quinconce |
| Caisson (40-400 L) | 22-25 mm | 25-38 mm (doublage du baffle, qui reçoit 6-15 kg de HP) | renforts « fenêtre » ou en treillis ; pression interne élevée |

ESP recommande un **baffle double épaisseur fait de deux matériaux différents** (contreplaqué dehors, MDF dedans) collés avec une colle un peu souple, et des renforts **décentrés** pour que les sous-panneaux n'aient pas la même résonance.

### 3.3 Renforts (bracing) et amortissement de panneaux

- **Types** : tasseaux de bois dur collés sur chant (exemple ESP : 50 × 25 mm), renforts « fenêtre » (panneau ajouré qui relie les quatre parois), entretoises (dowels) reliant deux parois opposées, treillis pour les caissons.
- **Règles** : décentrer les renforts ; relier les panneaux opposés ; ne pas créer de sous-volumes fermés ; compter le volume des renforts dans le calcul. ESP donne une tolérance d'environ ±200 mL sur 15 L.
- **Amortissement de panneau à couche contrainte (CLD)** : deux panneaux collés par une fine couche viscoélastique. Les mesures à l'accéléromètre publiées par Audioholics (« Lowering mechanical noise floor ») montrent que le CLD amortit mieux qu'un revêtement extensionnel (bitume collé), et qu'une couche d'adhésif **fine** donne plus d'amortissement qu'une épaisse. Un retour de forum signale qu'une couche épaisse de Green Glue désolidarise les deux peaux et fait perdre de la rigidité. Les panneaux bitumineux (type plaques de voiture) sont faciles à poser, à condition d'être bien collés.

### 3.4 Assemblage, collage, étanchéité

- **Découpe** : scie sur table ou plongeante sur rail ; découpe en magasin possible (le coût au m² peut dépasser celui du prédécoupé, d'après un avis client Leroy Merlin). Fraiseuse + **compas de fraisage** pour les découpes de HP et les feuillures (encastrement à fleur).
- **Joints** : bout à bout collé-vissé, ou feuillures/rainures pour faciliter l'équerrage ; onglets à 45° si placage ou bois apparent.
- **Colle** : colle vinylique (PVA) D2/D3 sur toutes les jonctions. Mastic ou silicone dans les angles intérieurs pour l'étanchéité. Joint mousse sous les HP (Audiophonics).
- **Fixation des HP** : **inserts filetés** ou écrous à griffes (tee-nuts) plutôt que des vis à bois dans le MDF (ESP) ; vis à bois tolérées pour les petits HP, avec avant-trou.
- **Étanchéité** : tester un clos (presser doucement le cône : il doit revenir lentement) ; une fuite crée des sifflements et change l'accord.
- **Bornier** et passe-câbles étanches. Prévoir l'accès au filtre (trappe ou passage par le trou du boomer).
- **Diffraction** : chanfreiner ou arrondir les arêtes du baffle (rayon ≥ 15-20 mm), décentrer le tweeter, encastrer les HP à fleur ; éviter un HP au fond d'une cavité (diyAudio).

### 3.5 Baffle step : ce qui surprend tout débutant

Quand la longueur d'onde devient grande devant la largeur du baffle, l'enceinte passe d'un rayonnement en demi-espace à un rayonnement en espace entier : jusqu'à 6 dB de moins en dessous de **f3 ≈ 115 / largeur du baffle (m)** (formule de J. Murphy reprise par ESP). Exemple : 383 Hz pour un baffle de 30 cm. En pratique, on compense de 3 à 6 dB dans le filtre, selon la proximité des murs (Megann). Cette compensation **coûte de la sensibilité**, qui finit à peu près à la sensibilité du boomer moins 5 dB, et des composants de filtre (R3). Les courbes des fabricants sont mesurées sur grand baffle et ne montrent pas ce phénomène.

### 3.6 Finitions

| Finition | Coût matière (estimation) | Temps | Rendu | Remarques |
|---|---|---|---|---|
| Peinture acrylique ou glycéro au rouleau | faible (10-30 € par paire) | moyen | correct, mat ou satin | sur le MDF : fond dur/bouche-pores dilué, surtout sur les chants ; ponçage entre couches |
| Laque au pistolet (2K, polyuréthane) | moyen | élevé | brillant possible | cabine sans poussière, protection respiratoire ; rendu amateur souvent en deçà du pro (forum) |
| Peinture texturée (type Warnex, PA) | faible-moyen | faible | « sono », très résistante | masque les défauts, adaptée aux caissons |
| Vinyle adhésif (covering) | faible-moyen | faible | bon si support parfait | arêtes arrondies indispensables ; peu de retours documentés |
| Placage bois naturel (feuilles ou thermocollant) | moyen-élevé | élevé | haut de gamme | contre-placage des faces opposées pour éviter le tuilage ; vernis de protection |
| Contreplaqué bouleau apparent, huilé ou vernis | inclus dans le panneau | faible | « scandinave » | chants apparents, joints en onglet ou finger-joints |
| Tissu acoustique / grilles | 10-30 € par m² (estimation) | moyen | discret | cadre en MDF 6-10 mm + aimants ou clips ; arrondir le cadre derrière le tweeter |

Sources : generation-nt (forum finition), Audiofanzine, Son-Vidéo (placages), Audiophonics (catalogue de placages et tissus). Le coût et le temps sont des estimations de l'auteur.

---

## 4. Amortissement interne et isolation

| Matériau | Usage | Remarques |
|---|---|---|
| **Ouate polyester** (Dacron, laine polyester) | clos : rempli à 50-100 % ; reflex : parois tapissées seulement | propre, sans danger ; augmente le volume apparent de 10-20 % (effet isotherme, chiffre usuel, **estimation**) ; Audiophonics vend des sachets de 125 g pour environ 20 L |
| **Laine de verre / roche** | clos | très efficace, mais fibres irritantes ; ESP la déconseille dans les reflex (fibres éjectées par l'évent) ; à ensacher |
| **Laine de mouton / feutre** | parois | bon amortissement du médium ; feutre adhésif 400 × 500 mm disponible |
| **Mousse acoustique** | derrière les HP, parois | ESP signale qu'elle se dégrade avec le temps |
| **Bitume / plaques lourdes** | panneaux (amortissement extensionnel) | à coller parfaitement ; moins efficace que le CLD |
| **Découplage** | pieds, pointes, plots élastomère | utile surtout pour les caissons posés sur parquet et les enceintes sur meuble TV ; pour les Atmos au plafond : plots ou rondelles anti-vibration et étanchéité de la back-box |

Règle générale : le reflex se garnit modérément (on n'obstrue pas l'évent) ; le clos peut être rempli davantage (Audiophonics). Isolation vis-à-vis des voisins : hors périmètre enceinte (traitement de la pièce), mais un caisson clos découplé réduit la transmission solidienne.

---

## 5. Logiciels de conception et de mesure

### 5.1 Logiciels

| Logiciel | Coût | Plateforme | Rôle | Commentaire |
|---|---|---|---|---|
| **WinISD** (Linearteam, 0.7.0.950) | gratuit | Windows | simulation des charges (clos, reflex, radiateur passif, passe-bande), excursion, vitesse d'air dans l'évent | simple ; modèle à pertes uniques, qui sous-estime parfois la vitesse d'évent par rapport à Hornresp |
| **VituixCAD 3.0** (K. Saunisto) | gratuit pour un usage privé (licence payante pour un usage commercial) | Windows (Wine ou VM ailleurs) | filtres passifs et actifs (IIR/FIR), coffrets, diffraction, fusion de mesures, directivité, spinorama CTA-2034 | **outil de référence** pour concevoir un filtre à partir de mesures ; courbe d'apprentissage élevée |
| **Boxsim 2.x** (Visaton) | gratuit | Windows | système complet (jusqu'à 8 HP, 6 sorties d'ampli), diffraction | base Visaton intégrée et bibliothèque de projets (boxsim-db) ; v2.1 surtout en allemand |
| **Hornresp** (D. McBean) | gratuit | Windows | pavillons, tapped horns, lignes de transmission, passe-bande | standard des caissons « exotiques » |
| **Feuilles MathCad M. J. King** | payant (≈ 25 $, ancien tarif) + MathCad | — | lignes de transmission / quart d'onde | réservé aux projets TL |
| **REW 5.31.3** (Room EQ Wizard) | gratuit (option Pro payante pour la mesure multi-entrées) | Windows, macOS, Linux | mesure des HP, des enceintes, de la pièce, égalisation, alignement du caisson | compatible UMIK-1/2, EMM-6 ; export vers VituixCAD |
| **ARTA / LIMP** | gratuit en mode limité, licence payante | Windows | mesure acoustique et d'impédance | alternative à REW et DATS |
| **DATS V3** (logiciel fourni) | avec le matériel | Windows | impédance, T/S, valeurs L/C/R | — |
| BassBox Pro, WinSpeakerz | payants | Windows/macOS | équivalents commerciaux | pas indispensables |

### 5.2 Matériel de mesure (prix France, 4 déc. 2026)

| Matériel | Prix TTC | Usage |
|---|---|---|
| miniDSP **UMIK-1** (USB, capsule 6 mm, fichier de calibration par numéro de série) | **109,00 €** (Audiophonics) | mesure acoustique, REW ; suffisant pour un DIY |
| miniDSP **UMIK-2** (capsule ½", 32 bits / 192 kHz, fichiers 0° et 90°) | **265,00 €** (Audiophonics) ; ≈ 231 € (Soundimports, TVA à vérifier) | bruit de fond plus bas ; utile aussi avec Dirac Live |
| Dayton **EMM-6** + interface audio (type Focusrite 2i2) | ≈ 50 € + 150-200 € (**estimation**) | mesure en double canal (référence de phase, plus précise pour les filtres) |
| Dayton **DATS V3** | **159,90 €** (Audiophonics) | impédance, T/S réels, vérification de l'accord d'évent, mesure L/C/R |
| Pied de micro, câbles, ampli de test | 20-60 € (**estimation**) | — |

### 5.3 Méthode de mesure en environnement domestique

1. **Impédance et T/S** de chaque HP (DATS ou LIMP) après rodage : les valeurs réelles s'écartent souvent de la fiche.
2. **Mesure quasi-anéchoïque fenêtrée** (gating) : enceinte surélevée, loin des murs, micro à environ 1 m. On garde 3-5 ms avant la première réflexion, ce qui donne une réponse valable au-dessus d'environ 200-300 Hz.
3. **Mesure en champ proche** (micro à quelques mm du cône et de l'évent) pour le grave, puis **raccordement** (merge) entre 150 et 300 Hz dans REW ou VituixCAD. Une correction de diffraction améliore le résultat (Vanderkooy, AES 2024).
4. **Mesures hors axe** (0-90° par pas de 10-15°, horizontal et vertical) pour la directivité, importées dans VituixCAD.
5. Mesures avec **référence de phase commune** (même position de micro pour tous les HP), indispensables pour concevoir un filtre crédible.
6. Mesure **en pièce** au point d'écoute (moyenne de plusieurs positions) pour le caisson et l'égalisation, et la coupure caisson/enceintes. Pour le multicanal avec AVR, la calibration automatique de l'AVR (Audyssey, Dirac, etc.) prend le relais (voir R3).

---

## 6. Ordres de grandeur de volumes et de surfaces de panneaux (pour le chiffrage)

Hypothèses de calcul (auteur) : volume brut intérieur = volume net + 15 % (HP, renforts, évent, filtre) ; proportions non cubiques (sauf caisson clos) ; épaisseurs indiquées ; surface = somme des six faces extérieures. La colonne « + renforts » ajoute 20 % pour renforts, doublage de baffle et chutes de calepinage. Le taux de chute réel sur une plaque dépend de la découpe ; compter **20-30 % de perte supplémentaire** sur une grande plaque (estimation).

| Type d'enceinte | Volume net | Épaisseur | Dimensions extérieures indicatives H × L × P (mm) | Surface 6 faces | Surface avec renforts |
|---|---|---|---|---|---|
| Satellite / surround 10 cm, clos | 5 L | 16 mm | 277 × 185 × 185 | 0,27 m² | **≈ 0,33 m²** |
| Module Atmos on-wall / top | 5 L | 16 mm | 296 × 208 × 155 | 0,28 m² | **≈ 0,34 m²** |
| Back-box plafond (coaxial 16,5-20 cm) | 8-15 L | 12-16 mm | ≈ 300 × 300 × 110-150 | ≈ 0,35-0,45 m² | **≈ 0,4-0,55 m²** (estimation) |
| Bibliothèque 2 voies 16,5 cm, clos | 18 L | 19 mm | 391 × 259 × 303 | 0,60 m² | **≈ 0,72 m²** |
| Bibliothèque 2 voies 16,5 cm, reflex | 25 L | 19 mm | 432 × 284 × 334 | 0,72 m² | **≈ 0,87 m²** |
| Centrale WTW 2 × 13 cm | 20 L | 19 mm | 181 × 546 × 355 | 0,71 m² | **≈ 0,86 m²** |
| Centrale 3 voies 2 × 16,5 cm | 35 L | 19 mm | 215 × 677 × 393 | 0,99 m² | **≈ 1,19 m²** |
| Colonne 2,5 voies 2 × 16,5 cm | 50 L | 19 mm | 1002 × 252 × 316 | 1,30 m² | **≈ 1,56 m²** |
| Colonne 3 voies 2 × 20 cm | 90 L | 22 mm | 1128 × 315 × 396 | 1,85 m² | **≈ 2,23 m²** |
| Caisson 25 cm clos | 35 L | 22 mm | 387 cube | 0,90 m² | **≈ 1,08 m²** |
| Caisson 30 cm clos | 60 L | 25 mm | 460 cube | 1,27 m² | **≈ 1,52 m²** |
| Caisson 30 cm reflex | 120 L | 25 mm | 615 × 521 × 568 | 1,93 m² | **≈ 2,32 m²** |
| Caisson 38 cm reflex | 200 L | 25 mm | 720 × 609 × 664 | 2,64 m² | **≈ 3,17 m²** |
| Caisson 46 cm reflex | 330 L | 25 mm | 842 × 710 × 776 | 3,60 m² | **≈ 4,33 m²** |

**Exemples de totaux par configuration** (surface avec renforts, avant chutes ; estimation) :

| Configuration | Composition | Surface totale | Plaques 2800 × 2070 (5,8 m², ≈ 4,3 m² utiles) |
|---|---|---|---|
| 5.1 compact | 4 satellites 5 L + centrale WTW + caisson 30 cm clos | 1,32 + 0,86 + 1,52 ≈ **3,7 m²** | ≈ 1 plaque |
| 5.1 « bibliothèques » | 4 bibliothèques clos + centrale WTW + caisson 30 cm clos | 2,88 + 0,86 + 1,52 ≈ **5,3 m²** | ≈ 1,3 plaque |
| 5.1.2 | idem + 2 modules Atmos | ≈ **5,9 m²** | ≈ 1,4 plaque |
| 7.1.4 colonnes | 2 colonnes 2,5 V + centrale WTW + 4 bibliothèques + 4 Atmos + 1 caisson clos | 3,12 + 0,86 + 2,88 + 1,36 + 1,52 ≈ **9,7 m²** | ≈ 2,3 plaques |
| 7.2.4 colonnes | idem + 2e caisson 30 cm clos | ≈ **11,3 m²** | ≈ 2,6 plaques |
| 7.2.4 avec caissons reflex 38 cm | idem, caissons 200 L | ≈ **14,5 m²** | ≈ 3,4 plaques |

Poids indicatif du MDF 19 mm ≈ 14 kg/m² (22 mm ≈ 16 kg/m² ; 25 mm ≈ 18 kg/m²) : un caisson 30 cm clos pèse environ 27 kg de bois avant HP, un caisson 38 cm reflex plus de 55 kg (**estimation** sur une densité de 730 kg/m³).

Consommables mécaniques par enceinte (**estimation**, prix détaillés en R8) : colle PVA (≈ 0,1-0,3 L), inserts ou tee-nuts (4-8 par HP), joint mousse, mastic, bornier, ouate (≈ 6 g/L en clos, d'après le ratio Audiophonics 125 g pour 20 L), papier abrasif, finition.

---

## 7. Difficultés réelles et erreurs fréquentes d'un premier projet

| # | Erreur | Conséquence | Parade |
|---|---|---|---|
| 1 | Filtre conçu « sur formules » sans mesure du HP dans son coffret | médium creux ou aigu agressif ; raccordement raté | mesurer (UMIK + REW ou DATS), concevoir dans VituixCAD, ou construire un **kit éprouvé** (R6) à l'identique |
| 2 | Oubli de la compensation de **baffle step** | grave et bas-médium maigres | la prévoir (3-6 dB) ; accepter la perte de sensibilité |
| 3 | Confiance dans les courbes constructeur (baffle infini, lissage) | mauvaise prévision | mesures propres ou mesures de tiers (Zaph, HifiCompass, Erin…) |
| 4 | Volume net mal calculé (HP, évent, renforts, filtre oubliés) | accord décalé, Qtc trop élevé | compter chaque élément ; tolérance d'environ ±200 mL sur 15 L |
| 5 | Fuites d'air, panneaux mal collés | sifflements, accord faux | colle sur toutes les faces, mastic, test d'étanchéité |
| 6 | Évent trop petit (vitesse > 17-20 m/s), non évasé, ou dirigé vers un mur proche | bruit de souffle, compression | WinISD (onglet vitesse), évent évasé, radiateur passif |
| 7 | Caisson reflex sans filtre subsonique | sur-excursion sous Fb, HP endommagé | passe-haut à 15-20 Hz (DSP ou plaque d'ampli) |
| 8 | Renforts symétriques ou absents, panneaux minces | résonances audibles (test du « knock ») | renforts décentrés, doublage du baffle |
| 9 | HP centrés, arêtes vives, HP en retrait du baffle | diffraction, ondulations de ±2-3 dB | tweeter décentré, chanfreins ou rayons, encastrement à fleur |
| 10 | Tweeters ou centrale différents des frontales | rupture de timbre en panoramique | même tweeter et même famille de grave-médium sur tous les canaux (R1) |
| 11 | Centrale WTW couchée, coupure haute (> 2,5 kHz) | lobes horizontaux, voix qui changent selon la place | coupure basse, 3 voies vertical ou coaxial |
| 12 | Ambition excessive (3 voies, ligne de transmission, pavillon) au premier essai | abandon, coût | 2 voies clos, ou kit, d'abord ; un seul design décliné sur plusieurs canaux |
| 13 | Vis à bois dans le MDF pour les HP lourds | arrachement au démontage | inserts / tee-nuts |
| 14 | Finition sous-estimée | 30-50 % du temps total ; aspect « DIY » | finition simple (peinture texturée, vinyle) ou budget temps réaliste |
| 15 | Poussière de MDF | santé | aspiration à la source, masque FFP2/FFP3 |

Sources : diyAudio (fils « first build common mistakes », retours de débutants), Audiophonics (guide DIY), ESP, Audiofanzine.

**Temps de travail indicatif** (**estimation** de l'auteur, praticien outillé) : 6-12 h par paire de bibliothèques (découpe, collage, ponçage, câblage) hors finition ; 4-15 h de finition selon le type ; 8-20 h de mesures et de mise au point du filtre pour un design original (0-2 h pour un kit éprouvé) ; 6-10 h par caisson.

---

## 8. Compromis structurants (sans orientation)

- **Bass management à 80 Hz** (AVR, DSP) : les satellites, centrale, surround et Atmos peuvent être de petits clos ; l'essentiel du volume, du bois et du coût du grave passe dans le ou les caissons. Pour un **usage PC** en champ proche (branche A), des enceintes encore plus petites (3-6 L, 10-13 cm) suffisent, avec une coupure à 80-120 Hz.
- **Un seul design décliné** (même HP et même tweeter pour frontales, centrale et surround) limite les études (un filtre ou un DSP à concevoir) et assure l'homogénéité de timbre ; seule la centrale demande éventuellement une variante.
- **Clos ou reflex** : le clos est plus simple, plus tolérant, plus petit pour les canaux filtrés, et s'accorde au gain de pièce pour le caisson. Le reflex donne plus de niveau à 20-30 Hz au prix du volume et du bruit d'évent.
- **Filtre passif contre DSP** (R3) : avec un DSP, le filtre se règle à la mesure sans racheter de composants. Les contraintes mécaniques restent les mêmes ; seul l'emplacement des électroniques change (plaque arrière, ventilation).

---

## Hypothèses et incertitudes

- Les seuils Qts/EBP sont indicatifs ; les sources diffèrent (Qts < 0,3 ou < 0,4 pour le reflex, par exemple).
- Les volumes calculés (SB17NRX2C35-8, UM12-22) reposent sur les fiches constructeur ; les T/S réels après rodage peuvent s'écarter de ±10-20 %. Les recommandations publiées pour le UM12-22 en clos sont contradictoires (1,5 à 3 pi³).
- Les surfaces de panneaux sont des calculs géométriques de l'auteur (proportions choisies, +15 % de volume brut, +20 % pour renforts et doublage) ; elles n'incluent pas les chutes de calepinage (+20-30 %).
- Les densités du MDF et du contreplaqué sont des valeurs usuelles, pas des fiches produit ; poids **estimés**.
- Prix des panneaux : relevé Leroy Merlin daté de 2025 (MDF 18 mm à 22,58 €/m²) ; prix suisses en CHF ; le prix du bouleau en France est une **fourchette estimée** (40-55 €/m²). À confirmer en R8.
- Effet isotherme de l'ouate (+10-20 % de volume apparent) : chiffre usuel non vérifié par une source primaire dans cette recherche.
- Temps de travail et coûts de finition : **estimations** de l'auteur.
- Plusieurs points (MDF contre bouleau, AMT contre dôme, CLD Green Glue) reposent sur des **forums de praticiens** (diyAudio, Audioholics, AVNirvana) et non sur des études contrôlées.
- La mesure sous-sol/salon reste approximative sous 200-300 Hz sans champ proche ; la qualité du résultat dépend autant de la méthode que du micro.

---

## Sources (consultées le 4 décembre 2026)

**Paramètres et charges**
- Wikipedia, Thiele/Small parameters — https://www.wikipedia.org/wiki/Thiele/Small
- Eminence, Understanding Loudspeaker Data — https://www.eminence.com/support/understanding-loudspeaker-data/
- the12volt, Thiele-Small parameters (EBP) — https://www.the12volt.com/caraudio/thiele-small-parameters.asp
- SB Acoustics SB17NRX2C35-8, fiche technique (via Lautsprechershop) — https://www.Lautsprechershop.de/pdf/sbacoustics/sbacoustics_sb17nrx2c35_8.pdf
- Soundimports, SB17NRX2C35-8 (≈ 75,95 €) — https://www.soundimports.eu/en/sb-acoustics-sb17nrx2c35-8.html
- Dayton Audio UM12-22, fiche technique PDF — https://www.daytonaudio.com/images/resources/295-512--dayton-audio-um12-22-specifications.pdf
- Dayton Audio UM12-22, page produit (vue via la recherche ; 2 pi³ reflex, F3 25 Hz) — https://daytonaudio.com/product/1118/um12-22-12-ultimax-dvc-subwoofer-2-ohm-per-coil
- diyAudio, UM12-22 sealed calcs — https://www.diyaudio.com/community/threads/dayton-um12-22-in-their-recommended-2-cu-ft-sealed-enclosure-calcs-off.318120/
- Parts Express, What is a passive radiator — https://www.parts-express.com/what-is-a-passive-radiator
- AE Speakers, Passive radiator FAQ — https://aespeakers.com/PRFAQ.php
- subwoofer-builder.com, WinISD / Passive radiators — https://www.subwoofer-builder.com/WinISD.htm ; https://subwoofer-builder.com/passive.htm
- Omni Calculator, port length — https://omnicalculator.com/other/port-length
- oocities, Loudspeaker enclosure ports — https://www.oocities.org/f4ier/vents.htm
- SVS, What is subwoofer room gain — https://www.svsound.com/blogs/subwoofer-setup-and-tuning/what-is-subwoofer-room-gain
- SVS, Sealed vs ported — https://www.svsound.com/blogs/subwoofer-setup-and-tuning/75367747-sealed-vs-ported
- Sound & Vision, Test SVS PC-13 Ultra p.4 (évents ouverts/fermés, CEA-2010) — https://soundandvision.com/node/107097
- Sound & Vision, CEA-2010 primer — https://www.soundandvision.com/content/primer-cea-2010
- ESP, Linkwitz transform — https://sound-au.com/linkwitz-transform.htm
- MTX, subwoofer box calculator — https://www.mtx.com/library-subwoofer-box-calculator
- t-linespeakers.org, Martin J. King for dummies — https://t-linespeakers.org/design/MJK-for-dummies/index.html
- diyAudio, Hornresp — https://www.diyaudio.com/community/threads/hornresp.119854/

**Coffrets, matériaux, finitions**
- ESP (R. Elliott), Loudspeaker enclosure design — https://sound-au.com/articles/enclosures.htm
- ESP, Baffle step — https://www.sound-au.com/bafflestep.htm
- A. Megann, Baffle step compensation — https://t-linespeakers.org/tech/bafflestep/bstepcompo.html
- Headphonesty (2026), matériaux de coffret — https://www.headphonesty.com/2026/07/engineers-build-six-figure-speakers-cheap-material/
- diyAudio, Ply vs MDF — https://www.diyaudio.com/community/threads/ply-vs-mdf.337740/post-5787240
- Audioholics forum, MDF or Baltic Birch — https://forums.audioholics.com/forums/goto/post?id=1083344
- Audioholics, Lowering mechanical noise floor pt 2 (CLD, vu via la recherche) — https://www.audioholics.com/education/loudspeaker-basics/lowering-mechanical-noise-floor-in-speakers-pt-2
- USPTO 5949033, Constrained layer damped loudspeaker enclosure — https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5949033
- Audiofanzine, Quel bois pour des enceintes — https://fr.audiofanzine.com/enceinte-sono-divers/forums/t.239909,quel-bois-pr-des-enceintes-de-700w.html
- Audiofanzine, Rénovation enceintes — https://fr.audiofanzine.com/construction-d-enceintes/forums/t.647309,renovation-enceintes-existantes,p.3.html
- Leroy Merlin, MDF 18 mm prédécoupé 160 × 80 — https://www.leroymerlin.fr/produits/predecoupe-medium-mdf-naturel-ep-18-mm-l-160-x-l-80-cm-70781844.html
- Hornbach CH, MDF 2800 × 2070 × 19 — https://www.hornbach.ch/fr/conf/plaque-mdf-2800x2070x19-mm/5814811/
- Hornbach CH, contreplaqué bouleau 1500 × 3000 × 18 — https://www.hornbach.ch/fr/conf/panneau-de-contreplaque-bouleau-s-bb-1500x3000x18-mm/5814787/
- Castorama, contreplaqué feuillus 18 mm — https://www.castorama.fr/panneau-contreplaque-de-feuillus-244-x-122-cm-ep-18-mm/3663602840565_CAFR.prd
- Bricodépôt, contreplaqué 18 mm — https://www.bricodepot.fr/p/3663602840565/panneau-contreplaque-l-244-x-l-122-cm-x-ep-18-mm
- generation-nt, finition enceintes DIY — https://www.generation-nt.com/reponses/finition-enceintes-diy-entraide-3218301.html
- Son-Vidéo, reconnaître les placages — https://www.son-video.com/guide/reconnaitre-les-placages-bois-pour-enceintes
- Audiophonics, kits enceintes, évents, joints, placage — https://www.audiophonics.fr/fr/kits-enceintes-diy-events-joints-placage-c-95.html
- diyAudio, guides d'ondes imprimés 3D — https://www.diyaudio.com/forums/multi-way/312414-3d-printed-3-unity-waveguide-home-audio-speaker.html

**Haut-parleurs, canaux**
- Audioholics, Vertical vs horizontal center (vu via la recherche) — https://www.audioholics.com/vertical-vs-horizontal-speaker-designs ; https://audioholics.com/center-channel-speaker
- AVNirvana, What is the best tweeter — https://www.avnirvana.com/threads/what-is-the-best-tweeter.3932/
- diyAudio, off-axis response of AMT — https://www.diyaudio.com/community/threads/off-axis-response-of-amt-ribbon.295677
- Acoustic Frontiers, driver diameters / off-axis — https://acousticfrontiers.com/blogs/articles/speaker-off-axis-correct-driver-diameters-for-great-off-axis-response
- Audioholics forum, back box for 8" Atmos — https://forums.audioholics.com/forums/threads/back-box-for-8-inch-atmos-speakers.126061/
- diyAudio, BIB ceiling speakers — https://www.diyaudio.com/community/threads/bib-ceiling-speakers.392850/
- GreenBuildingAdvisor, in-ceiling speakers in insulated ceiling — https://greenbuildingadvisor.com/question/in-ceiling-speakers-in-insulated-ceiling

**Logiciels et mesure**
- Kimmo Saunisto, VituixCAD — https://kimmosaunisto.net/Software/Software.html
- ePanorama, VituixCAD (licence) — https://www.epanorama.net/blog/2024/11/15/vituixcad/
- REW, Room EQ Wizard — https://www.roomeqwizard.com/
- Softpedia, WinISD 0.7.0.950 — https://www.softpedia.com/get/Multimedia/Audio/Other-AUDIO-Tools/WinISD.shtml
- diyAudio, Boxsim full system design (Visaton, gratuit) — https://www.diyaudio.com/community/threads/boxsim-full-system-design-from-visaton-free.267787/
- diyAudio, Boxsim v2.0 — https://www.diyaudio.com/community/threads/boxsim-v-2-0-launched.331446/
- Audiophonics, UMIK-1 (109,00 €) — https://www.audiophonics.fr/fr/micros-de-mesure/minidsp-umik-1-micro-de-mesure-usb-omnidirectionnel-a-faible-bruit-p-8269.html
- Audiophonics, UMIK-2 (265,00 €) — https://www.audiophonics.fr/fr/micros-de-mesure/minidsp-umik-2-microphone-de-mesure-omnidirectionnel-faible-bruit-usb-xmos-asio-32bit-192khz-p-14846.html
- Soundimports, UMIK-2 — https://www.soundimports.eu/en/minidsp-umik-2.html
- Audiophonics, DATS V3 (159,90 €) — https://www.audiophonics.fr/fr/micros-de-mesure/dayton-audio-dats-v3-testeur-de-haut-parleur-p-14039.html
- miniDSP, fichiers de calibration UMIK — https://support.minidsp.com/support/solutions/articles/47000681537-where-is-my-umik-1-2-calibration-file-
- Sound & Vision, Speaker Measurements 101 — https://www.soundandvision.com/node/111468
- AES e-library, Vanderkooy (correction champ proche) — https://aes2.org/publications/elibrary-page/?id=22501
- diyAudio, measuring response close / quasi-anechoic — https://www.diyaudio.com/forums/multi-way/353347-measuring-response-close-close-anechoic-5.html

**Retours de débutants**
- diyAudio, First build common mistakes — https://www.diyaudio.com/community/threads/first-build-common-mistakes.136156/
- diyAudio, How not to build a 2-way TL — https://www.diyaudio.com/community/threads/how-not-to-build-a-2-way-transmission-line-loudspeaker.418820
- Audiophonics, Concevoir une enceinte DIY : le guide complet — https://www.audiophonics.fr/fr/blog-diy-audio/97-concevoir-une-enceinte-diy-le-guide-complet-pour-un-son-hifi.html
- Audiofanzine, Première enceinte — https://fr.audiofanzine.com/construction-d-enceintes/forums/t.517052,premiere-enceinte-je-me-lance-besoin-d-aide.html
- HCFR, enceinte DIY H218 (plan et ébénisterie) — https://www.homecinema-fr.com/realisation-hcfr-diy-enceinte-hcfr-h218-video-presentation-ebenisterie-plan/

---

## Sources bloquées ou non obtenues

- **audioholics.com** (articles « Detailed look at proper loudspeaker cabinet bracing », centrales) : HTTP 403 en accès direct ; seuls les extraits de recherche ont été exploités. Accès manuel souhaitable pour les chiffres de bracing.
- **data-bass.com** : non trouvé dans les résultats ; les mesures comparatives clos/reflex de caissons DIY et du commerce sont à consulter manuellement.
- **Visaton (page Boxsim officielle)** : URL testée en 404 ; licence et version confirmées seulement par des forums.
- **Page produit Dayton UM12-22** : 404 en accès direct (la fiche PDF a été lue).
- **ESP, articles « fill » et « bracing »** : URL testées en 404 ; l'article « enclosures » a été lu.
- **Linearteam (site officiel WinISD)** : non trouvé ; version prise sur Softpedia.
