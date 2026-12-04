# Système d'enceintes home-cinéma DIY, du 5.1 au 7.2.4 : rapport final de faisabilité

*Rapport final de l'étude de faisabilité. Rédigé le 4 décembre 2026 par un expert indépendant. Prix en euros TTC, marché France/UE, relevés en novembre-décembre 2026. Toute valeur non relevée porte la mention **estimation**. Les références entre crochets renvoient aux rapports de l'étude ; leur index figure en annexe B : par exemple [R3 §4] pour le rapport R3, section 4. Les montants viennent du modèle de coûts S1 v2 et de son fichier `S1v2-modele-couts.csv` ; S1 v1 est caduc. Conformément au cadrage (règle 4), **le rapport ne recommande aucune des trois orientations** : il en expose les compromis.*

Les trois orientations comparées :

1. **Kit PC** : un 5.1 ou un 7.1 de bureau, actif, écouté en champ proche (branche A).
2. **Préamplifié** : enceintes actives de salon, alimentées par un décodeur du commerce (branche A).
3. **Kit passif + AVR** : enceintes passives DIY branchées sur un amplificateur audio-vidéo du commerce (branche B).

---

## 0. Synthèse

**Faisabilité.** Les trois orientations sont faisables par un amateur outillé, mais elles n'exigent ni le même travail ni les mêmes compétences.

- **Ce que le DIY ne peut pas fournir.** Le décodage Dolby Atmos et DTS:X demande des licences : aucune électronique DIY ne le fait. Dès qu'il faut décoder un flux de film, il faut un AVR ou un processeur du commerce, neuf ou d'occasion [R3 §5 ; R4 §2.6].
- **Ce que le DIY fait bien** : les coffrets, les filtres passifs, l'assemblage de modules d'amplification, et la mesure.
- **Ce qui ne rapporte rien** : concevoir et faire fabriquer ses propres circuits imprimés. Une carte TPA3255 faite maison revient à 28-36 € par lot de 10 (**estimation**, hors 40-150 h de conception), autant qu'une carte finie à 24-42 € [R4 §1.4].

