# R4 — Électronique : faire soi-même, acheter tout fait, acheter en kit ou récupérer

*Rapport intermédiaire de l'étude de faisabilité « Système d'enceintes home-cinéma DIY » (branche A active/préamplifiée avec usage PC ; branche B kit passif pour ampli A/V externe). Rédigé et sources consultées le 4 décembre 2026. Prix en euros TTC, marché France/UE, port signalé à part. Toute valeur non sourcée est marquée « estimation ». Ce rapport s'appuie sur R3 (fonctionnement des blocs) et reprend, en les citant, quelques chiffres de R3, R5 et R7.*

*Limite de méthode : le quota de recherches web de la session était épuisé au début de cette section. Les données viennent donc de pages primaires lues directement (WebFetch, et Playwright pour les pages dynamiques) : JLCPCB, PCBWay, Aisler, Audiophonics, Soundimports, Digi-Key, Texas Instruments, Elliott Sound Products, Neurochrome, HifiShark. Certains points n'ont pas pu être recoupés (voir « Hypothèses et incertitudes »).*

---

## Résumé (≤ 10 lignes)

1. **Le DIY électronique fait gagner de l'argent à un seul niveau : l'assemblage de modules du commerce** (ampli, DSP, alimentation, protection) dans un boîtier, et le **câblage des filtres passifs**. La conception d'un PCB (KiCad) ne fait presque jamais économiser : un ampli TPA3255 fabriqué et assemblé par JLCPCB revient à environ **30-35 € la carte par 10** (estimation), autant qu'une carte chinoise finie (24-42 €), sans compter 40-150 h de conception.
2. **Fabrication PCB** : JLCPCB 2-4 $ les 5 cartes ≤ 100 × 100 mm, port UPS DDP environ 25 $ ; PCBWay 5 $ les 10 cartes, assemblage à partir de 29 $ ; Aisler (Allemagne, port gratuit, TVA incluse dans l'UE) 12 € + 0,067 €/cm² par carte HT, par 3, soit **≈ 38 € TTC** pour 3 cartes de 10 × 10 cm.
3. **Filtre passif** (branche B) : le câblage DIY est la norme et fait économiser la main-d'œuvre. Les filtres « génériques » tout faits (Dayton XO2W, 34 € ; Monacor DN-1218P, 58 €) ne sont pas calculés pour les HP réels. La récupération ne sert à rien.
4. **Ampli multicanal** (branche A) : modules 7-10 canaux à 79-149 € (Wondom GAB8, Dayton SAB-1060 avec entrée USB 7.1) ; montage TPA3255 de 7 canaux 230-400 € (estimation). Mais **un AVR 7.1 d'occasion (2013-2015) se négocie 110-200 €** (médianes HifiShark) avec entrée HDMI, bass management, correction de pièce et 7 amplis : c'est l'option la moins chère de toutes.
5. **Ampli caisson** : plaque du commerce 259-369 € ; assemblage DIY (TPA3255 mono + ADAU1701 + alimentation) 110-230 € (estimation), avec du 230 V dans le caisson ; ampli pro d'occasion 190 €.
6. **DSP** : acheter (ADAU1701 à 20-23 €, ADAU1452 à 85 €, miniDSP 2x4 HD à 239-279 €). **Décodage Dolby/DTS** : impossible en DIY ; acheter ou récupérer un AVR. **Alimentation** : module certifié (Mean Well 40-50 €) ou bloc externe, jamais de conception. **Protection** : modules à 9-25 €.

---

## 0. Grille de lecture : quatre façons d'obtenir un bloc électronique

| Option | Ce qu'on fait soi-même | Ce qu'on achète | Compétence requise | Risque principal |
|---|---|---|---|---|
| **DIY complet — ingénierie PCB** | schéma, choix des composants, routage KiCad, plans de masse, CEM, thermique, tests, mise au point | PCB nu ou assemblé (JLCPCB, PCBWay, Aisler), composants | électronique analogique, numérique et de puissance ; instruments de mesure (oscilloscope) | carte qui ne marche pas du premier coup (2-3 révisions), oscillation, surchauffe, bruit |
| **DIY — assemblage simple** | soudure de composants sur un **PCB existant** (traversants, ou CMS faciles), ou câblage de modules finis dans un boîtier | PCB d'un concepteur reconnu (ESP, Neurochrome…), kit complet, ou modules | soudure soignée, lecture d'un schéma, multimètre | erreur de câblage, soudure froide, **230 V** si l'alimentation est intégrée |
| **Kit** | assemblage selon une notice, parfois des réglages | tout le matériel d'un projet (PCB + composants, ou modules + boîtier) | assemblage simple | faible si le kit est sérieux |
| **Module tout fait** | branchement (connecteurs, câbles), éventuellement programmation (DSP) | carte finie, testée | câblage, logiciel (SigmaStudio, plugins) | qualité variable des cartes chinoises |
| **Récupération / occasion** | test, éventuellement réparation | appareil d'occasion (AVR, ampli, plaque) | savoir tester un appareil | panne cachée, pas de garantie |

**Repère pour le porteur du projet** : il sait concevoir un PCB sous KiCad, mais ne maîtrise pas l'électronique audio. Or la **difficulté d'un PCB audio n'est pas le routage** : c'est le choix des composants, la gestion des masses (bruit), la boucle de puissance d'un classe D (CEM, oscillation), la dissipation thermique et la mise au point avec des instruments. Savoir router ne suffit pas. C'est la raison principale des conclusions de ce rapport.

---

## 1. Fabrication de PCB : prix réels et seuils

### 1.1 Prix des fabricants (relevés le 04/12/2026)

| Fabricant | Prix PCB nu (2 couches) | Assemblage CMS | Port vers la France | TVA / douane | Délai |
|---|---|---|---|---|---|
| **JLCPCB** (Chine) | « From $2.00 / 5 pcs » (page d'accueil). Devis en ligne par défaut (100 × 100 mm, 5 cartes, 2 couches, 1,6 mm) : **4,00 $** prix web, **2,00 $** via l'application de bureau | à partir de 8 $ (« From $8.00 ») ; détail au §1.2 | estimation du devis : **25,51 $** en UPS Express Saver **DDP** (droits payés), 2-4 jours, colis de 0,29 kg (destination par défaut du devis, non vérifiée pour la France) | DDP : taxes prépayées à la commande. Règle UE depuis le 01/07/2026 : droit forfaitaire de 3 € par catégorie d'article pour les colis de 150 € ou moins, plus 2 € de frais depuis le 01/11/2026 (repris de R7) | 24 h à 2 jours de fabrication (+7,60 $ pour 24 h) |
| **PCBWay** (Chine) | « **From $5/10pcs** », 1-2 couches, 100 × 100 mm, 24 h | « From $29 » ; promotion « **$29 in total for 1-20pcs assembly** », port gratuit | non affiché (guide de port) | idem Chine | 24 h |
| **Aisler** (Allemagne) | **12 € + 0,067 €/cm² × quantité** (HT), quantité par multiple de 3 (2 couches HASL « Budget ») ; 4 couches ENIG Budget : 14 € + 0,13 €/cm² × quantité ; « à partir de 14,20 € » | formule à tâches, prix sur calculateur ; composants fournis par le client : 15 € par référence | **gratuit** (Deutsche Post Großbrief ou DHL Warenpost, sans suivi) ; UE 4-14 jours ouvrés en Warenpost | **TVA incluse** au paiement dans l'UE, pas de douane | fabrication « en un jour ouvré » ; assemblage en 6 jours ouvrés |

Sources : jlcpcb.com et cart.jlcpcb.com/quote (lecture Playwright) ; pcbway.com ; aisler.net et community.aisler.net (« Our simple pricing », « A quick primer about shipping »).

### 1.2 Grille d'assemblage JLCPCB (Economic PCBA, en $)

| Poste | Prix |
|---|---|
| Frais de mise en route (setup) | **8,18 $** par commande (Standard : 25,56 $ simple face) |
| Pochoir (stencil) | 1,53 $ |
| Placement CMS | 0,0016 $ par point de soudure |
| « Pre-reflow soldering » | 0,016 $ par point (poste listé tel quel par JLCPCB) |
| Soudure manuelle (traversants) | 0,0164 $ par point (jusqu'à 10 000) + 3,58 $ de main-d'œuvre par commande |
| Chargement de bobine pour un composant « étendu » (hors catalogue de base) | **3,07 $ par référence** |
| Confirmation du placement | 0,45 $ |

Source : JLCPCB, « PCB Assembly Price » (help/article/pcb-assembly-price), 04/12/2026. JLCPCB précise que les prix varient avec le taux de change.

**Lecture pratique** : le coût fixe d'un assemblage JLCPCB est faible (≈ 10 $), mais **chaque composant « étendu » coûte 3,07 $ de chargement**. Une carte audio typique en compte 5 à 15 (puce d'ampli, CAN/CNA, régulateurs, selfs particulières) : 15-45 $ par commande, quel que soit le nombre de cartes. C'est ce poste, plus les composants eux-mêmes, qui fixe le prix, pas le PCB nu.

### 1.3 Exemples chiffrés (calculs à partir des grilles ; TTC = HT × 1,2)

| Carte | Aisler, 3 cartes | Aisler, 12 cartes | JLCPCB, 5 cartes (estimation) |
|---|---|---|---|
| 5 × 7 cm (petit module : protection, distribution d'alimentation) | 19,04 € HT = **22,85 € TTC** | 12 + 35 × 0,067 × 12 = 40,14 € HT = 48,17 € TTC | 2-4 $ + port ≈ **20-30 $** |
| 10 × 10 cm (ampli 2 canaux, DSP) | 32,10 € HT = **38,52 € TTC** | 92,40 € HT = 110,88 € TTC | 2-4 $ + port ≈ **20-30 $** |
| 15 × 10 cm (filtre passif 2 voies sur PCB) | 42,15 € HT = **50,58 € TTC** | 132,60 € HT = 159,12 € TTC | au-delà de 100 × 100 mm, plus de prix promotionnel : **8-20 $** + port (estimation) |
| 10 × 10 cm, **4 couches** ENIG (DSP, convertisseurs) | 14 + 0,13 × 100 × 3 = 53 € HT = **63,60 € TTC** | — | 10-30 $ + port (estimation) |
| Pochoir d'une face, 100 cm² (Aisler) | 5 + 100 × 0,095 = 14,50 € HT = 17,40 € TTC | — | 1,53 $ (avec assemblage) |

**Ce qu'il faut retenir** : le PCB nu est quasi gratuit en Chine (2-5 $) mais le port coûte 15-30 $. Aisler est plus cher à la carte, mais sans frais de port ni surprise de TVA, et il devient compétitif pour les petites cartes en petite quantité. **Un prototype coûte 20-60 € tout compris** (estimation) ; il faut en général **2-3 révisions** avant une carte audio de puissance fiable (estimation, pratique courante).

### 1.4 Le vrai coût d'une carte : exemple d'un ampli stéréo TPA3255 conçu soi-même

Calcul d'ordre de grandeur pour **10 cartes** assemblées par JLCPCB (estimation, hypothèses détaillées) :

| Poste | Hypothèse | Coût (10 cartes) |
|---|---|---|
| PCB 2 couches, cuivre 2 oz (puissance) | prix hors promotion | 15-30 $ |
| Mise en route, pochoir, confirmation | 8,18 + 1,53 + 0,45 | 10 $ |
| Placement CMS + « pre-reflow » | 250 points/carte × 10 × (0,0016 + 0,016) | 44 $ |
| Chargement des composants étendus | 8 références × 3,07 | 25 $ |
| Soudure des traversants (selfs, condensateurs, borniers) | 40 points/carte × 10 × 0,0164 + 3,58 | 10 $ |
| Puce TPA3255 | Digi-Key : **7,17 € pièce, 5,54 € par 10** (prix affichés, probablement HT) | ≈ 60-70 € |
| Selfs de sortie (4 par carte), condensateurs, résistances, connecteurs | estimation | 100-150 € |
| Port DDP | devis JLCPCB | 25 $ |
| **Total** | | **≈ 280-360 €, soit 28-36 € par carte** |

Comparaison avec les cartes finies (R3 et relevés Audiophonics) :

| Carte TPA3255 finie | Prix |
|---|---|
| Cartes chinoises « 2 × 300 W » (eBay, Fruugo, R3) | 24-42 € port compris |
| Audiophonics TPA3255 (R3) | 49,90 € |
| 3e Audio 260-2-29A PFFB (TPA3255 avec contre-réaction après filtre, 2 × 260 W / 4 Ω) | 124,90 € |
| Wondom AAM8 (2 puces, R3) | 89 € |

**Conclusion** : à 10 exemplaires, la carte « maison » coûte **autant qu'une carte chinoise finie**. Elle ne la bat que si elle intègre plusieurs fonctions qu'aucun module ne réunit (par exemple 8 canaux + DSP + protection sur une seule carte), ou à partir de plusieurs dizaines d'exemplaires. Il faut ajouter **40-150 h de conception et de mise au point** (estimation) et un oscilloscope si l'on n'en a pas.

### 1.5 Seuils de rentabilité de l'ingénierie PCB (estimation)

| Type de carte | Temps de conception et mise au point (estimation) | Prototypes | Module équivalent du commerce | Seuil où le DIY devient moins cher (hors temps) |
|---|---|---|---|---|
| **Carte passive** (support de filtre, répartition, borniers) | 3-10 h | 1 itération, 20-50 € | plaque de prototypage 7-13 € (Audikom PCB01-03) ; câblage « en l'air » gratuit | **jamais nécessaire** ; utile pour la propreté et la répétabilité au-delà de 6-10 filtres identiques |
| **Carte simple de commande** (temporisation, protection, soft-start, mise en veille, déclenchement 12 V) | 10-30 h | 1-2 itérations, 20-60 € | 9-46 € (modules Audiophonics) | rarement : le module coûte moins que deux prototypes |
| **Ampli classe D** (TPA3116, TPA3255) | 40-100 h ; boucle de puissance, selfs, thermique, CEM | 2-3 itérations, 60-200 € | 12-50 € | à partir de quelques dizaines d'exemplaires ; **non rentable** pour un home-cinéma |
| **DSP multicanal** (ADAU1452 + CAN/CNA, 4 couches) | 60-150 h ; horloges, mélange analogique/numérique, programmation | 2-3 itérations, 100-300 € | carte ADAU1452 + CS42448 chinoise ≈ 70 £ (R3) ; TinySine TSA1452B 84,90 € ; miniDSP C-DSP 8x12 V2 594,15 € | concurrence possible avec un miniDSP 8 canaux (BOM ≈ 50-90 €/carte, estimation), mais **pas avec les cartes chinoises** |
| **Alimentation à découpage secteur** | — | — | Mean Well 40-50 € | **à proscrire** (sécurité 230 V, CEM, conformité) |

Hypothèses : prix ADAU1452WBCPZ **17,86 €** et ADAU1701JSTZ **13,11 €** chez Digi-Key France (affichés, probablement HT) ; TPA3116D2 2,83 € (1 pièce) / 2,13 € (10).

**Quand l'ingénierie PCB a du sens malgré tout** : (1) le plaisir d'apprendre, assumé comme tel ; (2) l'intégration : une seule carte par enceinte active (ampli + DSP + protection + alimentation BT) qui simplifie le câblage et l'encombrement ; (3) une fonction introuvable (par exemple une carte de distribution 12 V/déclenchement pour 8 amplis). Dans tous ces cas, il vaut mieux **partir d'une conception publiée** (note d'application TI, conception open source) que d'une feuille blanche.

---

## 2. Bloc par bloc

### 2.1 Filtre passif (crossover) — branche B surtout

Rappel (R3) : 6-8 composants pour un satellite 2 voies, 10-15 pour une frontale 2 voies, 14-25 pour un 3 voies ; composants 12-250 € par filtre selon la gamme ; 11 filtres pour un 7.1.4.

| Option | Description | Coût par filtre 2 voies | Coût pour 11 filtres (7.1.4) | Commentaire |
|---|---|---|---|---|
| **DIY complet** (conception + câblage) | simulation VituixCAD sur mesures, choix des valeurs, câblage sur plaque | composants 25-120 € (R3) + support 0-13 € | 150-1 300 € (R3) + 0-140 € de supports | la conception demande micro de mesure et méthode (R2). C'est le cœur de la valeur d'une enceinte DIY |
| **DIY assemblage d'une conception publiée** (kit HP + schéma d'un concepteur) | on achète les composants listés et on les câble | identique (composants) | identique | **option la plus sûre** : le filtre a été mesuré sur les HP réels (R6) |
| **Kit de filtre** (composants vendus avec le kit d'enceinte) | idem, composants regroupés par le vendeur | composants + marge du kit (non relevé) | — | pratique ; prix rarement détaillés |
| **Support PCB dédié** | plaque de prototypage Audikom PCB01 10 × 15 cm **6,99 €**, PCB03 12 × 20 cm **8,50 €**, PCB02 17 × 22 cm **13,00 €** ; plaque 30 × 2 bornes 12,90 € ; bornes à souder 2,30-2,50 € | 7-13 € | 77-143 € | propreté et tenue mécanique ; un PCB sur mesure (Aisler 15 × 10 cm : 50,58 € les 3, 159,12 € les 12) se justifie seulement pour de nombreux filtres identiques |
| **Module tout fait générique** | Dayton XO2W (LR2 12 dB/oct, « 2 voies ») **33,90-34,90 €** ; filtres passe-haut ou passe-bas Dayton seuls **14,90-19,90 €** ; Dayton XO3W 3 voies **64,90 €** ; Monacor DN-1218P 2 voies 8 Ω **57,90 €** | 34-58 € | 370-640 € | **non adapté aux HP réels** : fréquence et pente théoriques sur une impédance « 4 ou 8 Ω » nominale, sans atténuation du tweeter ni correction. Utile seulement pour un essai rapide ou un caisson passif de sono |
| **Récupération** | filtres de vieilles enceintes | 0 € | — | **inutile** : valeurs calculées pour d'autres HP ; électrolytiques vieillis. On peut récupérer quelques selfs à air (à mesurer au LCR-mètre) |

Sources : catalogue Audiophonics « Filtres Haut-Parleurs », 04/12/2026 ; R3 §1.

**Temps** (estimation) : 1-2 h de câblage par filtre 2 voies, 2-4 h par 3 voies ; 12-25 h pour un 7.1.4. Mesure des composants au LCR-mètre et appairage G/D recommandés (R3).

**Risques** : faibles. Erreur de valeur ou de polarité → mauvaise tonalité, rarement destructif. Le seul cas destructif est l'oubli ou l'inversion du condensateur du tweeter.

**Conclusion du bloc** : **le DIY est ici la règle et il économise vraiment**. Il n'y a pas d'alternative commerciale valable (un filtre « sur mesure » fabriqué par un tiers n'existe que dans les kits). L'économie ne vient pas d'un composant moins cher mais de l'absence de main-d'œuvre et de marge. Le levier coût est le choix de gamme des composants (R3, R7), pas le support. L'ingénierie PCB n'apporte rien sauf de la propreté.

### 2.2 Ampli multicanal — branche A (et appoint en branche B)

Besoin type (R3) : 5 à 7 canaux de 30-100 W en salon, 10-30 W sur PC ; en actif 2 voies, deux fois plus de canaux.

| Option | Exemple | Canaux / puissance | Coût | Ce qu'il reste à faire |
|---|---|---|---|---|
| **DIY ingénierie PCB** | carte TPA3255 conçue soi-même (§1.4) | 2 canaux/carte | 28-36 €/carte par 10 (estimation) + 40-100 h | tout : boîtier, alimentation, protection |
| **DIY assemblage de modules** (7 canaux) | 4 cartes TPA3255 chinoises (24-42 €) + alimentation Mean Well LRS-350-48 (**39,90 €**) + boîtier (40-80 €, estimation) + embase IEC fusible/interrupteur, borniers, câblage (30-55 €, estimation) + temporisation (12,90-24,90 €) | 7 × 80-150 W / 4 Ω (8 canaux disponibles) | **≈ 230-400 €** (estimation) | 8-20 h de montage (estimation) ; 230 V dans le boîtier |
| idem en haut de gamme | 4 × Hypex NC252MP (**259,95 €** chez Soundimports ; 214,83-259,95 € R3) ou 4 × ICEpower 125ASX2 (≈ 105 €, R3), alimentation intégrée | 8 × 120-250 W | 420-1 040 € + boîtier | montage ; 230 V sur chaque module |
| **Kit** | kits complets rares en multicanal ; Audiophonics TA2022 mini-kit + transformateur **155 €** (2 × 90 W) ; Connex CxD500 + SMPS600RXE **199 €** (mono 500 W) ; Hypex NILAI500DIY **999 €** (mono) ; Neurochrome LM3886 Done Right **149 $**, Modulus-86 stéréo **299 $** | 1-2 canaux par kit | 75-500 €/canal | assemblage ; coûteux au canal en multicanal |
| **Kit traversant** (PCB d'un concepteur) | Elliott Sound Products : P3A ampli 60 W/8 Ω **26 $** le PCB, P101 ampli MOSFET 200 W **20 $**, port Europe **24,50 $** par commande | 1 canal par PCB | PCB 20-26 $ + composants + **transformateur, radiateurs, boîtier** (classe AB : 60-150 €/canal tout compris, estimation) | soudure traversante ; réglage du courant de repos ; alimentation linéaire 230 V |
| **Module multicanal tout fait** | **Wondom GAB8** (TPA3244, 10 × 50 W / 4 Ω, **USB-C 7.1**) **79 €** (R3) ; **Dayton SAB-1060** (10 × 60 W / 4 Ω, **USB-C 8 canaux 24/96** + 4 entrées analogiques, 7.3, sans DSP) **149 €** + bloc 24 V 5 A **23,91 €** | 7.1 à 7.3 | **105-180 €** avec l'alimentation | boîtier, câblage HP ; **pas de bass management** (à faire dans le PC) ; le SAB-1060 vise la simulation automobile (SimHub) et est en « derniers articles » |
| **Ampli fini du commerce** | ampli stéréo classe D 2 × 100 W (Son-Vidéo, R5) **149 €** ; Emotiva BasX A7 (7 × 90 W) **899 £** (R3) | 2 à 7 | 149 €/2 canaux ; ≈ 1 000 €/7 canaux | rien |
| **Récupération / occasion** | **AVR 7.1 d'occasion** utilisé comme ampli (et décodeur, voir §2.6) : Denon AVR-X1000 **110 €**, Yamaha RX-V673 **125 €**, Denon AVR-X2000 **150 €**, RX-V675 **150 €**, AVR-X1200W **180 €**, Onkyo TX-NR646 **185 €**, AVR-X2100W **200 €** (médianes HifiShark 2026, prix demandés) ; ampli de puissance 5 canaux Rotel RMB-1075 **612 €**, Emotiva XPA-5 **699 €** | 7 × 80-100 W annoncés | **110-200 €** | tester ; aucune garantie |

Sources : catalogue Audiophonics « Modules amplificateurs », « Softstart & Protection », « Alimentations SMPS », fiche SAB-1060 ; Soundimports ; Neurochrome ; sound-au.com/pcb/pricelist.html ; HifiShark (pages modèle, lues via Playwright) ; R3, R5.

**Point clé — l'AVR d'occasion en branche A** : un ampli-tuner 7.1 de 2013-2015 accepte le **LPCM 7.1 du PC par HDMI**, fait le **bass management** (le point le plus souvent oublié d'un 5.1 PC DIY, R3 §4.1), la correction de pièce (Audyssey, YPAO) et amplifie 7 canaux, **pour 110-200 €**. Aucun montage DIY ne fait autant à ce prix. Ses limites : encombrement d'un AVR, consommation en veille, pas d'Atmos sur la plupart des modèles de cette époque, et une proximité de « kit passif + AVR » (orientation 3) plus que de « système préamplifié » au sens strict. Ce rapport ne tranche pas (règle 4 du cadrage) ; il signale que l'option existe et pèse sur le calcul.

**Risques du DIY** :
- **230 V** dès qu'une alimentation « open frame » ou un module à alimentation intégrée est dans le boîtier (R3 §6) : embase IEC à fusible, terre du châssis, capots. Avec un bloc externe certifié (24 ou 48 V), pas de 230 V à manipuler.
- **Classe D en pont (BTL)** : ne jamais relier les bornes « − » entre elles ni à la masse (R3 §3.1). Piège classique d'un montage multicanal (câble commun, mesure à l'oscilloscope).
- **Qualité des cartes chinoises** : dispersion des composants (selfs sous-dimensionnées, condensateurs d'origine douteuse), puissances annoncées fantaisistes (R3). Préférer les marques suivies (Wondom/Sure, 3e Audio, Fosi, Audiophonics), qui coûtent 10-30 € de plus.
- **Fiabilité** : un module bien refroidi et sous-utilisé (home-cinéma = puissance moyenne faible) dure longtemps ; les pannes viennent surtout des connexions et des alimentations bas de gamme (estimation).

**Conclusion du bloc** : le DIY économise **par l'assemblage de modules** (≈ 230-400 € pour 7 canaux TPA3255 contre ≈ 1 000 € pour un ampli 7 canaux de marque). Les modules USB 10 canaux (79-149 €) sont encore moins chers pour un usage PC. L'ingénierie PCB ne fait rien gagner. **L'AVR d'occasion à 110-200 € reste l'option la moins chère** si l'on accepte un appareil du commerce. Un ampli classe AB en kit traversant coûte plus cher au canal et n'apporte rien de mesurable en home-cinéma (estimation).

### 2.3 Ampli de caisson

Besoin (R3) : 250-700 W pour viser 110-115 dB ; filtre passe-bas, phase, mise en veille ; en branche B, le passe-bas est fait par l'AVR.

| Option | Composition | Coût | Commentaire |
|---|---|---|---|
| **DIY ingénierie PCB** | carte TPA3255 en PBTL (mono) + DSP + alimentation sur une carte | non rentable (§1.5) | — |
| **DIY assemblage de modules** | 1 carte TPA3255 mono PBTL (cartes chinoises 25-40 €, estimation ; ou 3e Audio 480-1-29A **129 €**, 480 W / 2 Ω) + DSP Wondom ADAU1701 **19,90 €** (ou TinySine TSA1701 **22,90 €**) + programmateur ICP5 **24,61 €** (une seule fois) + Mean Well LRS-350-48 **39,90 €** + embase, boîtier ou plaque alu, potentiomètres (25-45 €, estimation) | **≈ 110-230 €** (estimation) | 300 W environ sous 4 Ω en PBTL à 48 V (estimation à partir des données TI : 600 W / 2 Ω à 10 % THD) ; 230 V dans le caisson, ou alimentation déportée dans un boîtier séparé |
| idem, bas de gamme | Audiophonics « Module Subwoofer TPA3116 1 × 50 W » **19,90 €** ; module 2.1 TPA3118 60 W + 2 × 30 W **49,89 €** | 20-50 € + alimentation | **PC seulement** (petit caisson, faible niveau) |
| **Kit** | Atohm Eurus SWB-X (kit caisson actif complet, module S250) **780 €** ; Atohm Rafale SL1-25 **719 €** | 700-1 500 € (caisson complet) | voir R6 ; prix du caisson entier |
| **Plaque toute faite** | Dayton SPA100-D **149 €** (100 W) ; SPA300-D **239,91 €** ; Monacor SAM-200D **259 €** ; SAM-300D **309,30 €** (192-250 € ailleurs, R3) ; Dayton SPA250DSP **369 €** ; Atohm S250-MK2-X (ICEpower) **380 €**, S500-MK2-X **550 €** ; miniDSP PWR-ICE250 **543,20 €** (en promotion, 679 €) ; Dayton SPA1000 **699 €** | 149-699 € | intégration propre, **230 V déjà traité par le fabricant** (marquage CE) |
| **Ampli « pro »** | Behringer NX3000D (2 canaux + DSP) **315 €** pour 2 caissons (R7) | 158 €/caisson | ventilateur ; boîtier à part |
| **Récupération / occasion** | ampli pro d'occasion Yamaha P2500S **190 €** (médiane HifiShark) ; plaque d'un caisson du commerce en panne de HP (non relevé) ; AVR d'occasion en pont (non conseillé : pas de passe-bas, puissance insuffisante) | 150-250 € | ampli pro : bruit de ventilateur, pas de filtre (à faire dans l'AVR ou un DSP) |

Sources : Audiophonics « Modules Subwoofer », « Modules DSP », « Kits Enceintes DIY », 04/12/2026 ; R3, R7 ; HifiShark.

**Conclusion du bloc** : l'assemblage DIY économise **≈ 100-150 € par caisson** face à une plaque de 259-369 €, au prix d'un montage 230 V dans un caisson qui vibre (fixations, capot, fil de terre) et d'une programmation DSP. Pour **deux caissons**, l'ampli pro (315 € neuf, 190 € d'occasion) est aussi économique sans aucun risque secteur. La plaque toute faite reste l'option « zéro risque » ; c'est le bloc où la différence entre DIY et achat est la plus faible en valeur relative.

### 2.4 DSP (filtrage actif, bass management, correction)

| Option | Exemple | Coût | Commentaire |
|---|---|---|---|
| **DIY ingénierie PCB** | carte ADAU1452 + CS42448 (6 entrées / 8 sorties), 4 couches | puce ADAU1452 17,86 € (Digi-Key, HT probable) ; BOM ≈ 50-90 €/carte + prototypes 100-300 € + 60-150 h (estimation) | mixte analogique-numérique, horloges, programmation SigmaStudio : **projet d'électronicien confirmé**. Conceptions ouvertes existantes (freeDSP Aurora : site du distributeur inaccessible, voir « Sources bloquées ») |
| **Module tout fait** — 2 voies / 2.1 | Wondom ADAU1701 **19,90 €** (31,90 € avec carte RCA) ; TinySine TSA1701 **22,90 €** ; York DSP 2x2 ADAU1701 **89 €** ; + programmateur ICP5 **24,61 €** (Audiophonics) ou **29,95 €** (Soundimports) | 45-115 € | SigmaStudio (Windows) ; ADAU1701 suffisant pour une enceinte 2 voies ou un caisson |
| Module tout fait — multicanal ou plus puissant | TinySine TSA1452B ADAU1452 **84,90 €** ; York 2x4 ADAU1466 **139 €** ; carte ADAU1452 + CS42448 chinoise ≈ 70 £ (R3) | 85-140 € | plus de calcul ; même logiciel |
| Ampli + DSP intégrés | TinySine TSA7802C (TPA3116 + ADAU1701, 2 × 50 W) **49,90 €** ; Wondom JAB4 (4 × 30 W) **54,90 €** ; JAB5 (4 × 100 W) 69,90 € (R3) | 50-70 € | **la brique la plus économique d'une enceinte active 2 voies** (PC, surround, Atmos) |
| **Boîtier fini** | miniDSP 2x4 HD **239-279 €** (R3 ; 269,95 € chez Soundimports) ; miniDSP C-DSP 8x12 V2 **594,15 €** ; Flex HT 662-800 € (R3) ; Hypex FusionAmp (DSP + amplis) 369-789 € | 240-800 € | logiciel simple (plugins), Dirac en option ; aucun montage |
| **Récupération** | **PC** (Equalizer APO, CamillaDSP) : gratuit (R3) ; AVR d'occasion (bass management + correction intégrés) ; miniDSP d'occasion (non relevé) | 0-200 € | le PC suffit pour la branche A « PC » |

**Conclusion du bloc** : **acheter**. Les modules ADAU1701/ADAU1452 coûtent 20-140 €, moins que deux prototypes d'une carte maison. L'apprentissage (SigmaStudio, réglage des gains, sauvegarde du programme en EEPROM) est le vrai coût. Sur PC, le DSP logiciel est gratuit. Le miniDSP se justifie par le gain de temps et la sûreté (pas de programmation bas niveau), pas par la qualité audio.

### 2.5 Alimentation

| Option | Exemple | Coût | Sécurité / conformité |
|---|---|---|---|
| **DIY ingénierie** (alimentation à découpage secteur) | — | — | **à proscrire** : isolement primaire-secondaire, CEM, échauffement ; aucune économie (un module certifié coûte 40-50 €) |
| **DIY assemblage linéaire** | transformateur torique + pont + condensateurs (+ soft-start 14,90-45,90 €) ; LJM « alimentation linéaire et protection » **19,90 €** (carte) ; LHY 8 × 10 000 µF **169 €** la paire | transformateur 300 VA : 50-90 € (estimation) ; total 80-200 € | 230 V au primaire, condensateurs chargés ; utile pour classe AB et IRS2092 symétriques ; lourd |
| **Module « open frame » certifié** | Mean Well LRS-350-24 **49,90 €**, LRS-350-36 **49,90 €**, LRS-350-48 **39,90 €**, LRS-200-36 ; SE-1000-48 **259 €** ; Connex SMPS300RS **85 €** ; SMPS500R ±50 V **105 €** ; Hypex SMPS400 **115 €** ; Connex SMPS2000RxE 224-329 € | 40-330 € | module certifié, mais **câblage 230 V dans le boîtier** à faire selon les règles (R3 §6.1 : embase à fusible, terre, capots) |
| **Bloc externe certifié** | Dayton 24 V 5 A **23,91 €** ; Audiophonics 32 V 10 A ou 48 V 7 A **99 €** | 24-99 € | **le plus sûr** : aucun 230 V dans l'appareil DIY |
| **Module ampli à alimentation intégrée** | ICEpower ASX2, Hypex NC252MP, plaques de caisson | inclus (105-650 €) | 230 V raccordé au module seulement |
| **Récupération** | alimentation ATX de PC (12 V, plusieurs dizaines d'ampères) ; bloc d'ordinateur portable 19-20 V | 0 € | certifiés ; **12 V limite un TPA3116 à ≈ 2 × 15-20 W** et 19-20 V à ≈ 2 × 25-30 W / 4 Ω (estimation, la puissance suit le carré de la tension) : suffisant pour un usage PC |

Sources : Audiophonics « Alimentations SMPS », « Alimentations HiFi », « Softstart & Protection », fiche SAB-1060 ; R3 §6.

**Conclusion du bloc** : **acheter un module ou un bloc certifié**, ou récupérer un bloc de PC portable pour les petits amplis. Le seul « DIY » raisonnable est l'intégration d'un module Mean Well dans un boîtier relié à la terre. Aucune économie possible par la conception, risque maximal.

### 2.6 Décodage et réception multicanal

Rappel (R3 §5) : **Dolby (Digital, TrueHD, Atmos) et DTS (DTS-HD, DTS:X) ne se décodent pas en DIY** ; les puces de décodage ne sont vendues qu'aux licenciés. Seul le **LPCM** (multicanal non compressé, déjà décodé par le PC ou la source) peut être reçu par un montage DIY.

| Option | Exemple | Canaux | Coût | Commentaire |
|---|---|---|---|---|
| **DIY ingénierie** | récepteur HDMI → I2S multicanal sur PCB (puces type ITE ou Lontium, estimation) | LPCM seulement | non chiffré | puces difficiles à sourcer, HDCP, EDID : **sans intérêt** |
| **Module de réception** | extracteur HDMI → I2S / S/PDIF **34,90 €** (puce non communiquée ; passage DTS/AC3 en I2S mentionné, nombre de canaux non indiqué) ; IAN Canada HDMIpi **32,91 €** et modules « LVDS HDMI » LHY 18,90 € (**attention : ce sont des liaisons I2S sur câble HDMI entre appareils audio, pas une réception HDMI vidéo**) ; récepteurs S/PDIF DIR9001 17,90 € (stéréo PCM) | LPCM ; stéréo pour le S/PDIF | 18-35 € | à n'envisager que pour un DSP qui accepte l'I2S 8 canaux ; compatibilité à vérifier au cas par cas |
| **Réception USB intégrée à l'ampli** | Wondom GAB8 (USB 7.1, 79 €) ; Dayton SAB-1060 (USB 8 canaux 24/96, 149 €) ; miniDSP Flex HT (USB/HDMI ARC, LPCM 8 canaux, 662-800 €) | 7.1 LPCM | 79-800 € | **solution DIY la plus simple pour le PC** : le PC décode (lecteur logiciel), l'ampli reçoit 8 canaux |
| **Carte son 7.1** (sortie analogique) | Creative Sound Blaster X4 122-149 € ; ASUS Xonar U7 MKII 88-138 € (49 € d'occasion) ; Behringer UMC1820 169 € (R3) | 7.1 | 49-169 € | vers des amplis à entrées ligne |
| **Décodeur du commerce (neuf)** | AVR 5.1 Denon AVC-S670H **499 €** ; AVR 7.2/5.1.2 Denon AVR-X1800H 589-649 € ; X3900H 1 490 € (+ ampli 149 €) pour le 7.1.4 (R5) ; processeurs miniDSP Flex HT+ **1 099 €** (8 canaux Atmos), Tide16 ≈ 3 500 $ (16 canaux) (R3) | 5.1 → 9.1.6 | 499-3 500 € | **seul moyen d'avoir Atmos/DTS:X** |
| **Récupération / occasion** | AVR non Atmos : Denon AVR-X1000 **110 €**, X2000 **150 €**, X2100W **200 €**, X4000 **275 €** ; AVR Atmos : Onkyo TX-NR646 **185 €** (5.1.2), Marantz SR5011 **300 €**, Denon AVR-X3400H **350 €**, X2700H **400 €** (R7), X3700H **687 €** (R7) (médianes HifiShark 2026, prix demandés, Europe) | 7.1 → 11.2 | 110-690 € | décodeurs sous licence à prix d'occasion ; capacités exactes (Atmos, pré-sorties) **à vérifier modèle par modèle** |

Sources : Audiophonics « Modules Interfaces », fiche « Extracteur HDMI vers I2S / SPDIF » ; HifiShark ; R3, R5, R7.

**Conclusion du bloc** : **aucune économie possible par le DIY**, et pour l'Atmos aucune possibilité technique. En branche A « PC », le décodage est fait par le PC (gratuit) et la réception par l'USB d'un module ampli (79-149 €) ou d'une carte son (49-169 €). Dès qu'il faut Dolby/DTS hors PC, ou de la hauteur (Atmos), il faut **acheter ou récupérer un AVR/processeur**. L'occasion est le seul levier, et il est fort (R7 : −30 à −55 %).

### 2.7 Protection des HP, temporisation, mise sous tension

| Option | Exemple | Coût | Commentaire |
|---|---|---|---|
| **DIY ingénierie** | carte de temporisation + détection de continu (puce UPC1237 ou transistors) + commande 12 V | 10-30 h + 20-60 € de prototypes | possible et formateur ; **aucune économie** |
| **Kit traversant** | ESP P33 « Loudspeaker Protection and Muting » **15 $** le PCB ; ESP P39 soft-start **22 $** la paire de PCB ; port Europe **24,50 $** par commande ; Neurochrome Guardian-86 **99 $**, Intelligent Soft Start **199 $** | 15-22 $ + composants (15-30 €, estimation) + port | conceptions documentées ; plus cher que les modules finis, sauf commande groupée |
| **Module tout fait** | LJM protection stéréo 15 A **8,90 €** ; Audiophonics temporisation + protection V1.1 **12,90 €** ; protection 12 V 30 A **13,90 €** ; 12 V 16 A (paire) **22,90 €** ; soft-start 230 V 15 A **14,90 €** ; modules de commande/temporisation **18,90-30,90 €** ; Connex Power Soft Start V4 **39,90 €** ; Hypex Softstart **45,90 €** | 9-46 € | à vérifier : la plupart des protections à relais sont faites pour des amplis **à masse commune** (classe AB), pas pour des classe D en pont (R3 §6.2) |
| **Intégré** | protections internes des puces (TPA3116 : surtension, surintensité, détection de continu, court-circuit, d'après TI) ; plaques de caisson et AVR | inclus | souvent suffisant pour du classe D intégré ; la temporisation anti-« plop » reste utile avec un DSP |
| **Récupération** | carte de protection d'un vieil ampli | 0 € | peu pratique (tensions de relais, connecteurs) |

Sources : Audiophonics « Softstart & Protection » ; sound-au.com/pcb/pricelist.html ; neurochrome.com ; ti.com (TPA3116D2) ; R3.

**Conclusion du bloc** : **acheter des modules** (9-25 € par ampli stéréo). La conception est un bon exercice d'initiation à KiCad (circuit simple, basse tension, peu de risques), mais elle ne fait rien gagner. Le point technique à vérifier est la compatibilité BTL.

---

## 3. Synthèse : où le DIY économise vraiment

### 3.1 Tableau de décision par bloc

| Bloc | Branche | Option la moins chère | Économie du DIY face à l'achat | Coût en temps / risque du DIY | Verdict |
|---|---|---|---|---|---|
| **Filtre passif** | B (et A en passif) | DIY assemblage | **forte** : pas d'alternative sur mesure ; 0 € de main-d'œuvre | 1-4 h/filtre ; risque faible | **DIY : oui** (assemblage d'une conception mesurée) |
| **Ampli multicanal** | A | **AVR d'occasion** 110-200 € ; puis module USB 10 canaux 105-180 € ; puis assemblage TPA3255 230-400 € | **moyenne à forte** face à un ampli 7 canaux de marque (≈ 1 000 €) ; **nulle** face à un AVR d'occasion | 8-20 h ; 230 V si alimentation intégrée | **assemblage de modules : oui** ; ingénierie PCB : non |
| **Ampli caisson** | A et B | ampli pro d'occasion 190 € (2 caissons) ; assemblage DIY 110-230 € par caisson | **faible à moyenne** : 100-150 €/caisson face à une plaque | 4-10 h ; 230 V dans un caisson qui vibre | **au choix** ; plaque toute faite si l'on veut zéro risque secteur |
| **DSP** | A (et caissons en B) | PC (gratuit) ; module ADAU1701 20-23 € | **nulle** par la conception ; forte par l'achat de modules plutôt qu'un boîtier miniDSP (45-140 € contre 240-600 €) | apprentissage SigmaStudio : 10-30 h (estimation) | **acheter des modules** ; miniDSP si l'on veut gagner du temps |
| **Alimentation** | A | bloc externe ou Mean Well 24-50 € ; récupération de bloc portable | **nulle** | risque 230 V élevé en conception | **acheter** |
| **Décodage / réception** | A et B | PC + USB ; AVR d'occasion | **nulle** (impossible en Dolby/DTS) | — | **acheter ou récupérer** |
| **Protection** | A | module 9-25 € | **nulle** | faible | **acheter** (ou concevoir pour apprendre) |

### 3.2 Exemple : électronique d'un 5.1 actif pour PC (branche A), trois façons de faire (estimation à partir des prix relevés)

| Poste | « Tout module » | « Assemblage TPA3255 » | « Récupération » |
|---|---|---|---|
| Réception + ampli 5-7 canaux | Wondom GAB8 79 € ou Dayton SAB-1060 149 € | 3 cartes TPA3255 75-125 € + carte son 7.1 49-149 € | AVR 7.1 d'occasion 110-150 € (HDMI) |
| Alimentation | bloc 24 V 24-99 € | Mean Well LRS-350-48 39,90 € + embase 10-15 € | incluse |
| Ampli caisson | sortie caisson du module (à amplifier si le niveau le demande) : module 2.1 ou TPA3116 20-50 € | carte PBTL 25-40 € (même alimentation) | sortie pré-ampli vers plaque ou ampli (non inclus) |
| Bass management / DSP | PC (Equalizer APO) 0 € | PC 0 € ou ADAU1701 45 € | inclus (AVR) |
| Boîtier, connectique, protection | 30-60 € | 70-140 € | 0 € |
| **Total électronique** | **≈ 155-310 €** | **≈ 240-470 €** | **≈ 110-150 €** (+ ampli de caisson si caisson passif) |
| Temps (estimation) | 4-8 h | 12-25 h | 1-3 h |

À titre de repère, les systèmes 5.1 PC du commerce et leur prix sont étudiés en R5 ; la comparaison globale est l'objet de S1.

### 3.3 Où le DIY ne fait que coûter du temps ou du risque

1. **Concevoir un PCB d'ampli, de DSP ou d'alimentation** : le prix de revient égale au mieux celui des modules chinois ; 40-150 h et 2-3 prototypes.
2. **Construire une alimentation secteur** : danger, et 40-50 € suffisent pour un module certifié.
3. **Tenter de décoder Dolby/DTS** : impossible (licences).
4. **Récupérer des filtres ou des cartes de protection** dans de vieux appareils : valeurs inadaptées, composants vieillis.
5. **Acheter des filtres génériques « tout faits »** pour des HP réels : économie de temps, mais résultat acoustique incertain ; à réserver à un essai.

### 3.4 Où le DIY économise vraiment

1. **Câbler les filtres passifs** d'une conception publiée et mesurée (branche B).
2. **Assembler des modules** d'ampli, de DSP et d'alimentation dans un boîtier (branche A) : 50-75 % sous un ampli multicanal de marque (estimation à partir des prix du §2.2).
3. **Monter une plaque de caisson** à partir de modules : 100-150 € par caisson (avec précautions 230 V).
4. **Récupérer un AVR d'occasion** comme décodeur, ampli et bass management : c'est le levier le plus fort des deux branches dès qu'il y a du Dolby/DTS ou plus de 5 canaux (R7 : −30 à −55 % ; ici : 110-200 € pour un 7.1 non Atmos).

---

## 4. Risques transverses

| Risque | Où | Gravité | Parade |
|---|---|---|---|
| **Électrocution / incendie (230 V)** | alimentation intégrée, plaque de caisson DIY, classe AB | élevée | bloc externe certifié ; sinon embase IEC à fusible, terre du châssis, capots, serre-câbles, fils sertis (R3 §6) ; contrôle par une personne compétente avant la première mise sous tension (estimation, bonne pratique) |
| **Conformité / assurance** | tout appareil secteur DIY | moyenne | usage personnel : pas de marquage CE exigé, mais responsabilité entière ; revente = mise sur le marché (R3 §6.3) |
| **Destruction de tweeters** | DSP non programmé à la mise sous tension, gains mal réglés, ampli en panne (continu) | moyenne | temporisation, passe-haut programmé en premier, protection ou condensateur de sécurité en série (R3 §6.2) |
| **Bornes « − » reliées (BTL)** | amplis classe D en pont | moyenne (destruction du module) | ne jamais relier les « − » ; masses séparées ; câblage par canal |
| **Ronflette, boucles de masse** | PC + amplis + AVR | faible | alimentation unique, isolateur USB ou ligne (R3) |
| **Qualité aléatoire des cartes chinoises** | modules d'ampli bas de gamme | faible à moyenne | marques suivies, revendeur UE (garantie légale, retour), marge de puissance |
| **Panne d'un appareil d'occasion** | AVR (carte HDMI), plaques | moyenne | test en charge, micro de calibration, adaptateur HDMI pour certains Denon 2020 (R7 §6.3) |
| **Prototype PCB à refaire** | ingénierie PCB | coût et délai | partir d'un schéma de référence ; prévoir 2-3 itérations |
| **Dépassement de temps** | tous les blocs DIY | — | budget en heures explicite (§1.5, §3.2) |

---

## Hypothèses et incertitudes

1. **Recherches limitées** : le quota de recherches web était épuisé ; les prix viennent de pages lues directement le 04/12/2026, sans recoupement systématique entre revendeurs. Les prix Audiophonics sont des prix catalogue TTC (TVA 20 %) ; plusieurs modules y sont en « derniers articles ».
2. **JLCPCB** : le devis par défaut (4 $ web / 2 $ application, port 25,51 $ UPS DDP) a été lu sans saisie de la destination ni du poids : le port vers la France peut différer. Les prix des cartes > 100 × 100 mm, 4 couches et 10 exemplaires sont des **estimations**. Le poste « pre-reflow soldering » à 0,016 $/point est repris tel quel de la grille JLCPCB ; son application exacte n'a pas été vérifiée par un devis réel.
3. **Aisler** : les formules sont des prix HT « informatifs » ; l'exemple de la page Aisler ne correspond pas exactement à sa grille (0,051 contre 0,067 €/cm²). Les montants calculés ici utilisent la grille (hypothèse prudente).
4. **Digi-Key** : prix affichés sans mention explicite HT/TTC (vraisemblablement HT) ; port non relevé.
5. **Calcul du §1.4** (carte TPA3255 à 28-36 €) : nombre de points de soudure, de références étendues et coût des selfs sont des **hypothèses**. L'ordre de grandeur (parité avec une carte finie) est robuste ; le chiffre exact ne l'est pas.
6. **Temps de conception et de montage** : toutes les durées sont des **estimations** d'ordre de grandeur, pour une personne qui sait souder et router un PCB mais débute en électronique audio.
7. **Médianes HifiShark** : prix **demandés** (pas des ventes conclues), Europe entière, 2026. Les capacités des AVR cités (Atmos, DTS:X, pré-sorties) sont rappelées de mémoire et doivent être **vérifiées sur la notice** de chaque modèle avant achat (par exemple : X1200W et TX-NR646 annoncés Atmos 5.1.2 par mise à jour, X1000/X2000/X2100W/X4000 sans Atmos — à confirmer).
8. **Puissance en PBTL et en basse tension** (TPA3255 à 4 Ω en mono, TPA3116 à 12-20 V) : extrapolations à partir des fiches TI, marquées « estimation ».
9. **Compatibilité BTL des modules de protection** : non vérifiée module par module ; à contrôler sur chaque notice.
10. **Extracteur HDMI → I2S à 34,90 €** : nombre de canaux et nature du flux DTS/AC3 (transmis ou décodé) non précisés par le vendeur.
11. Les montants « boîtier », « connectique », « embase » sont des **estimations** ; ils seront remplacés par les prix sourcés de R8 en S1.

---

## Sources (consultées le 04/12/2026)

**Fabrication PCB**
- JLCPCB, page d'accueil (« From $2.00 / 5 pcs », assemblage « From $8.00 ») — https://jlcpcb.com/
- JLCPCB, devis en ligne (lu via Playwright : 4,00 $ web, 2,00 $ application, port 25,51 $ UPS Express Saver DDP) — https://cart.jlcpcb.com/quote
- JLCPCB, « PCB Assembly Price » — https://jlcpcb.com/help/article/pcb-assembly-price
- JLCPCB, « Shipping Methods and Delivery Time » — https://jlcpcb.com/help/article/Shipping-Methods-and-Delivery-Time
- PCBWay, page d'accueil et devis (« From $5/10pcs », « $29 in total for 1-20pcs assembly ») — https://www.pcbway.com/ ; https://www.pcbway.com/pcb_prototype/PCB_Assembly_Price.html
- Aisler, page d'accueil — https://aisler.net/
- Aisler, « Our simple pricing » — https://community.aisler.net/t/our-simple-pricing
- Aisler, « A quick primer about shipping at AISLER » — https://community.aisler.net/t/a-quick-primer-about-shipping-at-aisler/672

**Composants (distributeurs, fabricants)**
- Digi-Key France, TPA3255DDVR (7,17 € / 5,54 € par 10) — https://www.digikey.fr/fr/products/result?keywords=TPA3255DDVR
- Digi-Key France, ADAU1452WBCPZ (17,86 €) — https://www.digikey.fr/fr/products/result?keywords=ADAU1452WBCPZ
- Digi-Key France, ADAU1701JSTZ (13,11 €) — https://www.digikey.fr/fr/products/result?keywords=ADAU1701JSTZ
- Digi-Key France, TPA3116D2DADR (2,83 € / 2,13 €) — https://www.digikey.fr/fr/products/result?keywords=TPA3116D2DADR
- Texas Instruments, TPA3255 (spécifications) — https://www.ti.com/product/TPA3255
- Texas Instruments, TPA3116D2 (spécifications, protections) — https://www.ti.com/product/TPA3116D2

**Modules, kits (revendeurs et concepteurs)**
- Audiophonics, catégorie « Filtres Haut-Parleurs » — https://www.audiophonics.fr/fr/filtres-haut-parleurs-c-528.html
- Audiophonics, « Softstart & Protection » — https://www.audiophonics.fr/fr/softstart-et-protection-c-418.html
- Audiophonics, « Modules amplificateurs » — https://www.audiophonics.fr/fr/modules-amplificateurs-c-415.html
- Audiophonics, « Modules Subwoofer » — https://www.audiophonics.fr/fr/modules-subwoofer-c-222.html
- Audiophonics, « Modules DSP » — https://www.audiophonics.fr/fr/modules-dsp-c-1339.html
- Audiophonics, « Alimentations SMPS » — https://www.audiophonics.fr/fr/alimentations-smps-c-615.html
- Audiophonics, « Alimentations HiFi » — https://www.audiophonics.fr/fr/alimentations-hifi-c-617.html
- Audiophonics, « Modules Interfaces » — https://www.audiophonics.fr/fr/modules-interfaces-c-6273.html
- Audiophonics, « Kits Enceintes DIY » — https://www.audiophonics.fr/fr/kits-enceintes-diy-c-181.html
- Audiophonics, Dayton Audio SAB-1060 — https://www.audiophonics.fr/fr/modules-amplificateurs/dayton-audio-sab-1060-p-22141.html
- Audiophonics, extracteur HDMI vers I2S/SPDIF — https://www.audiophonics.fr/fr/modules-interfaces/interface-digitale-extracteur-hdmi-vers-i2s-spdif-p-13415.html
- Soundimports, résultats « crossover » (miniDSP 2x4 HD 269,95 €, ICP5 29,95 €, Hypex NC252MP 259,95 €) — https://www.soundimports.eu/fr/search/crossover/
- Elliott Sound Products, liste de prix des PCB et port — https://sound-au.com/pcb/pricelist.html
- Neurochrome, catalogue — https://neurochrome.com/collections/all

**Occasion (HifiShark, médianes 2026 des prix demandés, lues via Playwright)**
- Denon AVR-X1000 (110 €) — https://www.hifishark.com/model/denon-avr-x-1000
- Denon AVR-X2000 (150 €) — https://www.hifishark.com/model/denon-avr-x-2000
- Denon AVR-X2100W (200 €) — https://www.hifishark.com/model/denon-avr-x-2100-w
- Denon AVR-X1200W (180 €) — https://www.hifishark.com/model/denon-avr-x-1200-w
- Denon AVR-X4000 (275 €) — https://www.hifishark.com/model/denon-avr-x-4000
- Denon AVR-X3400H (350 €) — https://www.hifishark.com/model/denon-avr-x-3400-h
- Yamaha RX-V673 (125 €) — https://www.hifishark.com/model/yamaha-rx-v-673
- Yamaha RX-V675 (150 €) — https://www.hifishark.com/model/yamaha-rx-v-675
- Onkyo TX-NR646 (185 €) — https://www.hifishark.com/model/onkyo-tx-nr-646
- Marantz SR5011 (300 €) — https://www.hifishark.com/model/marantz-sr-5011
- Rotel RMB-1075 (612 €) — https://www.hifishark.com/model/rotel-rmb-1075
- Emotiva XPA-5 (699 €) — https://www.hifishark.com/model/emotiva-xpa-5
- Yamaha P2500S (190 €) — https://www.hifishark.com/model/yamaha-p-2500-s

**Rapports internes repris**
- R3 — `01-recherches/R3-electronique-filtrage-amplification-decodage.md` (composants de filtres, modules, sécurité 230 V, décodage)
- R5 — `01-recherches/R5-marche-commerce.md` (AVR neufs, ampli d'appoint 149 €)
- R7 — `01-recherches/R7-leviers-reduction-couts.md` (AVR d'occasion X2700H/X3700H, règle douanière UE 2026, Behringer NX3000D)

## Sources bloquées

| Source | Problème | Donnée manquante |
|---|---|---|
| WebSearch (outil de recherche) | quota de la session épuisé dès le début de la section | recoupements, prix alternatifs (AliExpress, Amazon), retours de forums sur la fiabilité des cartes |
| auverdion.de (freeDSP Aurora, ADAU1452 open hardware) | HTTP 503 | prix d'une conception DSP ouverte multicanal |
| LCSC (lcsc.com) | « Access Denied » | prix des puces dans le catalogue utilisé par l'assemblage JLCPCB |
| Mouser.fr | blocage anti-robots | second prix distributeur des puces |
| eBay.fr (ventes conclues) | erreur serveur | prix d'occasion réalisés (et non demandés) |
| Leboncoin | page vide (anti-robots, déjà signalé en R7) | occasion en France |
| JLCPCB, articles « Shipping charges » et « Duties and taxes » | 404 ; tableau des ports en image | port exact vers la France, traitement IOSS |
| HifiShark, pages miniDSP 2x4 HD, Behringer NU3000/EP2500/NX3000D | modèles introuvables sous l'URL testée | prix d'occasion de DSP et d'amplis pro |
| Elliott Sound Products, pages de projets | non consultées faute de temps | compatibilité BTL des protections (P33) |
