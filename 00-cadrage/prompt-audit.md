# Prompt d'analyse et d'audit — Étude de faisabilité « Système d'enceintes home-cinéma DIY »

> Document de cadrage. Il sert de **prompt maître** : chaque agent de recherche en reçoit la partie qui le concerne, et l'expert chargé du rapport final s'y réfère pour vérifier que tout le périmètre est couvert.
> Date de référence des prix : **décembre 2026**. Marché de référence : **France / Union européenne**, prix TTC en euros, frais de port signalés à part.

---

## 1. Contexte et objectif

Le porteur du projet veut savoir **ce qu'il est raisonnable de construire soi-même** en matière de système d'enceintes multicanal, **à quel coût**, et **à quel niveau de qualité par rapport au commerce**. Il dispose de tout l'outillage nécessaire (menuiserie, soudure, mesure de base), et peut concevoir des PCB sur PC (KiCad ou équivalent). Il ne maîtrise pas l'électronique audio : celle-ci doit être expliquée avec un niveau de détail suffisant, sans jargon gratuit.

Deux branches sont étudiées en parallèle :

| Branche | Description | Configurations |
|---|---|---|
| **A — Système actif (préamplifié)** | Équivalent DIY d'un kit 5.1 « tout-en-un » du commerce : amplification intégrée, branchement direct sur PC (ou source) | 5.1 minimum, 7.1 / 7.2 si faisable |
| **B — Kit passif** | Enceintes seules, sans amplification, destinées à un amplificateur / ampli-tuner A/V externe ; usage salon | 5.1 → 5.1.2 → 7.1.4 → 7.2.4 (Dolby Atmos / DTS:X) |