**Coûts** (base : bibliothèques en conception propre, niveau salon, hauteurs en applique, kit de mesure complet à 318,90 €, sauf l'A-PC : UMIK-1 seul à 109 €) [S1v2 §3] :

| Configuration | Kit B seul | B + AVR neuf | B + AVR occasion | Branche A (préamplifié) | A-PC (bureau) |
|---|---|---|---|---|---|
| 5.1 éco / méd. / amb. | 1 636 / 2 862 / 5 884 € | 2 135 / 3 511 / 7 933 € | 1 843 / 3 289 / 6 919 € | 2 168 / 4 298 / 9 287 € | 570 / 1 002 / 2 630 € |
| 7.2.4 éco / méd. / amb. | 2 679 / 4 893 / 10 355 € | 4 327 / 7 091 / 14 055 € | 3 379 / 5 702 / 12 065 € | 3 723 / 6 709 / 15 544 € | — (pas d'Atmos) |

**Trois paramètres dominent le coût** [S1v2 §5] :

1. le **nombre de canaux**, et avec lui la classe d'AVR. Passer de 5.1 à 7.2.4 double à peu près le total en éco et en médian (+102-103 %), +77 % en ambitieux ;
2. la **gamme de haut-parleurs** des satellites : +47 à +54 % si on la monte en ambitieux ;
3. le **niveau d'écoute visé** : passer au niveau de référence coûte +14 à +74 % en médian, et jusqu'à +120 % en 5.1 éco.

La finition (placage : +8 %), le mode de pose des hauteurs, le sourcing hors UE et la stratégie mixte de gammes (D8) pèsent chacun moins de 10 %.

**DIY ou commerce, à format égal** (enceintes et caissons seuls, §5). En gamme médiane, le DIY se situe entre −18 et +11 % du commerce en bibliothèques et entre −28 et −8 % en colonnes en conception propre ; en conception publiée, entre −3 et +29 % et entre −20 et +1 %. En gamme économique, il est **toujours plus cher** que Polk XT (+33 à +94 %) ; face à Klipsch R, il va de −22 à +43 %. En ambitieux, il est 16 à 40 % moins cher que KEF R Meta, mais 4 à 64 % plus cher que Focal Aria Evo X [S1v2 §6.2 ; CSV]. Dans un scénario optimisé, avec le même AVR d'occasion des deux côtés, l'écart va de −2 à −31 % en conception propre et de −29 à +8 % en conception publiée [S1v2 §7]. R6 pose quatre conditions pour qu'un DIY approche le haut de gamme [R6 §7] :

- reproduire à l'identique une conception publiée et mesurée ;
- choisir le bon niveau de gamme (avantage nul ou négatif sous ≈ 300 €/paire) ;
- vérifier par une mesure ;
- accepter les compromis non acoustiques : finition, garantie, revente, temps (D19).

Les écarts « conception propre » ne remplissent pas la première condition : ils reposent sur des archétypes non validés [S1v2, Hypothèses n° 1].

Le temps de construction va de **≈ 15-30 h** (A-PC) et **≈ 60 h** (reproduction d'un kit 5.1 médian) à **≈ 160 h** (7.2.4 en conception propre), plus 25-45 h en branche A [S1v2 §9].

**Les compromis par orientation**

- **Kit PC** : le budget est le plus faible (570-2 630 €) ; pas de 230 V en éco et en médian (blocs 24 V externes), mais une alimentation secteur open frame en ambitieux. Pas d'Atmos ; la chaîne logicielle (Equalizer APO) n'a jamais été validée publiquement ; au bas de la gamme, le commerce (Logitech Z906, 250-380 €) est moins cher.
- **Préamplifié** : c'est l'orientation qui offre le plus de réglages : filtrage actif, égalisation par voie, un ampli par voie. C'est aussi ce qui demande le plus de compétences : DSP, alimentations, et souvent le 230 V. Son coût va de −15 à +28 % de celui de la branche B avec AVR neuf.
- **Kit passif + AVR** : c'est l'orientation la plus documentée ; l'AVR se revend, pas les enceintes DIY. L'AVR, qui pèse ≈ 19 à 42 % du total en éco et en médian, fixe le plafond des canaux et de la correction de pièce. Le filtre passif doit être réussi du premier coup, ou retouché au fer à souder.

---

## 1. Rôles des enceintes et dispositions

### 1.1 Qui fait quoi

Un système home-cinéma combine des **canaux** : chacun reçoit son propre signal [R1 §1].

- **Frontales gauche et droite (L/R)** : la musique, les effets latéraux de l'écran, une grande part de la bande-son.
- **Centrale (C)** : les **dialogues** : elle en porte environ 60 à 80 % (ordre de grandeur) [R1 §3.1]. C'est l'enceinte la plus importante, et ici la plus contrainte, puisqu'elle se place sous une TV posée sur un meuble (D4).
- **Surround, puis arrières (surround back)** : l'ambiance et les déplacements autour de l'auditeur.
- **Hauteurs** : la couche verticale de l'Atmos et du DTS:X (pluie, survols).
- **Caisson(s) de basses** : deux rôles distincts.
  - **Le canal LFE**, ou « .1 ». C'est une piste d'effets graves limitée à 120 Hz et mixée 10 dB plus fort que les autres canaux.
  - **Le grave des autres canaux.** L'AVR le retire des petites enceintes, au-dessous d'environ 80 Hz, et l'envoie au caisson : c'est la **gestion des graves** (*bass management*). C'est elle qui autorise des satellites compacts [R1 §5].

La notation « 7.2.4 » se lit ainsi : 7 canaux au niveau de l'oreille, 2 caissons, 4 hauteurs.

**Homogénéité de timbre.** Les enceintes avant doivent avoir le même « timbre », c'est-à-dire la même couleur sonore. Un son qui passe de L à C puis à R ne doit pas changer de caractère. En pratique : même tweeter et même famille de boomer sur L/C/R, et de préférence sur tout le système [R1 §4]. En DIY, l'homogénéité est facile à obtenir, ce qui n'est pas toujours le cas en panachant du commerce.

### 1.2 Angles de placement (recommandations Dolby et ITU)

Angles mesurés depuis le point d'écoute principal, 0° étant l'écran [R1 §2 ; Dolby, guides de configuration 5.1.2 à 9.1.6 ; ITU-R BS.775-3].

| Canal | Angle horizontal | Hauteur | Remarque |
|---|---|---|---|
| Centrale | 0° | oreille, ou juste sous l'écran | inclinée vers l'oreille si elle est basse (D4) |
| Frontales L/R | 22-30° | oreille (≈ 1,0-1,2 m) | — |
| Surround (5.x) | 110-120° | oreille, ou un peu au-dessus | sur les côtés ou légèrement en arrière |
| Surround (7.x) | 90-110° | idem | sur les côtés |
| Arrières (7.x) | 135-150° | idem | demande ≈ 1 m derrière le canapé, d'où l'hypothèse ouverte de D3 |
| Hauteur avant (top front) | ≈ 45° d'élévation (30-55°) | plafond, ou mur avant en haut | alignée sur L/R |
| Hauteur milieu (top middle, x.1.2) | ≈ 80° (65-100°) | plafond, au-dessus du point d'écoute | — |
| Hauteur arrière (top rear) | ≈ 135° | plafond | — |
| Up-firing (module tourné vers le plafond) | — | posé sur L/R | plafond plat de 2,3 à 4,3 m, réfléchissant ; à ≥ 0,9 m de l'auditeur |

Le DTS:X s'adapte à la disposition réelle des enceintes, alors que l'Atmos suppose les positions Dolby. Les deux tolèrent des écarts modérés.

**Pièce type (D1)** : 25 m², 5,5 × 4,5 m, plafond à 2,50 m [C3 §1.1]. On peut y installer un 5.1 comme un 7.1. Le 7.x suppose de l'espace derrière le canapé, donnée inconnue à ce stade (D3) : le rapport chiffre donc les deux cas.

### 1.3 Caissons : combien et où

La pièce domine le grave. Sous environ 200 Hz, les **modes propres** de la pièce créent des bosses et des creux de ±10-15 dB selon la place de l'auditeur. L'étude de Welti (Harman) montre que **2 caissons placés au milieu de murs opposés** égalisent presque aussi bien que 4 caissons, pour plusieurs places [R1 §7.1 ; harman.com/Documents/multsubs.pdf]. Ajouter un second caisson sert donc d'abord à **l'homogénéité entre les places**, plus qu'au niveau sonore. Un caisson supplémentaire coûte ≈ 805 € en médian [S1v2 §5.2].

### 1.4 Niveaux d'écoute (D5)

- **Niveau de référence cinéma** : 105 dB crête par canal et 115 dB sur le LFE.
- **Niveau salon** : 10 à 15 dB de moins. 10 dB de moins correspond à une puissance divisée par dix.

Le niveau salon suffit à la quasi-totalité des usages domestiques. Même à ce niveau, les satellites éco et médian à un seul boomer saturent en débattement vers 80 Hz (86-90 dB crête à 3 m) : le modèle les coupe à 100-120 Hz (0 €), ce qui suppose des caissons bien placés [C4 §5.1 ; S1v2 §1.1]. Le niveau de référence change la nature du projet : 2 boomers par canal, 150 à 350 W par canal, au moins 2 gros caissons reflex [C4 §2-5]. Le rapport présente les deux, la base de coût étant le niveau salon.

---

## 2. Construire une enceinte

### 2.1 Les étapes

1. **Choisir les haut-parleurs (HP)** d'après leurs **paramètres Thiele-Small**. Ce sont une dizaine de grandeurs publiées par le fabricant : la fréquence de résonance (Fs), l'amortissement (Qts), le volume équivalent (Vas), le débattement maximal (Xmax), etc. Elles permettent de prévoir le grave d'un boomer dans un coffret donné [R2 §1].
2. **Choisir la charge**, c'est-à-dire la façon dont le coffret travaille [R2 §2] :
   - **le clos** est une boîte étanche : grave plus court mais propre, et peu sensible aux erreurs de calcul ;
   - **le bass-reflex** ajoute un évent accordé : environ une demi-octave de grave en plus à volume égal, mais un réglage plus pointu.
3. **Simuler** : WinISD (gratuit) pour le grave, VituixCAD (gratuit) pour la réponse complète, le filtre et la directivité [R2 §5].
4. **Construire le coffret** [R2 §3 ; C3 §4] :
   - MDF de 18-19 mm pour les satellites, 22-25 mm ou renforts internes pour les caissons ;
   - assemblage collé et vissé, renforts, matériau amortissant ;
   - découpes des HP à la défonceuse.
5. **Mesurer, puis mettre au point le filtre** (voir §3).
6. **Finir** : peinture, vinyle ou placage (D14 ; §8).

### 2.2 Le piège du *baffle step*

Une enceinte rayonne dans tout l'espace dans le grave, mais seulement vers l'avant dans l'aigu. Sans correction, le grave paraît donc 6 dB trop faible. La correction (*baffle step compensation*) se fait dans le filtre et coûte environ 4 à 6 dB de sensibilité. Résultat : **les archétypes éco et médian atteignent 83,5-85 dB/2,83 V/m réels**, et non 87-90 dB comme on le lit souvent [C4 §2]. C'est sans conséquence au niveau salon, mais cela pèse lourd au niveau de référence.

### 2.3 La centrale sous la TV (D4)

Trois solutions, toutes avec un compromis [C4 §3] :

- **La MTM couchée** (2 boomers de part et d'autre d'un tweeter, posée horizontalement). C'est la plus compacte, de 103 à 232 €. Hors de l'axe, les deux boomers interfèrent (*lobing*) : −7 à −15 dB vers 2,5 kHz pour les places latérales.
- **La 3 voies à médium vertical**, qui supprime presque ce défaut. C'est la centrale de base de S1 v2 dans les trois gammes : 225 / 443 / 1 134 € en conception propre, 331 / 614 / 1 749 € en publiée [S1v2 §2] ; la MTM y figure comme levier à −152 € [S1v2 §5.2].
- **Le coaxial** (tweeter au centre du boomer), de 75 à 430 €.

Le facteur limitant est la **hauteur libre sous l'écran**.

**Un point de sécurité électrique.** Deux HP de 4 Ω en parallèle font tomber l'impédance vers **2 Ω**, sous le minimum de 4 Ω des AVR relevés [C4 §2.2]. La centrale médiane du modèle est **limite à ≈ 3,15 Ω** [S1v2 §1.3] ; la colonne et la centrale ambitieuses descendent à 3,2 et 3,4 Ω. Sur Denon, il faut alors activer le réglage « 4 ohms », qui réduit la puissance disponible (sans chiffre publié) [C4 §2.2 ; C2 §5.1].

### 2.4 Conception propre ou publiée (D7), gammes mixtes (D8)

- **La conception publiée** (Troels Gravesen, kits Lautsprechershop, Jantzen) apporte un filtre déjà mesuré et validé. Elle majore le kit de **+10 à +27 %** en bibliothèques et de **+4 à +23 %** en colonnes selon la configuration, car les kits incluent des composants de filtre souvent haut de gamme [S1v2 §3.4 ; CSV].
- **La conception propre** est moins chère. Mais elle demande d'apprendre la mesure et VituixCAD, et elle n'est validée que par vos propres mesures. En kit seul, elle coûte 195 / 461 / 1 279 € de moins en 5.1 et 340 / 901 / 2 461 € de moins en 7.2.4 (éco / médian / ambitieux) [S1v2 §3.4].
- **La stratégie mixte de gammes (D8)** : L/C/R en médian, surround et hauteurs en éco, soit −257 € (5.1.2) à −514 € (7.2.4) face au tout médian [S1v2 §5.2, levier 14]. L'homogénéité de timbre reste à vérifier par la mesure [S1v2 §7].

Exemple, en 5.1 médian (kit seul) : bibliothèque propre 2 862 €, bibliothèque publiée 3 323 €, colonne propre 3 086 €, colonne publiée 3 304 € [S1v2 §3.4].

### 2.5 Colonnes ou bibliothèques (D6)

Avec la gestion des graves (coupure à 80 Hz, ou 100-120 Hz pour les satellites éco et médian, §1.4), une bibliothèque de 15-20 L rend le même service qu'une colonne. La colonne n'apporte de la dynamique qu'au niveau de référence, ou en écoute stéréo sans caisson.

Dans le commerce, une colonne coûte 2,1 à 2,8 fois la bibliothèque de la même gamme ; en DIY, 1,0 à 1,5 fois selon S1 v2 (1,0 à 1,9 selon C1) [S1v2 §6.2 ; C1 §6.1]. En conception propre, passer aux colonnes ajoute +5 à +9 % au kit en éco et en médian, +14 à +24 % en ambitieux ; en conception publiée, +9 à +15 % en éco et environ 0 % en médian [S1v2 §3.4 ; CSV].

C'est pour cette raison que **l'avantage DIY est le plus net en colonnes**.

### 2.6 Outils et mesure (D12)

Le kit de mesure complet coûte 318,90 € [S1v2 §1.1] :

- **micro UMIK-1** (109 €), pour la réponse au point d'écoute ;
- **DATS V3** (159,90 €, derniers exemplaires chez Audiophonics, revérifié le 04/12/2026), qui mesure l'impédance et les paramètres Thiele-Small réels des HP ;
- un LCR-mètre (≈ 30 €) et un pied de micro (≈ 20 €), **estimations** ;
- le logiciel gratuit **REW**.

Le kit réduit (UMIK-1 seul, sans DATS, LCR-mètre ni pied) économise 210 € [S1v2 §5.2]. Il convient à la reproduction d'un kit publié, beaucoup moins à une conception propre.

---

## 3. L'électronique expliquée

Cette section explique chaque bloc de la chaîne pour un non-électronicien. Pour chacun, elle indique s'il vaut mieux le faire, l'acheter ou le récupérer, et le niveau de compétence requis [R3 ; R4].

### 3.1 La chaîne, du film au haut-parleur

**Source** (lecteur, box, PC) → **décodeur** (transforme le flux Dolby/DTS en canaux séparés) → **traitement** (gestion des graves, retards, correction de pièce) → **filtrage** (répartit les fréquences entre tweeter et boomer) → **amplification** → **haut-parleurs**.

Un AVR regroupe tout, sauf les HP. En branche B, le filtre est **passif** : il se trouve dans l'enceinte, entre l'ampli et les HP. En branche A, le filtre est **actif** : un DSP le réalise avant des amplificateurs dédiés à chaque voie.

### 3.2 Filtre passif

**Ce que c'est.** C'est un petit circuit de bobines (selfs), de condensateurs et de résistances placé dans l'enceinte. Les bobines laissent passer le grave vers le boomer, les condensateurs l'aigu vers le tweeter. Il compte **6 à 25 composants** selon la complexité [R3 §1.5].

**Coût** : 12-60 € pour un satellite, 50-250 € pour un 3 voies [R8 §2].

**Le défaut.** Chaque correction après mesure demande de changer une pièce.

**Faire, acheter ou récupérer** : **faire** (soudure simple, ou bornes à vis) [R4 §2.1].
**Compétence** : faible pour un kit publié ; moyenne à élevée pour en concevoir un, puisqu'il faut mesurer et utiliser VituixCAD.

### 3.3 Amplificateur

**Ce que c'est.** L'ampli transforme le signal (environ 1 V, presque sans courant) en puissance capable de déplacer une membrane. Les amplis modernes de **classe D** commutent à très haute fréquence : ils sont compacts et chauffent peu. Les familles courantes [R3 §3.2 ; R8 §6.1] :

- **TPA3116**, 2 × 50 W, 8-27 € ;
- **TPA3255**, 2 × 160-300 W, 50-125 € ;
- **Wondom GAB8**, 10 canaux avec entrée USB 7.1, **79 €**, derniers exemplaires ; ventilateur nécessaire pour les crêtes (inclusion à vérifier), alimentation 15-30 V non fournie [S2 V1 ; S1v2 §3.7] ;
- **Hypex NC252MP**, module avec alimentation secteur intégrée (230 V à câbler), **259,95 €** TTC [S2 V5].

**Piège classique.** Beaucoup de ces puces fonctionnent en « pont » (BTL) : aucune des deux bornes de sortie n'est la masse. **Il ne faut jamais relier entre elles les bornes « − » de deux canaux**, ni les relier à la masse ; on détruit l'étage [R3 §3.2].

**Faire, acheter ou récupérer** [R4 §2.2] :

- **assembler** des modules achetés finis : oui ;
- **concevoir** un circuit : non, aucun gain ;
- **récupérer** : un AVR 7.1 d'occasion (110-200 €) sert de récepteur et d'ampli multicanal en HDMI LPCM ; pour servir d'ampli derrière un DSP actif, il lui faut des entrées analogiques 7.1, à vérifier sur la face arrière.

**Compétence** : faible (assemblage, câblage basse tension) ; moyenne dès qu'il y a du 230 V (§3.7).

### 3.4 DSP : traitement numérique du signal

**Ce que c'est.** Un petit calculateur audio. Il remplace le filtre passif par des filtres calculés, retarde chaque voie pour aligner les arrivées, et corrige la réponse. Les références [R3 §2.2 ; R8 §6.4] :

- puces **ADAU1701** (20-90 €, programmées avec SigmaStudio) et **ADAU1452** ;
- boîtiers **miniDSP 2x4 HD** (270-279 €) et **Flex HT** (799 € : 8 canaux PCM en HDMI ou USB, sans décodage Dolby ni DTS ; à ne pas confondre avec le Flex HT+ du §4.2, qui décode).

Le grand avantage : on corrige à la souris, sans souder.

**Faire, acheter ou récupérer** : **acheter** [R4 §2.4].
**Compétence** : moyenne, pour l'outil logiciel et la mesure. La mise au point demande 10 à 30 h par système [S1v2 §9].

### 3.5 Décodage Atmos / DTS:X

**Ce que c'est.** Le décodeur transforme le flux compressé d'un film en canaux, et place les « objets » Atmos sur les enceintes réellement présentes. Les algorithmes sont sous licence : **aucune solution DIY n'existe** [R3 §5].

**Faire, acheter ou récupérer** : **acheter ou récupérer** (AVR d'occasion en mode préampli, ou processeur).
**Compétence** : faible (réglages de menu).

### 3.6 Protection et alimentation

- **La protection des HP** (relais anti-« boum » à l'allumage, protection contre une tension continue en sortie) : modules à **9-25 €**, à **acheter**. La plupart supposent un ampli à masse commune (classe AB) : sur un classe D en pont (BTL), il faut un module déclaré compatible BTL, ou s'en tenir aux protections internes de la puce et à une temporisation anti-« plop » côté DSP ; à vérifier sur chaque notice [R3 §6.2 ; R4 §2.7].
- **L'alimentation**, à **acheter** : blocs externes de 24 à 48 V à 27-110 €, ou modules Mean Well « open frame » à 16-80 € [R8 §6.6 ; R4 §2.5].

Le bloc externe certifié est la solution la plus sûre : il **évite tout câblage 230 V par l'amateur**. Une Mean Well LRS-350 open frame coûte ≈ 40-50 €, soit ≈ 55-70 € câblée avec embase, fusible et capot (c'est alors du 230 V) ; une alimentation linéaire à torique de 300 VA revient à ≈ 180-230 € tout compris, 3 à 4 fois plus [C5 §3.1].

### 3.7 Le 230 V (D9) : ce que dit la règle

La **directive « basse tension » 2014/35/UE** (EUR-Lex) vise les appareils mis sur le marché ; un appareil construit pour son propre usage n'y est pas soumis (Guide bleu 2022). Le vendre ou le donner, revente d'occasion comprise, peut en revanche faire de son auteur un fabricant tenu à la conformité CE. **La responsabilité civile reste entière** : en cas d'incendie, l'assureur cherchera la cause [C5 §3.3 ; R3 §6.3]. Le minimum technique :

- terre reliée au châssis métallique ;
- fusible en entrée ;
- isolation et serre-câbles ;
- séparation des fils secteur et des fils audio ;
- contrôle de continuité de la terre.

Le cadrage accepte le 230 V (D9). Le rapport chiffre néanmoins la variante **sans 230 V**, avec blocs externes : **+52 €** en éco et **+158 €** en médian, en 5.1 (au-delà, à extrapoler : **estimation**). Elle est impossible en ambitieux, car les Hypex NC252MP intègrent une alimentation secteur [S1v2 §3.6].

### 3.8 Synthèse : faire, acheter, récupérer

| Bloc | Verdict | Coût indicatif | Compétence | Source |
|---|---|---|---|---|
| Coffret | faire | 10-20 % du prix d'une enceinte budget | menuiserie de base | [R8 §10] |
| Filtre passif | faire | 12-250 € par enceinte | faible (kit) à élevée (conception) | [R4 §2.1 ; R8 §2] |
| Ampli de satellites | assembler des modules, ou récupérer un AVR | 8-260 € par module ; AVR 7.1 d'occasion 110-200 € (entrées analogiques à vérifier) | faible | [R4 §2.2] |
| Ampli de caisson | assembler (gain de 100-150 € par caisson) ou acheter une plaque | SAM-300D 249,95 € ; NX3000D 315 € | faible à moyenne | [R4 §2.3 ; S2 V8] |
| DSP | acheter | 20-799 € | moyenne | [R4 §2.4] |
| Décodage | acheter ou récupérer | voir §4 | faible | [R4 §2.6 ; C2] |
| Alimentation | acheter (bloc externe certifié de préférence) | 16-110 € | faible (bloc) / moyenne (230 V) | [R4 §2.5 ; C5 §3.1] |
| Protection | acheter (compatible BTL en classe D en pont) | 9-25 € | faible | [R4 §2.7] |
| Circuit imprimé sur mesure | ne pas faire | JLCPCB 2-4 $ + ≈ 25 $ de port ; Aisler ≈ 38 € pour 3 cartes ; aucun gain final | élevée | [R4 §1] |

---

## 4. Faisabilité par branche

### 4.1 Branche B : kit passif + AVR

**Principe.** Toutes les enceintes, caissons compris, sont DIY et passives. L'AVR du commerce décode, corrige la pièce et amplifie. Les caissons reçoivent un ampli intégré : une plaque achetée (SPA100-D en éco, SAM-300D à 249,95 € en médian, Hypex FA501 en ambitieux) ou un module DIY, ce qui économise 105 à 210 € par système [S1v2 §1.3, §5.2].

**Le choix de l'AVR** se fait sur trois critères [C2 ; R5 §5].

**1. Le nombre de canaux amplifiés.**

| Besoin | Modèles neufs |
|---|---|
| 5 canaux | Denon AVR-S670H 499 €, X1800H 649 € |
| 7 canaux | X1800H 649 €, X2900H 990 € |
| 9 canaux | Onkyo TX-NR7100 990 €, Onkyo RZ30 1 390 € |
| 11 canaux | X3900H 1 499 € ou X4800H 2 049 €, chacun + ampli stéréo d'appoint 149 € (9 canaux amplifiés, 11.4 traités) ; X6800H 3 700 € (11 amplifiés, en rupture) [S1v2 §1.5 ; C2 §1.1] |

Chaque ligne donne les modèles retenus par gamme ; le X1800H sert de 5 canaux en médian et de 7 canaux en éco.

Le **passage à 11 canaux** (x.1.4 avec 7 canaux au sol) coûte à lui seul **+999 / +1 208 / +1 651 €** (éco / méd. / amb.) [S1v2 §4.1].

**2. Les sorties préampli**, qui permettent d'évoluer vers des amplis externes :

- X1800H et X2900H n'en ont **pas** par canal ;
- X3300W et X3400H sont limités à 7 canaux ; les pré-sorties canal par canal du X3400H sont probables mais non confirmées (photo de la face arrière à exiger) [C2 §2] ;
- le X3700H offre un mode « Pre Amplifier » en 11.2 ;
- le X3900H dispose de 4 sorties caisson indépendantes [C2].

Audio Science Review a mesuré le X3900H et le recommande, mais pas l'X3800H [R5 ; ASR].

**3. La correction de pièce (D16)** [C2 §7] :

- **Audyssey** (XT ou XT32 selon le modèle) est incluse sur Denon et Marantz. L'application de réglage avancé coûte 22,99 €.
- **YPAO** est inclus sur Yamaha.
- **Dirac Live** est inclus sur Onkyo ; payant sur Denon (correction 319 €, Bass Control 269 €, lot 629 €) ; offert sur Marantz jusqu'au 31/12/2026, soit moins d'un mois après la date du rapport.
- Un DSP externe dédié aux caissons coûte environ 390 €.

**AVR d'occasion (D10).** Le modèle applique une décote de 10 % au prix demandé dans les annonces (**estimation** : aucune vente conclue n'a pu être lue) [S1v2 §1.5 ; C2 §6] :

| Modèle | Prix retenu (annonce × 0,90) |
|---|---|
| X1500H | 207 € |
| X2700H | 360 € (éco) / 428 € (médian) |
| X3700H | 640 € |
| X4500H | 660 € |
| X4700H | 1 035 € |
| X6700H | 1 710 € |

Le levier vaut **−562 € (−13 %)** en 5.1.2 médian et **−1 389 € (−20 %)** en 7.2.4 médian ; −6 à −24 % sur l'ensemble des configurations [S1v2 §5.2 ; Résumé n° 2]. Le prix à payer : pas de garantie, un firmware incertain, et le HDMI. Les modèles 2016-2018 n'ont ni eARC (retour audio HDMI depuis la TV) ni 4K120 ; les X2700H et X3700H (2020) ont un défaut HDMI avec certaines sources 4K120, corrigé par l'adaptateur Denon SPK618 [C2 §5.2].

**Faisabilité.** C'est la branche la plus documentée. Le risque principal est **acoustique, pas électrique**. Un filtre passif mal conçu donne un son médiocre que la correction de pièce de l'AVR ne rattrape qu'en partie, car elle corrige la réponse au point d'écoute, pas la directivité. **Compétences** : menuiserie, soudure, mesure. **Temps** : ≈ 60 h pour reproduire un kit 5.1 médian, ≈ 110 h en 7.2.4 ; 90-110 h ou 140-160 h en conception propre [S1v2 §9].

### 4.2 Branche A : préamplifié, salon

**Principe.** Chaque enceinte embarque ses amplis, un par voie, et son filtrage actif par DSP. Ou bien l'amplification est centralisée dans un rack. Un **décodeur du commerce** fournit les canaux en sortie ligne [S1v2 §1.5 ; C2 §4]. La branche A n'est chiffrée qu'en conception propre (filtrage par DSP) : un kit publié à filtre passif n'y est pas réutilisable.

| Gamme | Décodeur |
|---|---|
| Éco | AVR d'occasion utilisé en préampli : X3400H ou X3300W à 360 € (≤ 7 canaux ; X3300W confirmé, X3400H probable), X3700H à 640 € (11.2) |
| Médian | miniDSP **Flex HT+** à 1 099 € (Coolkidsaudio ; décode l'Atmos et le DTS:X ; 8 sorties, donc pas de 7.1.4 et, en 7.2, 2e caisson en Y, même signal ; Dirac probablement payant ; livraisons annoncées fin novembre 2026, non confirmées), ou processeur **Tonewinner AT-200** à 1 190 € (7.2.4, HDMI 2.0 4K60, Audiophonics), retenu dès le 5.1.4 |
| Ambitieux | X3900H en processeur |

**Ce que la branche A apporte** :

- le filtre se règle sans soudure ;
- chaque HP a son ampli, donc pas d'interaction filtre-ampli et une meilleure tenue en puissance ;
- les retards sont alignés ;
- la correction est fine, voie par voie.

**Ce qu'elle coûte.**

- **En argent.** Elle va de −15 à +28 % de la branche B avec AVR neuf. Elle reste toujours plus chère que B avec AVR d'occasion, de +320 à +3 566 € [S1v2 §3.6]. En 7.2.4 médian, A coûte **6 709 €** contre 7 091 € pour B neuf, soit −382 € : l'électronique et le décodeur (2 231 €) coûtent un peu plus que l'AVR (2 198 €), mais le kit A n'a ni filtres passifs ni composants d'essai (4 478 € contre 4 893 €). En 5.1.2 médian, A coûte 514 € de plus [S1v2 §5.2].
- **En compétences.** La branche ajoute environ 15 h de construction et 10 à 30 h de mise au point DSP [S1v2 §9].
- **En risque.** Il faut alimenter les amplis, et donc souvent passer par le 230 V (variante sans 230 V : §3.7). Les boîtiers multiples (décodeur, DSP, amplis, PC) exposent aux boucles de masse : liaisons symétriques ou isolateurs (non chiffrés) [R3 §6.2].
- **En revente.** Un système actif DIY se revend mal.

**Faisabilité.** Elle est réelle pour quelqu'un qui accepte d'apprendre un outil DSP ; le matériel est banal. Le point dur est la **cohérence du système** : les niveaux, retards et phases de chaque canal doivent s'accorder entre eux et avec le décodeur.

### 4.3 Branche A : PC de bureau, champ proche (D13)

**Le besoin change d'échelle** [C5 §1]. À 0,6-1 m, 100 dB crête ne demandent que 10 à 25 W par satellite. La limite vient du **débattement** des petits HP sous 120 Hz, pas de la puissance. La solution cohérente : des satellites coupés à 120-150 Hz et un caisson de 20-25 cm sous le bureau.

**Les HP.** Le **large bande de 7-9 cm** ou le **petit coaxial** évitent les problèmes de raccordement entre tweeter et boomer d'un 2 voies écouté de très près [C5 §1.4] :

- large bande : Visaton FRS 8 M 13,50 €, Dayton ND91-4 33,90 €, RS75-4 36,90 €, Tang Band W3-881SJF 38,90 € ;
- coaxial : Dayton CX120-8 41,95 €, SB12PFC25-4-COAX 56,95 €.

**Les chaînes de référence** [S1v2 §3.7 ; C5 §1.5] :

| Gamme | Chaîne |
|---|---|
| Éco | USB → GAB8 (7.1 en USB, 10 × 50 W) + bloc 24 V ; gestion des graves dans **Equalizer APO** (logiciel libre) ; 5 × FRS 8 M |
| Médian | ND91 ou RS75 + convertisseur USB → 8 sorties analogiques (UCM-D2A, Wondom 57,90 €) + amplis |
| Ambitieux | Alpair 5 + interface Behringer UMC1820 (169 €) + 4 cartes 3E Audio TPA3255 (499,60 €) + alimentation open frame LRS-350-48 (230 V) |

**Coût** : 570 / 1 002 / 2 630 € en 5.1 et 639 / 1 147 / 2 961 € en 7.1 (éco / médian / ambitieux, §6.1). Ces montants comprennent le micro UMIK-1 seul (109 €), sans DATS : aucun filtre passif n'est à concevoir [S1v2 §3.7].

**Limites** :

1. **Pas d'Atmos par USB ni en analogique.** Windows ne sort que du **PCM 7.1** au maximum. L'Atmos et le DTS:X (application Dolby Access ou DTS) ne passent **qu'en HDMI vers un AVR ou un processeur qui les décode** ; le S/PDIF ne transporte que du 5.1 compressé [C5 §1.6 ; learn.microsoft.com/windows/win32/coreaudio/spatial-sound].
2. **La combinaison GAB8 + Equalizer APO n'a été testée par personne publiquement** ; la syntaxe d'Equalizer APO le permet en théorie [C5 §1.5.1 ; S2]. En médian et en ambitieux, le fonctionnement en 7.1 WDM de l'UCM-D2A et de l'UMC1820 avec Equalizer APO (inopérant en ASIO) n'est pas vérifié non plus [C5 §1.5].
3. **Face au commerce** : le **Logitech Z906** coûte 249,99-379,95 € selon la date et le vendeur [C5 §1.8 ; S2 V4]. Aucun 5.1 Edifier n'est vendu en France. Le DIY éco (570 €, 461 € sans micro) coûte 1,2 à 2,3 fois le Z906 ; il apporte le 7.1, l'égalisation et des HP identifiés [S1v2 §6.3]. Le DIY médian vise une qualité que le commerce PC ne propose pas.

**Faisabilité.** C'est l'orientation la plus accessible : pas de 230 V en éco et en médian (bloc 24 V externe ; l'ambitieux chiffré utilise une LRS-350-48 et une plaque Hypex FA251 sur secteur), de petits coffrets, 15-30 h de travail [S1v2 §9]. En contrepartie, la réussite dépend d'une chaîne logicielle non validée.

### 4.4 Les trois orientations face à face

Le tableau résume les compromis. Aucune case n'est un verdict : le poids de chaque critère dépend de l'usage (film, musique, jeu), de la pièce et du goût pour l'électronique.

| Critère | (1) Kit PC | (2) Préamplifié (A salon) | (3) Kit passif + AVR (B) |
|---|---|---|---|
| Budget 5.1 éco / méd. / amb. | 570 / 1 002 / 2 630 € | 2 168 / 4 298 / 9 287 € | 2 135 / 3 511 / 7 933 € (neuf) ; 1 843 / 3 289 / 6 919 € (occasion) |
| Atmos / DTS:X | non (PCM 7.1 au maximum) | oui, par le décodeur du commerce | oui, par l'AVR |
| Mise au point du son | DSP logiciel (Equalizer APO) | DSP, voie par voie | filtre passif soudé + correction de l'AVR |
| 230 V | non en éco et en médian (bloc 24 V) ; oui en ambitieux (LRS-350-48, FA251) | souvent ; sans 230 V : +52-158 € en 5.1, impossible en ambitieux | AVR certifié ; plaques de caisson du commerce prêtes à brancher mais montées dans un coffret DIY ; câblage 230 V avec l'option plaque DIY |
| Compétences clés | logiciel, petite menuiserie | DSP, mesure, câblage électronique | menuiserie, soudure, mesure |
| Temps | 15-30 h | +15 h et +10-30 h par rapport à B | 60-160 h selon le format et la conception |
| Point non validé | GAB8 + Equalizer APO ; 7.1 WDM des interfaces | cohérence décodeur, DSP et amplis ; pré-sorties du X3400H ; archétypes de conception propre (corrigeables par DSP) | archétypes de conception propre |
| Revente | faible | faible | AVR revendable ; enceintes DIY peu revendables |
| Évolution | limitée au 7.1 | par le décodeur (AT-200 : 7.2.4) | par l'AVR (11 canaux) |

[S1v2 §3, §9 ; C5 ; C2]

**Ce qui distingue (1) et (2) de (3)**, c'est l'endroit du filtrage. Le filtre passif est figé dans l'enceinte : il faut le concevoir, ou le reproduire, juste, et une retouche se fait au fer à souder. Le filtrage actif se modifie en quelques minutes, mais il faut maîtriser un logiciel et une mesure plus rigoureuse (aligner les voies d'une même enceinte), et l'on multiplie amplis, alimentations et câbles.

**Ce qui distingue (1) et (2)**, c'est la source et l'échelle. Le kit PC sert un poste de travail : enceintes proches et peu sollicitées, source PC, aucun appareil du commerce coûteux, pas d'Atmos. Le préamplifié de salon reprend les enceintes de (3) avec une électronique plus fournie ; son coût dépend d'abord du décodeur : parité avec B neuf en 5.1 éco (+2 %) et −14 % en 7.2.4 éco avec un AVR d'occasion en préampli, −5 % en 7.2.4 médian avec l'AT-200, nettement plus cher en ambitieux avec le X3900H et des modules Hypex [S1v2 §3.6].

**Ce qui rapproche (2) et (3)** : la même menuiserie, les mêmes HP, les mêmes caissons et la même dépendance envers un décodeur du commerce. L'écart de prix compte donc moins que l'écart de méthode : souder un filtre une fois pour toutes, ou régler un DSP en continu.

Deux combinaisons restent ouvertes et ne sont pas chiffrées comme orientations distinctes :

- **une branche B qui évolue vers A.** On commence avec un AVR à sorties préampli (X3700H d'occasion, X3900H), puis on ajoute des amplis externes ou un bi-amplificateur actif sur les frontales [C2] ;
- **un poste PC branché en HDMI sur l'AVR du salon**, qui récupère l'Atmos par Dolby Access, mais n'est plus un système de bureau en champ proche [C5 §1.6].

---

## 5. Marché et DIY, à format égal

### 5.1 Méthode

Les enceintes et caissons DIY (kit, mesure de 319 € comprise) sont comparés à des enceintes du commerce de même format (bibliothèques ou colonnes, même nombre de canaux et de caissons), majorées de 5 % pour les accessoires (**estimation**). Sur le système complet, le même AVR des deux côtés dilue l'écart : en 7.2.4 médian bibliothèques, −11 % (M1) et −6 % (M2) avec AVR neuf. Six gammes de référence [S1v2 §6.1-6.2] :

| Ligne | Gamme | Bibliothèque | Colonne |
|---|---|---|---|
| E1 | Polk XT | XT20, 239 € | XT60, 449 € |
| E2 | Klipsch R | R-50M, 349 € | R-600F, 990 € |
| M1 | KEF Q Meta | Q3 Meta, 698 € (fr.kef.com, S2 V12) | Q7, 1 598 € |
| M2 | Klipsch RP II | RP-600M II, 690 € | RP-6000F II, 1 490 € |
| H2 | Focal Aria Evo X | Aria N°1, 1 490 € | Aria N°2, 3 399 € |
| H1 | KEF R Meta | R3 Meta, 2 390 € | R7, 5 249 € |

### 5.2 Résultats

Écart DIY / commerce, enceintes et caissons seuls, sur les 7 configurations (négatif = DIY moins cher) :

| Gamme DIY | Bibliothèques, propre | Bibliothèques, publiée | Colonnes, propre | Colonnes, publiée |
|---|---|---|---|---|
| Éco vs Polk XT (E1) | +41 à +73 % | +59 à +94 % | +33 à +53 % | +56 à +81 % |
| Éco vs Klipsch R (E2) | −6 à +28 % | +8 à +43 % | −22 à −7 % | −7 à +10 % |
| Médian vs Q Meta / RP II (M1/M2) | −18 à +11 % | −3 à +29 % | −28 à −8 % | −20 à +1 % |
| Ambitieux vs Aria Evo X (H2) | +15 à +30 % | +40 à +64 % | +4 à +16 % | +8 à +30 % |
| Ambitieux vs R Meta (H1) | −38 à −31 % | −21 à −16 % | −40 à −37 % | −34 à −31 % |

[`S1v2-leviers-evolution-commerce.csv`, bloc « commerce » ; S1v2 §6.2]

**Scénario optimisé** : L/C/R médians, surround et hauteurs éco (D8), MDF en plaque entière, peinture, plaques de caisson DIY, mesure complète, AVR d'occasion ; le commerce reçoit le même AVR d'occasion [S1v2 §7].

| Système DIY | Coût | Écart avec M1 / M2 |
|---|---|---|
| 7.2.4 bibliothèques, propre | 4 931 € | −25 / −20 % |
| 7.2.4 bibliothèques, publiée | 5 370 € | −18 / −13 % |
| 7.2.4 colonnes, propre | 5 144 € | −31 / −27 % |
| 5.1 bibliothèques, propre | 2 945 € | −12 / −2 % |
| 5.1 bibliothèques, publiée | 3 266 € | −2 / +8 % |

### 5.3 Ce que disent les ratios du référentiel

R6 établit des ratios de prix DIY/commerce à qualité mesurée comparable [R6 §5.3] :

| Ce qu'achète l'amateur | Ratio DIY/commerce |
|---|---|
| HP bruts + conception publiée gratuite | 0,15-0,35 |
| Kit de filtre + HP | 0,25-0,45 (**estimation**) |
| Kit complet | 0,4-0,7 |
| Caissons | 0,65-0,85 |
| Sous 300 € la paire | ≥ 1 (le commerce gagne) |

Ces ratios portent sur les **enceintes seules**. Dans un système complet, l'AVR, la mesure et les caissons, à prix presque identiques des deux côtés, diluent l'avantage. D'où les écarts modestes du §5.2.

Des mesures publiées montrent que des conceptions DIY réputées atteignent le niveau d'enceintes plusieurs fois plus chères : Erin's Audio Corner (Philharmonic BMR, HTM-12), Samba, Overnight Sensations face à Neumi BS5, CSS SDX12 face à SVS SB4000 [R6 §4]. Ces résultats valent **pour des conceptions éprouvées**, pas pour un premier essai non mesuré.

### 5.4 Les autres concurrents du commerce

- **Barres de son haut de gamme** : un ensemble Sonos complet coûte **2 786 €** [R5 §4]. C'est moins encombrant, mais sans séparation réelle des canaux.
- **Systèmes PC** : voir le §4.3.

---

## 6. Coûts complets

Base : bibliothèques en conception propre, niveau salon, kit de mesure complet, hauteurs en applique. Montants tirés de `S1v2-modele-couts.csv`, arrondis à l'euro.

### 6.1 Toutes configurations : éco / médian / ambitieux

| Config. | Kit B seul | B + AVR neuf | B + AVR occasion | Branche A | A-PC |
|---|---|---|---|---|---|
| 5.1 | 1 636 / 2 862 / 5 884 | 2 135 / 3 511 / 7 933 | 1 843 / 3 289 / 6 919 | 2 168 / 4 298 / 9 287 | 570 / 1 002 / 2 630 |
| 7.1 | 1 828 / 3 349 / 7 208 | 2 477 / 4 339 / 9 257 | 2 188 / 3 777 / 8 243 | 2 508 / 4 883 / 11 809 | 639 / 1 147 / 2 961 |
| 7.2 | 2 251 / 4 154 / 8 499 | 2 900 / 5 144 / 10 548 | 2 611 / 4 582 / 9 534 | 2 931 / 5 688 / 13 100 | — |
| 5.1.2 | 1 876 / 3 257 / 6 838 | 2 525 / 4 247 / 8 887 | 2 236 / 3 685 / 7 873 | 2 557 / 4 762 / 10 536 | — |
| 5.1.4 | 2 064 / 3 601 / 7 740 | 3 054 / 4 991 / 9 789 | 2 704 / 4 261 / 8 775 | 3 025 / 5 319 / 11 731 | — |
| 7.1.4 | 2 255 / 4 088 / 9 065 | 3 903 / 6 286 / 12 765 | 2 955 / 4 897 / 10 775 | 3 300 / 5 904 / 14 253 | — |
| 7.2.4 | 2 679 / 4 893 / 10 355 | 4 327 / 7 091 / 14 055 | 3 379 / 5 702 / 12 065 | 3 723 / 6 709 / 15 544 | — |

[S1v2 §3]

**Frontales en colonnes, conception propre** (B + AVR neuf / A) : 5.1 = 2 276 / 3 735 / 9 368 € et 2 465 / 4 679 / 11 557 € ; 7.2.4 = 4 468 / 7 316 / 15 490 € et 3 955 / 7 145 / 17 032 € (éco / méd. / amb., CSV). La branche A n'est chiffrée qu'en conception propre.

### 6.2 Coûts unitaires (conception propre / publiée)

| Enceinte | Éco | Médian | Ambitieux |
|---|---|---|---|
| Frontale bibliothèque | 110 / 169 € | 234 / 332 € | 652 / 812 € |
| Centrale | 225 / 331 € | 443 / 614 € | 1 134 / 1 749 € |
| Surround / arrière | 86 / 142 € | 213 / 324 € | 595 / 812 € |
| Caisson (reflex 150 L ; clos 100 L en ambitieux) ; SPL max à 25 Hz au canapé | 386 € (≈ 108 dB) | 745 € (≈ 110 dB) | 1 196 € (≈ 106 dB) |
| Hauteur en applique | 87 € | 162 € | 427 € |
| Hauteur encastrée | 117 € | 157 € | 268 € |
| Hauteur murale haute | 82 € | 155 € | 417 € |
| Up-firing DIY | 86 € | 100 € | 130 € |
| Up-firing du commerce | 129 € | 214 € | 381 € |

[S1v2 §2]

Un clos de 60 L ne donnerait qu'environ 96 dB à 25 Hz au canapé [C4 §4.3]. Le caisson ambitieux, plus cher, mise sur le clos (transitoires, encombrement) plutôt que sur le niveau à 25 Hz [S1v2 §1.3].

### 6.3 Où va l'argent : 7.2.4 médian, B + AVR neuf (7 091 €)

| Poste (CSV) | Montant | Part |
|---|---|---|
| AVR 11 canaux (X4800H + ampli stéréo d'appoint) | 2 198 € | 31 % |
| Haut-parleurs (caissons compris) | 1 692 € | 24 % |
| Plaques d'amplification des caissons | 500 € | 7 % |
| Filtres passifs | 485 € | 7 % |
| Bois | 344 € | 5 % |
| Kit de mesure | 319 € | 4 % |
| Aléas (5 %) | 215 € | 3 % |
| Finitions | 123 € | 2 % |
| Autres : câbles, consommables, grilles, supports, atelier, port | ≈ 1 215 € | 17 % |

[S1v2 §3.5]

Sur les 14 configurations éco et médian (B + AVR neuf, bibliothèques, propre), l'AVR représente ≈ 19 à 42 % du total, et les caissons complets (HP, bois, plaque) ≈ 10 à 29 % selon leur nombre (calcul sur le CSV).

### 6.4 Hors totaux

- **Traitement acoustique (D18)** : panneau DIY à ≈ 37-46 €, contre 115 € dans le commerce [C3 §3].

  | Niveau | Contenu | Coût DIY |
  |---|---|---|
  | Minimal | 6 panneaux | ≈ 250 € |
  | Standard | 10 panneaux + 4 coins | ≈ 815 € |
  | Étendu | 14 panneaux + 4 coins pleine hauteur | ≈ 1 400 € |

- **Pose des hauteurs** (D2) : les supports sont dans les totaux ; les autres modes sont des leviers. En 7.2.4 médian : applique + goulotte +147 €, encastré −33 €, murale haute −27 €, up-firing DIY −258 €, up-firing du commerce +166 €, soit moins de 4 % du total en éco et en médian [S1v2 §4.2].
- **Outillage** : supposé possédé (cadrage) ; l'atelier, l'outillage de finition (41-113 €) et celui de l'encastré (+35 €) sont déjà dans les totaux.

---

## 7. Sensibilité, leviers, scénario optimisé, évolution

### 7.1 Les leviers classés

Deux références : **5.1.2 médian B + AVR neuf (4 247 €)** et **7.2.4 médian B + AVR neuf (7 091 €)** [S1v2 §5.2].

| Levier | Effet sur 5.1.2 | Effet sur 7.2.4 |
|---|---|---|
| Satellites en gamme ambitieuse | +2 303 € (+54 %) | +3 332 € (+47 %) |
| Niveau de référence | +2 437 € (+57 %) | +988 € (+14 %) |
| AVR de classe ambitieuse | +1 059 € (+25 %) | +1 502 € (+21 %) |
| AVR d'occasion | −562 € (−13 %) | −1 389 € (−20 %) |
| Satellites en gamme éco | −631 € | −888 € |
| Conception publiée | +539 € (+13 %) | +901 € (+13 %) |
| Un caisson de plus ou de moins | +805 € | ±805 € |
| Caissons éco / ambitieux | −350 / +311 € | −699 / +621 € |
| Dirac Live | +319 € | +629 € |
| Branche A au lieu de B | +514 € | −382 € |
| AVR de classe éco | −341 € | −550 € |
| Placage au lieu de vinyle | +328 € | +532 € |
| Gammes mixtes (D8) | −257 € | −514 € |
| AVR en promotion | −148 € | −330 € |
| Contreplaqué bouleau au lieu de MDF (estimation) | +215 € | +301 € |
| Hauteurs en up-firing DIY | −129 € | −258 € |
| Frontales en colonnes | +224 € | +224 € |
| Kit de mesure réduit | −210 € | −210 € |
| Plaques de caisson DIY | −105 € | −210 € |
| Centrale MTM | −152 € | −152 € |
| Câble FRNC (sans halogène, pour l'encastré) | +80 € | +137 € |
| Sourcing hors UE | −9 € | −20 € |

**Lecture**

- **Le niveau de référence.** Son poids relatif baisse en 7.2.4 parce que l'AVR 11 canaux a déjà des pré-sorties et que les deux caissons sont déjà comptés [S1v2 §5.4]. En 5.1 B + AVR neuf, il ajoute +120 % en éco, +74 % en médian et +26 % en ambitieux [S1v2 §5.2]. Pour le 7.2.4 B, l'estimation comparable de C4 est d'environ +1 930 € [C4 §5.3] ; l'écart avec les +988 € du modèle vient d'hypothèses différentes sur l'amplification, les caissons de base et les hauteurs [S1v2 §5.4]. Le chiffre est à prendre avec prudence.
- **Les leviers de détail sont mineurs** (moins de 4 %) : finition peinture ou vinyle, mode de pose des hauteurs, sourcing hors UE ; le placage fait exception (+8 %).
- **Le levier « contreplaqué »** porte sur du bouleau multiplis de négoce (≈ 60 €/m², ≈ 75 €/m² effectif avec les chutes : **estimation** ; 71-73 €/m² relevés en grande surface [C3 §4.2]). La base ambitieuse utilise un contreplaqué de feuillus, moins cher (43,6 €/m²) [S1v2 §1.4].

### 7.2 Effet du nombre de canaux

Le passage de 5.1 à 7.2.4 en B + AVR neuf ajoute [S1v2 §4] :

| | Éco | Médian | Ambitieux |
|---|---|---|---|
| Surcoût | +2 192 € (+103 %) | +3 581 € (+102 %) | +6 122 € (+77 %) |
| Dont saut à 11 canaux d'AVR | +999 € | +1 208 € | +1 651 € |

Le palier de **5.1.2 à 5.1.4** est particulier. En AVR neuf, il fait passer de 7 à 9 canaux, avec un AVR plus cher, pour deux enceintes qui coûtent 2 × 87 à 2 × 427 €. Celui de 5.1.4 à 7.1.4 impose les 11 canaux [S1v2 §4].

### 7.3 Évolutivité (D15) : commencer petit, finir en 7.2.4

Quatre chemins pour atteindre un 7.2.4 [S1v2 §8]. L'AVR revendu est compté à 65 % de son prix d'achat, 85 % s'il était d'occasion (**estimation**).

| Chemin | Éco | Médian | Ambitieux |
|---|---|---|---|
| AVR 11 canaux neuf dès le départ, enceintes ajoutées au fil du temps | 4 367 € | 7 141 € | 12 633 € |
| Commencer avec un petit AVR, puis le remplacer | 4 769 € | 7 369-7 488 € | 14 852 € |
| AVR 11 canaux d'occasion dès le départ | 3 419 € | 5 752 € | 12 145 € |
| 7.2.4 directement, AVR neuf | 4 327 € | 7 091 € | 14 055 € |

En ambitieux, le premier chemin utilise un X4800H + ampli stéréo, l'achat direct un X6800H (3 700 €, en rupture) : les deux totaux ne portent pas sur le même AVR.

Ce qui est fixé dès le départ, et coûte cher à changer :

- le nombre de canaux de l'AVR ;
- la gamme de tweeter, pour l'homogénéité de timbre ;
- le précâblage du plafond : 4 points précâblés coûtent ≈ 68 € de plus qu'un précâblage pour 2 [C3 §1.2].

---

## 8. Où économiser, où ne pas économiser, risques

### 8.1 Économies efficaces

Classées par gain [S1v2 §5.2 ; R7 §7] :

- **AVR d'occasion** : −6 à −24 % selon la configuration (−13 % en 5.1.2 médian, −20 % en 7.2.4 médian), sous réserve d'un test HDMI et de toutes les sorties avant l'achat.
- **Conception propre** plutôt que publiée : −539 à −901 €. Elle exige la mesure et VituixCAD ; R6 §7 et R7 §8 considèrent au contraire la conception publiée comme un poste à ne pas économiser pour un premier projet.
- **Gammes mixtes (D8)** : −257 à −514 €.
- **AVR de la génération précédente en promotion** : −148 à −330 €.
- **Plaques de caisson DIY** : −105 à −210 €.
- **Kit de mesure réduit**, si l'on reproduit un kit publié : −210 €.
- **Achats groupés chez un fournisseur européen** [R7 §2.1, §2.4]. Soundimports : port de 8,45 €, offert dès 199 €, et −5 % dès 4 HP identiques.
- **MDF en plaque entière** : 16,36-16,76 €/m², contre 22-28 €/m² en petit format [C3 §4.1]. Il faut prévoir 2-4 traits de découpe en magasin pour le transport.
- **Peinture ou vinyle** plutôt que placage : peinture 9-19 €/m², vinyle 7-22 €/m², placage chêne 61-90 €/m² [C3 §2]. Une finition hybride (placage sur L/C/R seulement) coûte 150-250 € en 7.2.4 médian.

### 8.2 Ce qu'il ne faut pas économiser

[R7 §8 ; R6 §7 ; C4]

- **La mesure** : sans micro, ni le filtre ni la correction de pièce ne peuvent être vérifiés.
- **Les HP de la centrale et des frontales** : ce sont eux qui portent les dialogues et le timbre.
- **Le volume et l'ampli du caisson** : un caisson sous-dimensionné ne se rattrape pas par l'égalisation [C4 §4.4].
- **L'impédance minimale** : vérifier au DATS que le module d'impédance ne descend pas sous ≈ 3,2 Ω ; entre 3,1 et 3,4 Ω (centrale médiane du modèle : 3,15 Ω), activer le réglage 4 Ω de l'AVR, qui réduit la puissance disponible [C4 §2.2 ; C2 §5.1].
- **La sécurité 230 V** : terre, fusible, isolation ; ou un bloc externe certifié.
- **La protection des HP** en branche A (9-25 €), compatible BTL sur un classe D en pont (§3.6).

### 8.3 Risques

**Le 230 V.** Électrocution et incendie sont possibles : en branche A, en A-PC ambitieux, et en branche B dès qu'une plaque de caisson secteur est montée dans un coffret DIY, a fortiori une plaque DIY. Règle et variante sans 230 V : §3.7.

**L'occasion (D10).**

- *Pour l'AVR* : défauts HDMI connus selon les générations (§4.1), absence de garantie, firmware, licence Dirac non transférable (**à vérifier** au cas par cas). Il faut tester sur place toutes les entrées, toutes les sorties et la correction de pièce.
- *Pour les HP* : les annonces de HP d'occasion sont rares et les paires appariées difficiles à trouver ; le gain est marginal [R7 §5].

**Les achats hors UE (D11)** [C5 §2 ; R7 §2.2 ; douane.gouv.fr] :

- depuis le 01/07/2026, les colis de 150 € ou moins paient un droit forfaitaire de **3 € par catégorie d'article** ;
- depuis le 01/11/2026, s'ajoutent **2 € de frais de traitement par catégorie**, quelle que soit la valeur ;
- la TVA de 20 % reste due (IOSS : TVA perçue à la commande) ;
- délais : 7-30 jours depuis la Chine, 1-3 semaines depuis les États-Unis (**estimations**) ; un retour coûte souvent plus que l'article [C5 §2.2].

Le gain réel est **nul à −25 %** sur les HP et modules de marque, et de **−30 à −50 %** sur les cartes nues et la petite fourniture. Il n'y a pas de SAV en pratique, et des contrefaçons sur certaines puces (**estimation**). L'effet sur le système est de −9 à −20 € [S1v2 §5.2].

**Risques de projet**

- **Ruptures de stock** : SB13PFC25-4 indisponible jusqu'au 15/01/2027 [S2 V9] ; DATS V3 et GAB8 en derniers exemplaires.
- **Prix Jantzen** peut-être hors taxes, soit +20-25 % possibles [S1v2, Hypothèses n° 2 ; C1 §8].
- **Archétypes de conception propre non validés par la mesure** : leur rendu réel est une hypothèse.

---

## 9. Points ouverts et livrets techniques

### 9.1 Points ouverts

| N° | Point | Effet possible | Comment le lever |
|---|---|---|---|
| 1 | Espace derrière le canapé (D3) | 5.x ou 7.x | mesurer la pièce |
| 2 | Nature du plafond : plaque de plâtre ou béton ; propriétaire ou locataire | encastré possible ou non [C3 §1.1] | inspection |
| 3 | Hauteur libre sous l'écran | type de centrale (§2.3) | mesurer |
| 4 | GAB8 + Equalizer APO | faisabilité de l'A-PC éco | essai sur table : ≈ 106 € (GAB8 + bloc 24 V), ≈ 156 € câblé [S1v2 §3.7] |
| 5 | Archétypes de conception propre | qualité, impédance de la centrale médiane (3,15 Ω) | simulation VituixCAD puis mesure DATS |
| 6 | Prix des kits Jantzen, TTC ou HT | +20-25 % sur les variantes publiées concernées | demande au vendeur |
| 7 | Valeur de revente des AVR (65 % retenus) | chemin d'évolution (§7.3) | suivre les annonces |
| 8 | Dirac sur le Flex HT+ et cession de licence | coût de la correction en branche A | documentation miniDSP |
| 9 | Contenu réel des packs Visaton (Nano Sat MK II) | coût de la hauteur publiée éco | fiche fournisseur |
| 10 | Équivalence du classement allemand « B1 » (DIN 4102) des tissus avec le classement européen | sécurité du traitement acoustique [C3 §3.3] | fiche technique |
| 11 | Disponibilité de l'X6800H, en rupture | AVR ambitieux en 11 canaux | suivi des prix |

### 9.2 Livrets techniques à rédiger avant d'acheter

Livrets thématiques à rédiger pour l'orientation retenue (seuls ceux qui la concernent serviront), avec plans, nomenclature figée, schéma de câblage et protocole de mesure :

1. **Livret coffrets** : débits des panneaux par plaque entière, gabarits de découpe des HP, renforts, évents des caissons de 150 L.
2. **Livret filtres** : schéma de chaque filtre passif, ou fichier VituixCAD et plan de mesure DATS et REW.
3. **Livret électronique (branche A)** : schéma blocs, alimentation, protections, câblage des masses, mise en garde BTL, procédure de mise sous tension.
4. **Livret AVR et réglages** : affectation des canaux, sorties préampli, gestion des graves, réglage 4 Ω, correction de pièce, intégration de deux caissons.
5. **Livret PC** : configuration Windows, Equalizer APO (fichier de configuration commenté), test de chaque canal.
6. **Livret hauteurs** : pose en applique, encastrée ou up-firing ; précâblage.

---

## Annexe A. Application des décisions D1 à D20

| Décision | Contenu | Application dans le rapport |
|---|---|---|
| D1 | Pièce de 20-30 m² (25 m² type) | §1.2 ; tous les calculs de niveau et de caisson |
| D2 | Toutes les options de hauteur comparées | §6.2 ; §6.4 ; [S1v2 §4.2] |
| D3 | Espace arrière inconnu : 5.x et 7.x | §1.2 ; tableaux du §6.1 |
| D4 | TV sur meuble, centrale basse, lobing à traiter | §2.3 |
| D5 | Les deux niveaux d'écoute | §1.4 ; §7.1 |
| D6 | Colonnes et bibliothèques, à format égal | §2.5 ; §5 |
| D7 | Conceptions publiées et propres | §2.4 ; §6.2 |
| D8 | Gammes uniformes et panachées | §2.4 ; §5.2 (scénario optimisé) ; §7.1 (gammes mixtes) |
| D9 | 230 V accepté | §3.7 ; variante sans 230 V chiffrée |
| D10 | Occasion en variante | §4.1 ; colonne « AVR occasion » ; §8.3 |
| D11 | Sourcing hors UE en variante | §8.3 (douane, délais) |
| D12 | Kit de mesure complet | §2.6 ; inclus dans tous les totaux, sauf l'A-PC (UMIK-1 seul) |
| D13 | PC de bureau, champ proche < 1 m | §4.3 |
| D14 | Peinture, vinyle, placage | §8.1 ; [C3 §2] |
| D15 | Chemin d'évolution chiffré | §7.3 |
| D16 | Correction de pièce comparée | §4.1 |
| D17 | Pas de limite de taille ni de bruit | caissons reflex de 150 L (§6.2) |
| D18 | Traitement acoustique en option | §6.4 |
| D19 | Temps non valorisé | heures indiquées, jamais converties en euros |
| D20 | Markdown + page HTML privée | ce fichier + page HTML privée |

## Annexe B. Index des rapports de l'étude

| Code | Fichier | Objet |
|---|---|---|
| R1 | 01-recherches/R1-fondamentaux-roles-placement.md | rôles, angles, caissons, niveaux |
| R2 | 01-recherches/R2-conception-mecanique-acoustique.md | Thiele-Small, charges, coffrets, logiciels |
| R3 | 01-recherches/R3-electronique-filtrage-amplification-decodage.md | filtres, amplis, DSP, décodage |
| R4 | 01-recherches/R4-electronique-faire-acheter-recuperer.md | verdicts bloc par bloc |
| R5 | 01-recherches/R5-marche-commerce.md | AVR, enceintes, barres de son, PC |
| R6 | 01-recherches/R6-referentiel-diy-positionnement.md | ratios DIY/commerce, mesures publiées |
| R7 | 01-recherches/R7-leviers-reduction-couts.md | sourcing, douane, économies |
| R8 | 01-recherches/R8-base-prix-bom.md | base de prix des composants |
| C1 | 01-recherches/C1-conceptions-publiees-format-egal.md | kits publiés, colonnes ou bibliothèques |
| C2 | 01-recherches/C2-avr-processeurs-correction.md | AVR, processeurs, correction de pièce, occasion |
| C3 | 01-recherches/C3-pose-hauteurs-finitions-traitement.md | hauteurs, finitions, traitement, bois |
| C4 | 01-recherches/C4-verifications-techniques-caissons-spl.md | impédance, sensibilité, SPL, caissons |
| C5 | 01-recherches/C5-pc-champ-proche-sourcing-230v.md | PC de bureau, hors UE, 230 V |
| S1v2 | 02-synthese/S1v2-modele-financier-sensibilite.md (+ S1v2-modele-couts.csv) | modèle de coûts de référence |
| S2 | 02-synthese/S2-critique-completude.md | critique, corrections, vérifications V1-V13 |

## Annexe C. Sources primaires principales

Consultées en novembre-décembre 2026 ; le détail et les dates figurent dans les rapports cités.

**Normes, guides et réglementation**

- Dolby, guides de placement Atmos (dont le guide 7.1.4 : dolby.com/siteassets/… 7_1_4_overhead_speaker_setup.pdf) [R1]
- ITU-R BS.775-3, disposition multicanale de référence (itu.int) [R1]
- Microsoft Learn, *Spatial sound* : https://learn.microsoft.com/windows/win32/coreaudio/spatial-sound [C5]
- EUR-Lex, directive 2014/35/UE « basse tension » : https://eur-lex.europa.eu/eli/dir/2014/35/oj [C5]
- douane.gouv.fr, petits colis et droit forfaitaire de 3 € ; Commission européenne, communiqué sur le droit de 3 € [C5 ; R7]

**Études et mesures**

- T. Welti, *Subwoofers: optimum number and locations* (Harman) : https://www.harman.com/Documents/multsubs.pdf [R1]
- Audio Science Review, test du Denon AVR-X3900H [R5 ; C2]
- Erin's Audio Corner, mesures d'enceintes DIY et du commerce [R6]
- HCFR, fil de la colonne H218 [C1]

**Prix qui pèsent dans les totaux** (consultés le 04/12/2026 ; URL reprises de S1v2, section Sources)

- Denon X3900H 1 499 €, X4800H 2 049 €, X6800H 3 700 € : https://www.denon.com/fr-fr/product/x-series-av-receivers/avc-x3900h/AVCX3900H.html ; https://www.denon.com/fr-fr/product/av-receivers/avc-x4800h/AVCX4800H.html ; https://www.denon.com/fr-fr/product/av-receivers/avc-x6800h/AVCX6800H.html ; manuels : https://manuals.denon.com/AVCX3700H/EU/EN/RQIFSYwxiobdpg.php [C2]
- LDLC, X1800H 649 € : https://www.ldlc.com/fiche/PB00727550.html ; X2900H 990 € : https://www.ldlc.com/fiche/PB00745676.html ; Logitech Z906 : https://www.ldlc.com/fiche/PB00113078.html [C2 ; C5]
- miniDSP Flex HT+ 1 099 € : https://coolkidsaudio.com/en/products/minidsp-flex-ht-plus ; Tonewinner AT-200 1 190 € : https://www.audiophonics.fr/fr/dsp-processeurs-av/tonewinner-at-200-processeur-audio-video-preamplificateur-home-cinema-dolby-atmos-13-canaux-724-p-18282.html [C2 ; S2]
- Dirac Live 319 / 269 € : https://www.hifiklubben.de/dirac-live-art-license-upgrade-modul/diracart/ ; lot 628,95 € : https://videosell.de/products/dirac-live-pacchetto-room-correction-bass-control [C2]
- DATS V3 159,90 € : https://www.audiophonics.fr/fr/micros-de-mesure/dayton-audio-dats-v3-testeur-de-haut-parleur-p-14039.html ; UMIK-1 109 € : https://www.audiophonics.fr/fr/micros-de-mesure/minidsp-umik-1-micro-de-mesure-usb-omnidirectionnel-a-faible-bruit-p-8269.html ; Wondom GAB8 79 € : https://www.audiophonics.fr/fr/modules-amplificateurs/wondom-gab8-p-18755.html [S1v2 ; S2]
- KEF Q3 Meta 698 € : https://fr.kef.com/products/q3-meta ; Polk XT20 / XT60 : https://www.kirstein.de/fr/HiFi/Enceintes-HiFi/Polk-Audio-Monitor-XT20.html [S1v2 ; S2 V12]
- Soundimports (HP SB Acoustics, Dayton, Satori ; SAM-300D ; Hypex) : https://www.soundimports.eu/en/audio-components/ [R8 ; S2]
- Jantzen Audio (diy-kits) ; Lautsprechershop (base des kits) [C1]
- MDF 25 mm (Castorama, 87,90 €) : https://www.castorama.fr/panneau-medium-244-x-122-cm-ep-25-mm-vendu-au-panneau-/3663602839682_CAFR.prd ; MDF 18 mm (Brico Dépôt, 49,90 €) : https://www.bricodepot.fr/p/3663602839613/panneau-de-fibres-de-bois-mdf-l-2-44-m-x-l-1-22-m-x-ep-18-mm ; autres panneaux et finitions (Leroy Merlin) [C3]
- Thomann : HP encastrables, câble FRNC, tissus acoustiques [C3]

**Sources bloquées ou non lues** : Mr Bricolage (erreur 403, MDF 22 mm) ; tarifs de découpe de Leroy Merlin et de Brico Dépôt, non publiés [C3 §4.3].