Trois orientations finales possibles (le choix sera fait **après** lecture du rapport, il ne doit pas être orienté par l'étude) :
1. kit d'enceintes pour PC ;
2. système préamplifié ;
3. kit passif + ampli A/V séparé.

**Question centrale :** quels paramètres pèsent le plus sur le coût total, et quel compromis qualité/prix un DIY intelligent permet-il face au haut de gamme du commerce ?

---

## 2. Périmètre de recherche (sections)

Chaque section produit un **rapport intermédiaire détaillé** dans `01-recherches/` (ou `02-synthese/`), sourcé (URL + date de consultation), en français.

### R1 — Fondamentaux : rôles des enceintes et normes de placement
- Rôle, contraintes et caractéristiques attendues de chaque type : **frontales G/D**, **centrale**, **surround latérales**, **surround arrière (back)**, **enceintes de hauteur / effets Atmos** (plafond encastré, on-wall/top, modules « up-firing » / Dolby Enabled), **caisson(s) de basses**.
- Recommandations officielles Dolby (5.1.2 → 9.1.6) et DTS:X : angles, hauteurs, distances ; ce qui change entre 5.1, 7.1, .2, .4.
- Notion de **timbre matching** (homogénéité tonale), directivité, sensibilité, tenue en puissance, réponse en fréquence requise par canal, gestion du grave (bass management, fréquence de coupure 80 Hz, LFE).
- Intérêt réel d'un 2e caisson, d'un 7.x vs 5.x selon la taille de la pièce.

### R2 — Conception mécanique et acoustique des enceintes DIY
- Haut-parleurs : types (boomer, médium, tweeter dôme / ruban / AMT / pavillon, coaxial, large bande), paramètres Thiele-Small, critères de choix par canal.
- Charges : clos, bass-reflex, radiateur passif, pavillon, ligne de transmission ; cas particulier du caisson (clos vs reflex, SPL, taille de pièce).
- Coffrets : matériaux (MDF, HDF, contreplaqué bouleau, aggloméré, impression 3D pour pièces), épaisseurs, renforts, assemblage, collage, finitions (peinture, placage, vinyle).
- Amortissement / isolation : laine de verre/roche, ouate polyester, mousse acoustique, bitume, découplage.
- Outils de conception et de mesure : VituixCAD, WinISD, Boxsim, REW, micro de mesure (UMIK-1/2…), méthodes de mesure en environnement domestique.
- Difficultés réelles et erreurs fréquentes d'un premier projet.

### R3 — Électronique audio : filtrage, amplification, décodage
- **Filtres passifs (crossover)** : principe, ordres, topologies, composants (selfs à air / noyau, condensateurs film / électrolytiques, résistances), correction d'impédance, atténuateurs ; ordre de grandeur de nombre de composants par enceinte.
- **Filtrage actif / DSP** : cartes DSP (ADAU1701/ADAU1452, miniDSP, Wondom/Sure, etc.), avantages/inconvénients vs passif.
- **Amplification** : classes AB / D, modules et puces courantes (TPA3116, TPA3255, IRS2092, ICEpower, Hypex, Purifi…), puissance réellement nécessaire par canal en salon et sur PC, plaques d'ampli pour caisson.
- **Décodage multicanal** : comment un PC sort du 5.1/7.1 (analogique 7.1 carte mère, carte son USB multicanal, HDMI LPCM 7.1 vers ampli/AVR, S/PDIF limité au 5.1 compressé) ; ce que suppose **Dolby Atmos / DTS:X** (licences, processeur/AVR obligatoire, impossibilité pratique de décoder en DIY) ; Windows Sonic / Dolby Access ; solutions type « HDMI extractor » multicanal.
- Alimentation, protection des haut-parleurs, mise sous tension, sécurité secteur (230 V, conformité).

### R4 — Électronique : faire, acheter tout fait, acheter en kit ou récupérer
- Pour chaque bloc (filtre passif, ampli, DSP, alimentation, décodeur, carte de réception) : option **DIY complète**, **kit**, **module tout fait**, **récupération** (vieux amplis/AVR, enceintes d'occasion pour composants).
- Pour le DIY : niveau requis — **assemblage simple** (PCB existant, composants traversants/CMS sans conception) vs **ingénierie PCB** (conception KiCad, routage, plans de masse, CEM) ; coût de fabrication PCB (JLCPCB, PCBWay, Aisler…), seuils de rentabilité.
- Recommandation par bloc : où le DIY fait réellement économiser, où il ne fait que coûter du temps/risque.

### R5 — Marché : ce qui existe dans le commerce, qualité et prix
- Packs home-cinéma passifs par gamme (entrée / milieu / haut de gamme), y compris packs Atmos.
- Systèmes 5.1 actifs PC et salon (préamplifiés), barres de son Atmos à titre de repère.
- Amplis-tuners A/V (5.1 → 11.x canaux) compatibles Atmos/DTS:X : prix par nombre de canaux.
- Caissons de basse du commerce par gamme.
- Pour chaque produit repère : prix constaté en France, caractéristiques clés, réputation (mesures publiées si disponibles).

### R6 — Référentiel DIY existant et positionnement qualité
- Kits et conceptions DIY reconnus (fabricants de HP proposant des kits, concepteurs indépendants, kits caissons, kits Atmos/plafond), disponibilité en Europe.
- Mesures et retours comparant DIY et commerce ; à quel niveau du commerce un DIY de budget X peut prétendre.
- Verdict argumenté : peut-on concurrencer / approcher le haut de gamme ? À quelles conditions ?

### R7 — Leviers de réduction des coûts
- Sourcing (fournisseurs UE, Chine, occasion, promotions, achats groupés), frais de port, douane/TVA.
- Choix techniques à fort impact : nombre de voies, coaxiaux, haut-parleurs « value », clos vs reflex, DSP vs filtre passif, mutualisation des designs (même enceinte pour plusieurs canaux), découpe des panneaux en magasin, chutes, finitions économiques.
- Récupération et réemploi ; ce qu'il ne faut **pas** économiser.

### R8 — Base de prix détaillée (BOM unitaires)
- Prix unitaires sourcés : haut-parleurs par gamme et par rôle, composants de filtre, borniers, câbles (HP, interconnexion, encastrement), panneaux bois, colle, visserie, amortissants, finitions, pieds/supports, grilles, modules ampli, DSP, alimentations, plaques ampli caisson, AVR.
- Fourchettes bas / médian / haut pour chaque poste.

### S1 — Modélisation financière et analyse de sensibilité (synthèse)
- Configurations types (au minimum) : 5.1, 7.1, 7.2, 5.1.2, 5.1.4, 7.1.4, 7.2.4 ; variantes passives / actives / PC ; niveaux de gamme économique / médian / ambitieux.
- Coût total complet (enceintes + filtres + coffrets + amortissement + câblage + finitions + électronique + ampli/AVR si nécessaire + consommables + mesure).
- **Analyse de sensibilité** : quels paramètres font varier le coût (nombre de canaux, gamme des HP, caisson(s), actif vs passif, AVR, finitions, nombre de voies…) ; identification des 2–3 leviers majeurs.
- Comparaison coût DIY vs équivalent commerce.

### S2 — Critique de complétude
- Revue indépendante de R1–R8 et S1 : trous, contradictions, chiffres non sourcés, hypothèses fragiles ; liste des compléments et des **décisions techniques à soumettre au porteur du projet**.

---

## 3. Règles communes aux agents

1. **Sources** : chaque fait chiffré ou technique non trivial est sourcé (URL, date de consultation). Privilégier fabricants, distributeurs, normes/guides officiels (Dolby, DTS), mesures publiées (Audio Science Review, Erin's Audio Corner, Stereophile, etc.), forums techniques reconnus (diyAudio, Audiofanzine, HCFR, AVS Forum) en les signalant comme tels.
2. **Outils web** : WebSearch / WebFetch d'abord ; navigateur Playwright (Chromium préinstallé) si une page est dynamique ; **Firecrawl en dernier recours et avec parcimonie** (crédits limités : ≤ 5 appels par agent). Une source inaccessible est listée en fin de rapport (« sources bloquées ») pour demande d'accès manuelle.
3. **Prix** : en euros TTC, marché français/UE, date indiquée ; signaler explicitement toute estimation non sourcée (« estimation »).
4. **Pas d'orientation** : ne pas recommander l'une des trois orientations finales ; présenter les compromis.
5. **Format des rapports intermédiaires** : Markdown, en français ; en tête un résumé de 10 lignes max ; puis le détail complet ; tableaux pour les comparatifs ; section « Hypothèses et incertitudes » ; section « Sources ». Les rapports intermédiaires peuvent être longs : ils sont la mémoire du projet.
6. **Pas de commit** par les agents : le coordinateur commite et pousse après chaque étape.

---

## 4. Organisation du travail

| Étape | Contenu | Livrable |
|---|---|---|
| 0 | Cadrage (ce document) | `00-cadrage/prompt-audit.md` |
| 1 | Workflow de recherche : R1, R2, R3, R5, R6, R7, R8 en parallèle ; R4 après R3 ; S1 après tout ; S2 critique | `01-recherches/*.md`, `02-synthese/*.md` |
| 2 | Recherches complémentaires issues de S2 si nécessaire | compléments dans `01-recherches/` |
| 3 | Session de questions au porteur du projet (décisions techniques transverses — **pas** de choix d'orientation finale) | `00-cadrage/decisions.md` |
| 4 | Mise à jour du modèle financier selon les décisions ; rédaction du rapport final par un expert indépendant à partir des rapports intermédiaires | `03-rapport/rapport-final.md` |
| 5 | Relecture approfondie (exactitude technique, sources, répétitions, présentation, longueur) puis corrections | `03-rapport/relecture.md`, rapport corrigé |

Commits atomiques et push après chaque étape sur la branche de travail.

---

## 5. Exigences sur le rapport final

- Concis, structuré, va à l'essentiel ; pas de jargon inutile. L'électronique audio est expliquée avec un niveau de détail relatif (le porteur ne la maîtrise pas).
- Chaque élément est identifié et sourcé (renvoi aux rapports intermédiaires et aux sources primaires).
- Points clés attendus : faisabilité par branche, comparaison DIY vs commerce, coûts par configuration, **paramètres les plus influents sur le coût**, leviers d'économie, risques, ce qui reste à étudier (livrets techniques ultérieurs).
- Aucune recommandation d'orientation finale imposée.
