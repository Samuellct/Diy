# S2 — Critique de complétude des rapports R1-R8 et S1

*Synthèse S2 de l'étude de faisabilité « Système d'enceintes home-cinéma DIY ». Revue indépendante rédigée le 4 décembre 2026. Prix en euros TTC, marché France/UE. Rapports relus en entier : R1 à R8, S1 et son fichier `S1-modele-couts.csv` (recalculé par script). Aucune orientation finale n'est recommandée (règle 4 du cadrage). Les décisions listées au §10 sont des décisions techniques transverses, pas des choix d'orientation.*

---

## Résumé (≤ 10 lignes)

1. Les additions de S1 sont justes : les 105 lignes du CSV ont été recalculées, sans aucun écart. En revanche, **le résumé de S1 contient des chiffres faux ou mal bornés**. Exemple : l'économie apportée par un AVR d'occasion va de **249 à 1 790 € (−8 à −27 %)**, et non de 250 à 1 330 € (−13 à −28 %).
2. **Biais majeur dans la comparaison DIY/commerce** (S1 §6 et R5 §8). Les frontales du commerce sont des **colonnes**, celles du DIY éco/médian des **bibliothèques** de 15 L. À format égal (KEF Q3 Meta à 698 €/paire, vérifié ; Klipsch RP-600M II), l'économie médiane sur les enceintes tombe de **31-39 % à 9-19 %** en 5.1, et de 33-38 % à 23-28 % en 7.2.4. La « valeur de l'heure » passe alors de 18-25 €/h à environ **4-9 €/h** en 5.1.
3. Le projet « optimisé » (−50 %) cumule un levier (l'AVR d'occasion) que le commerce n'a pas le droit d'utiliser. À règles égales, il ressort à **−33 à −41 %**.
4. **Coût du filtre sous-estimé** si l'on suit la condition de qualité de R6 (reproduire une conception publiée). Un kit de filtre Troels Level 2 coûte 100-140 € par enceinte, contre 50 € dans S1 en médian.
5. **Erreurs techniques** : la centrale éco (2 × SB13PFC25-4, 4 Ω, référence vérifiée) descend à ≈ 2 Ω en parallèle, ce qui ne convient pas à un AVR. La mesure « médiane » ne permet pas de mesurer l'impédance. Les panneaux des caissons sont chiffrés en 18 mm alors que R2 préconise 22-25 mm.
6. **Contradictions de prix entre rapports** : SAM-300D (192 / 249,95 / 309,30 €), X1800H (549 / 589 / 649 €), NC252MP (214,83 € = prix HT présenté comme TTC), ICEpower 125ASX2 (105 / 240 €), bouleau (40-55 / 60-90 / 70 €/m²), Tide16 (3 500 $ / 4 600 €).
7. **Trous de périmètre** : pose et supports des hauteurs (0 € dans S1), traitement acoustique, correction de pièce payante (Dirac), revente et garantie, usage PC en champ proche, ruptures de stock (SB13PFC25-4 annoncé au 15/01/2027), bruit des amplis à ventilateur.
8. Treize affirmations ont été vérifiées directement sur les pages primaires (§7) : 10 sont confirmées, 2 partiellement, et 1 est douteuse (l'annonce Brico Dépôt du MDF est ambiguë : 49,90 € la pièce ou le m² ?).
9. Le §9 priorise 15 compléments de recherche. Le §10 consolide 22 décisions techniques à soumettre au porteur.

---

## 1. Méthode

- Lecture intégrale du cahier des charges (`00-cadrage/prompt-audit.md`) et des 9 rapports.
- Recalcul par script Python de toutes les lignes de `S1-modele-couts.csv` : somme des postes, sous-total, total, règle des aléas à 5 %. Calcul des écarts neuf/occasion et A/B, puis recalcul de la comparaison commerce à format d'enceinte égal.
- Vérifications web. **Le quota WebSearch de la session était épuisé dès le début de S2** (comme pour S1, R4 et R8) : aucune recherche par moteur n'a pu être faite. Les vérifications ont été faites par **lecture directe des pages primaires** (WebFetch) aux URL citées par les rapports ou connues : 13 points (§7). Aucun appel Firecrawl.
- Notation de gravité : **A** = fausse une conclusion du rapport final ; **B** = fausse un chiffre ou une fourchette ; **C** = imprécision ou cohérence de présentation.

---

## 2. Erreurs de calcul et incohérences internes de S1

Les additions du modèle sont **exactes** : 0 écart sur 84 lignes chiffrées (somme des postes = sous-total kit ; kit + électronique + AVR = total ; aléas = 5 % du matériel). Les erreurs portent sur les **résumés et commentaires** qui interprètent les tableaux.

| # | Passage de S1 | Ce qui est écrit | Valeur recalculée sur le CSV | Gravité |
|---|---|---|---|---|
| 2.1 | Résumé, point 2 | AVR d'occasion : « l'économie va de 250 € (5.1) à 1 330 € (7.2.4 médian), soit −13 à −28 % » | **249 € (5.1 médian, −8,3 %) à 1 790 € (7.1.4 et 7.2.4 ambitieux, −12 à −13 %)** ; maximum relatif −27,4 % (7.1.4 éco). Plage : **−7,6 % (7.2 ambitieux) à −27,4 %** | B |
| 2.2 | Résumé, point 3 | A « coûte +15 à +30 % de plus que B en 5.x » | 5.1 : +16 / +32 / +23 % ; 5.1.2 : +13 / +19 / +24 % ; 7.1 : +12 / +19 / +24 %. Soit **+12 à +32 %** (le §7 de S1 donne d'ailleurs « +12 à +32 % ») | C |
| 2.3 | Résumé, point 3 | A « à parité ou un peu moins cher en 7.x.4 » | vrai en éco et en médian (−3 à −12 %), mais **+10 à +11 % en ambitieux** | C |
| 2.4 | Résumé (5)(ii) / §4.2 / §5.4 | saut à 11 canaux : « +1 200 à +1 640 € » (résumé, §5.4) ou « 1 000-1 640 € » (§4.2) | éco 649 → 1 639 = **+990 €** ; médian +1 208 € ; ambitieux +1 641 €. La borne correcte est **+990 à +1 640 €** | C |
| 2.5 | §5.4 | le saut à 11 canaux « coûte deux à trois fois plus que les 4 hauteurs elles-mêmes » | médian : 1 208 / 566 ≈ 2,1× ; ambitieux : 1 641 € pour ≈ 1 430 € de hauteurs ≈ 1,15×. Formulation valable **seulement en éco et en médian** | C |
| 2.6 | §6.4, projet « optimisé » 7.2.4 | « 4 195 €, soit −50 % face au système M2 + AVR neuf (8 414 €) » | comparaison asymétrique : l'AVR d'occasion n'est appliqué qu'au DIY. Avec le même AVR d'occasion des deux côtés (869 €) : M2 = 7 085 €, donc **−41 %**. Avec en plus des frontales bibliothèques côté commerce (voir §3.1) : 6 245 €, donc **−33 %** | A |
| 2.7 | §6.5, valeur de l'heure | 5.1 médian : 18-25 €/h ; 7.2.4 médian : 19-23 €/h | à format égal (§3.1) : 5.1 médian **229-560 € d'économie, soit ≈ 4-9 €/h** ; 7.2.4 médian **1 215-1 581 €, soit ≈ 11-14 €/h**. Ces valeurs baissent encore si l'on ajoute le temps de conception (§3.4) | A |
| 2.8 | §1.4 et §2 | panneau des caissons au tarif MDF 18 mm | R2 §3.2 préconise 22-25 mm (et R2 §6 calcule la surface en 25 mm). Le MDF 22-25 mm coûte environ +30 à +50 % au m² (**estimation**, non relevé). Impact faible (+10 à +60 € par caisson), mais incohérent avec R2 | C |
| 2.9 | §1.4, supports | hauteurs : 0 € de support | une enceinte en applique au plafond ou en haut de mur demande une équerre orientable ou un support (R8 §4.7 : 15-40 €/paire, estimation ; Dayton SB-LP 11,95 €/paire). Manque ≈ 25-80 € en x.1.4 | C |
| 2.10 | §6.2, gamme économique | « Économie 3-45 % » face à E1/E2 | face à E1 (Polk XT) à format égal (XT20 bibliothèques), le DIY éco est **plus cher de 2 à 13 %** (voir §3.1) ; seule E2 laisse une économie (16-33 %) | B |

Points de S1 vérifiés et corrects : totaux des tableaux §3.1-3.3 ; coûts unitaires §2 (exemple : frontale médiane 244,06 €, caisson médian 681,48 €) ; décomposition §4.2 ; écart A-B §3.6 ; montants des AVR repris de R5/R8.

---

## 3. Biais méthodologiques et hypothèses fragiles

### 3.1 Comparaison commerce : formats d'enceintes différents (gravité A)

R5 §8.2 prend pour les frontales du commerce des **colonnes** dans toutes les lignes : Polk XT60, Klipsch R-600F, KEF Q7 Meta, Klipsch RP-6000F II. S1 compare ces lignes à des **bibliothèques 2 voies de 15 L** en éco et en médian, et ne passe à des colonnes 3 voies qu'en ambitieux. Or une colonne coûte 1,5 à 2,3 fois une bibliothèque de la même ligne. Les économies DIY éco/médian sont donc gonflées.

Recalcul (commerce + 5 % d'accessoires, mêmes centrales, surround, hauteurs et caissons ; seules les frontales sont remplacées par les bibliothèques de la même ligne, prix R5 §2.3, KEF Q3 Meta 698 €/paire vérifiée sur kef.com) :

| Config. | Ligne | Commerce avec colonnes (S1) | Économie DIY (S1) | Commerce avec bibliothèques | **Économie DIY corrigée** | DIY kit |
|---|---|---|---|---|---|---|
| 5.1 | E1 Polk (XT60 → XT20 250 €/pr) | 1 113 € | 3 % | 956 € | **−13 % (DIY plus cher)** | 1 077 € |
| 5.1 | E2 Klipsch R (R-600F → R-50M 349 €/pr) | 1 950 € | 45 % | 1 277 € | **16 %** | 1 077 € |
| 5.1 | M1 KEF Q Meta (Q7 → Q3 Meta 698 €/pr) | 3 859 € | 39 % | 2 914 € | **19 %** | 2 354 € |
| 5.1 | M2 Klipsch RP II (RP-6000F → RP-600M II 690 €/pr) | 3 423 € | 31 % | 2 583 € | **9 %** | 2 354 € |
| 5.1.2 | M1 / M2 | 4 592 / 4 148 € | 43 / 36 % | 3 647 / 3 308 € | **28 / 20 %** | 2 637 € |
| 7.1.4 | M1 / M2 | 5 901 / 5 596 € | 42 / 39 % | 4 956 / 4 756 € | **31 / 28 %** | 3 422 € |
| 7.2.4 | M1 / M2 | 6 687 / 6 216 € | 38 / 33 % | 5 742 / 5 376 € | **28 / 23 %** | 4 161 € |
| 7.2.4 | E1 / E2 | 2 068 / 3 397 € | 6 / 43 % | 1 911 / 2 724 € | **−2 / 29 %** | 1 946 € |

Lecture : en 5.1 médian, l'économie réelle sur les enceintes est de **230-560 €**, et non de 1 070-1 500 €. L'avantage du DIY grandit avec le nombre de canaux secondaires (surround, hauteurs), parce que ce sont les petites enceintes de marque qui ont la plus forte marge relative. **Il faut refaire S1 §6 à format égal.** Deux façons de le faire : comparer bibliothèque contre bibliothèque, ou chiffrer une colonne DIY médiane. La seconde manque dans S1 : la colonne 2,5 voies de 50 L de R2 §6 n'a pas d'archétype de prix.

### 3.2 « Équivalence de qualité » et archétypes non conçus (gravité A)

- S1 chiffre des **archétypes** : des HP choisis pour leur prix, sans conception publiée. R6 §7 pose comme **première condition** de qualité la reproduction à l'identique d'une conception mesurée. Le modèle mélange donc le coût d'un archétype et la qualité d'une conception publiée.
- Conséquence sur le prix des filtres. S1 compte 50 € par frontale et 60 € par centrale en médian. R6 §5.2 cite des kits de filtre Troels Level 2 pour 2 voies SB à **204-282 €/paire (≈ 100-140 € par enceinte)**, et les centrales Troels à 191-440 € de filtre seul. Avec un kit de filtre de conception publiée, le poste « filtres » médian serait multiplié par environ 2 à 2,5 : **+250 à +450 € en 5.1, +500 à +900 € en 7.2.4** (estimation à partir de R6). Ce surcoût réduit encore l'économie corrigée du §3.1.
- L'autre voie, concevoir soi-même, coûte **8-20 h de mesure et de mise au point par design** (R2 §7), absentes du temps de S1 (« filtre 1,5 h »). Elle demande aussi une mesure d'impédance (§5.3).
- **Recommandation de méthode** (pas d'orientation) : chiffrer au moins une conception publiée réelle par rôle et par gamme (par exemple HCFR H218, Troels SBA, kits Lautsprechershop, SB Acoustics ARA, Visaton) pour encadrer les archétypes.

### 3.3 Prix du commerce et de l'occasion

- R5 relève les prix du commerce en **période de promotion** (Noël, après Black Friday ; R5 hyp. 1 : −5 à −54 %). S1 le signale. Le DIY est chiffré à prix catalogue, ce qui est cohérent avec le fait que les HP varient peu (R7). La comparaison reste toutefois sensible à ±10-20 %.
- Les AVR d'occasion sont à prix **demandés** (Leboncoin, HifiShark), sans aucun prix de vente conclu (eBay bloqué partout). Selon les rapports, l'écart serait de 5-15 % (estimation non sourcée).
- Les décodeurs de la branche A reposent sur un produit annoncé 17 jours avant la date du rapport (Flex HT+ : prix confirmé par on-mag, **date de disponibilité non communiquée**, §7) et sur une marque à SAV limité (Tonewinner). C'est une hypothèse fragile pour la variante A médiane.
- Ligne E1 (Polk) : prix de lancement 2021 et prix de comparateur, avec une marque peu distribuée en France (R5 hyp. 2). C'est une borne de comparaison peu robuste, alors que S1 s'en sert pour conclure que le DIY éco n'économise « quasi rien ».

### 3.4 Temps de fabrication

S1 §6.5 prend 8 h par enceinte 2 voies, dont 1,5 h de filtre, et 10-15 h d'installation et de mesure. R2 §7 donne 6-12 h par **paire** hors finition, 4-15 h de finition, 8-20 h de conception de filtre par design original, et note que la finition représente « 30-50 % du temps total ». Le temps d'**apprentissage** (VituixCAD, REW, SigmaStudio : R4 estime 10-30 h pour SigmaStudio) n'est compté qu'en branche A. Le temps de S1 est cohérent pour la **reproduction d'un kit** ; il est **sous-estimé d'environ 20-40 h** pour une conception propre (estimation).

### 3.5 Hypothèses non chiffrées qui jouent dans la comparaison

- **Valeur de revente et garantie** : le commerce se revend (R6 §4.3, R7 : −20-40 % à la revente d'un AVR) ; le DIY se revend mal. Rien n'est chiffré.
- **Correction de pièce** : Dirac Live est inclus sur certains AVR (Onkyo, Marantz Série 2 « offert ») et payant ailleurs. Ce coût et cet effet ne figurent dans aucun rapport, alors que R5 §5.3 souligne que la correction « pèse plus sur le rendu que le SINAD ».
- **Additivité des leviers** : S1 la signale (hyp. 11). Le classement §5.3 mélange pourtant des amplitudes calculées sur deux références différentes.

---

## 4. Contradictions entre rapports

| Sujet | Valeurs rencontrées | Constat après vérification (§7) | Valeur à retenir pour le rapport final |
|---|---|---|---|
| Monacor SAM-300D | R3 : 192-250 € ; R8 : 249,95 € ; R4 : **309,30 €** | Soundimports : **249,95 €** TTC (300 W / 4 Ω, 4 Ω mini) | 249,95 € (Soundimports), en citant la dispersion entre revendeurs |
| Denon AVR-X1800H | R5 : **649 €** (prix barré 889) ; R7 : 549 € en Black Friday (prix normal 649) ; R3 : 589-649 € | non revérifié (son-video bloqué, quota épuisé) | les « prix de référence » de R5 et de R7 se contredisent : à trancher |
| Hypex NC252MP | R3 : « 214,83-259,95 € » ; R8 : 259,95 € | Soundimports : 259,95 € TTC ; **214,83 € = 259,95 / 1,21, c'est le prix HT** | 259,95 € ; supprimer 214,83 € comme prix |
| ICEpower 125ASX2 | R3 et R4 : ≈ 105 € ; R8 : 239,95 € (prix de liste) | non revérifié | R4 chiffre « 4 × 125ASX2 ≈ 420 € » sur une valeur douteuse |
| Contreplaqué bouleau 18 mm | R2 : 40-55 €/m² ; R8 : 60-90 €/m² (estimation) ; R7 : ≈ 70 €/m² (petit format Brico Dépôt) | — | S1 utilise le contreplaqué **de feuillus** (43,6 €/m²) en ambitieux, pas du bouleau : à étiqueter correctement |
| MDF 18 mm, source du 160 × 80 à 28,90 € | R2 et R7 : Leroy Merlin ; R8 : Castorama | — | même prix, deux enseignes : vérifier l'attribution |
| MDF plaque entière 2 440 × 1 220 | R7 et S1 : 49,90 €, soit 16,74 €/m² | la page Brico Dépôt affiche « 49,90 € TTC / la pièce » **et** « 49,90 € TTC / m² » : **ambiguïté** | à confirmer en magasin. Si le prix est au m², l'éco passe de 20,9 à ≈ 60 €/m² effectif (+40 à +140 € par configuration) |
| miniDSP Flex HT | R3 : 662-800 € ; R8 : 799 € | — | fourchette 662-799 € |
| miniDSP Tide16 | R3 : ≈ 3 500 $ ; R8 : 4 599,95 € (Soundimports) | — | 4 599,95 € (prix UE relevé) |
| UMIK-2 | R2 : 265 € (Audiophonics), ≈ 231 € (Soundimports, « TVA à vérifier ») | 231 € n'est ni 265 / 1,21 ni 265 / 1,20 : prix probablement promotionnel | 265 € |
| TVA Soundimports | R8 hyp. 2 : « incertaine » ; R7 : TVA NL 21 % | page NC252MP : HT = TTC / 1,21, donc **TVA NL affichée** | les prix HP de R8 sont TTC à 21 %. Si la TVA française s'applique au paiement (règle OSS, **non vérifié**), ils baissent de 0,8 % (négligeable) |
| AVR 7.1 d'occasion non Atmos | R4 : 110-200 € (médianes HifiShark) ; R8 : X1200W à 230 € (Leboncoin) | — | fourchette 110-230 €. S1 retient 150 € dans le §3.7 sans source précise |
| Caisson DIY face au commerce | R6 : économie 15-35 % ; R5 : « là où le DIY est le plus compétitif » | S1 : caisson médian DIY **681 €** contre RP-1000SW 590 € ou SB-1000 Pro 749 € | **pas d'économie en médian** dans le modèle. Le gain est en performance par euro (R6), pas en prix. À dire clairement |
| Part des dialogues au centre | R1 : 60-80 % (estimation) ; R7 : 60-70 % | non sourcé des deux côtés | « ordre de grandeur non sourcé » |
| Décodeur Atmos 5.1.2 | R3 résumé : « dès 590-650 € » ; R5 : 649 € | — | 649 € (prix du relevé) |
| Hauteurs DIY ou commerce | R7 : l'encastrable du commerce coûte autant ou moins ; R8 §9.2 : même prix ; S1 : −28 à −56 € | cohérent | — |

---

## 5. Erreurs et fragilités techniques

### 5.1 Impédance des archétypes (gravité B)

- **Centrale éco** : 2 × SB13PFC25-4 (le 4 Ω est confirmé sur la fiche Soundimports, qui ne mentionne aucune version 8 Ω, contrairement à R8 qui écrit « -4/-8 ») en WTW. En parallèle, l'impédance est ≈ 2 Ω, sous le minimum de 3-4 Ω rappelé par R1 §9. Il faudrait les câbler en série (≈ 8 Ω, au prix d'environ −3 dB de sensibilité de l'ensemble) ou choisir un autre HP. Le prix change peu, mais l'archétype est techniquement non conforme.
- Les frontales et surround éco (SB16PFC25-4, SB13PFC25-4) sont en 4 Ω nominal. Les AVR d'entrée de gamme demandent souvent un réglage « 4 Ω » qui réduit leur puissance (estimation, à vérifier sur les notices S670H et X1800H). Aucun rapport ne calcule la **sensibilité réelle** des archétypes après la compensation de baffle step (R2 §3.5 : ≈ sensibilité du boomer − 5 dB). L'hypothèse « 95 dB crête à 3 m » (S1 §1.1) n'est donc pas vérifiée pour les archétypes.

### 5.2 Volumes et charges

- Coaxial de hauteur 16 cm (SB16PFC25-4-COAX) en clos de 5 L : la résonance du coffret sera haute. Cela reste acceptable avec une coupure à 100-120 Hz (R2 §1.3), mais il faut le simuler.
- Caisson médian RSS315HF-4 en 60-70 L clos et caisson ambitieux UMII15-22 en ≈ 100 L clos : aucune simulation WinISD n'est publiée dans les rapports. R2 ne calcule que l'UM12-22 et le SB17NRX2C35-8 (ce dernier n'est d'ailleurs pas le HP retenu par S1, qui prend le SB17NRXC35-8).
- Plaque éco de 100 W (SPA100-D) sur un 30 cm clos : suffisante pour ≈ 105 dB à 3 m d'après le calcul de R3 §3.3 (71 W). C'est en dessous de la cible de 105-110 dB de R1 §3.6 et S1 §1.1. Cohérence à signaler.

### 5.3 Mesure

La mesure « médiane » de S1 (UMIK-1 + LCR-mètre + pied, 159 €) ne mesure pas l'**impédance** des HP, indispensable pour concevoir un filtre passif (R2 §5.3, étape 1 ; R3 §1.1). Le DATS V3 (159,90 €, R2) ou un montage carte son + résistance (non chiffré) n'apparaît qu'en ambitieux. Pour une **reproduction** de kit, ce manque est acceptable ; pour une **conception**, non.

### 5.4 Branche A

- **Processeur d'occasion en A éco** (X3400H / X3300W à 400 €) : le manuel Denon du X3400H (lu, §7) indique que les bornes PRE OUT servent à « connecter un caisson ou un ampli de puissance externe ». La liste des canaux disponibles en pré-sortie n'a pas été lue. Le point reste **non confirmé**.
- **Wondom GAB8** (A-PC éco) : fiche relue (§7). Elle ne mentionne ni DSP ni bass management. L'USB-C 7.1 est annoncé sans pilote, en 24 bits / 48 kHz, sans détail de la répartition des canaux. Le module est en « derniers articles » et sa ventilation est intégrée (bruit à vérifier). Le bass management dans Equalizer APO est plausible, mais aucun rapport ne l'a testé ni documenté avec ce module.
- **UMC1820** (A-PC ambitieux) : 10 sorties ligne analogiques confirmées. L'exposition de 8 canaux WDM sous Windows reste **non vérifiée** (R3 le signale).
- **Atmos sur PC** : confirmé par Microsoft Learn (§7). « Dolby Atmos for home theater » est **HDMI seulement**, avec un lit de 7.1.4 et 20 objets dynamiques. « DTS:X for home theater » utilise un lit 8.1.4.4 et 32 objets (Windows 22621 et suivants). Windows Sonic est réservé au casque. R3 est exact. Une branche A sans décodeur HDMI ne peut pas avoir de hauteurs.
- **230 V** : les variantes A éco et A médian de S1 utilisent des alimentations Mean Well open frame (LRS) dans un boîtier. Il y a donc du 230 V à câbler, alors que R3 §6.4 présente les blocs externes comme la voie la plus sûre. Le choix dépend de la tolérance au risque du porteur (décision D12). Une variante « blocs externes uniquement » n'est pas chiffrée.
- **Boucles de masse** : plusieurs boîtiers d'ampli, un AVR et un PC (R3 §6.2). Le risque est connu, mais la parade (entrées symétriques, isolateurs) n'est pas chiffrée.

### 5.5 Autres

- R1 §1.1 : « chez Denon/Marantz, le Dolby Atmos n'est pas pris en charge en 5.1 sans hauteurs ». La formulation prête à confusion : le flux est lu, mais sans rendu des objets en hauteur. À préciser à partir de la notice.
- R8 §1.2 et §1.6 : plusieurs références sont en **rupture**. Exemple vérifié : le SB13PFC25-4 est annoncé au 15/01/2027. Un projet de 7 à 11 enceintes identiques doit garantir le réassort (R7 hyp. 5).

---

## 6. Trous de périmètre (par rapport au cahier des charges et à la question centrale)

| # | Trou | Où il manque | Impact | Priorité |
|---|---|---|---|---|
| T1 | Colonne DIY médiane (archétype de prix) et comparaison à format égal | S1 §1.3, §6 | fausse l'économie médiane (§3.1) | 1 |
| T2 | Conceptions publiées réelles chiffrées par rôle (kits de filtre, prix) | R6 donne des exemples, S1 ne les utilise pas | qualité et coût des filtres | 1 |
| T3 | Pose des hauteurs : supports, perçage, goulotte ; coût de l'encastrement (plaque de plâtre, gaines, back-box) | S1 hyp. 9 : « non chiffré » | +25-80 € en applique ; encastré inconnu | 2 |
| T4 | Traitement acoustique minimal de la pièce (points de réflexion, grave) | aucun rapport | au rendu, souvent plus déterminant que la gamme des HP (estimation) ; hors du coût des enceintes, mais à mentionner | 2 |
| T5 | Correction de pièce : Audyssey / Dirac / YPAO selon l'AVR, coût des licences Dirac | R5 évoque seulement « Dirac offert » | comparaison des AVR | 2 |
| T6 | Usage PC en **champ proche** (bureau) : taille, directivité verticale, niveau ; seule une variante « bureau » éco est chiffrée | R1 §8.2, S1 §6.3 | l'orientation « kit PC » est la moins documentée | 2 |
| T7 | Revente, dépréciation, garantie | R6 §4.3 (qualitatif) | coût total sur la durée | 3 |
| T8 | Évolutivité 5.1 → 7.2.4 : achat initial d'un AVR à 11 canaux, ordre des achats | R7 §8 (ligne AVR) | évite une perte de 20-40 % à la revente | 2 |
| T9 | Bruit (ventilateurs : GAB8, NX3000D) et consommation en veille | R7 hyp. 9 | confort en salon | 3 |
| T10 | Disponibilité et ruptures des HP, plan de réassort | R7 hyp. 5 | risque projet | 2 |
| T11 | Sources : console, box, TV ; HDMI 2.1 4K/120, eARC, passage de la vidéo par l'AVR (défaut HDMI des Denon 2020, R7 §6.3) | R3 §4.2 (PC seulement) | choix de l'AVR d'occasion | 2 |
| T12 | Outillage spécifique (compas de fraisage, fraises, serre-joints, aspiration) supposé présent | S1 « consommables d'atelier » | faible | 3 |
| T13 | Câbles HDMI, ampli d'appoint d'occasion, déclencheur 12 V, multiprises | partiel | faible | 3 |
| T14 | Variante branche A « blocs externes, sans 230 V » chiffrée | R3/R4 qualitatif | dépend de D12 | 2 |
| T15 | Simulations caissons (clos/reflex, SPL max à 20-30 Hz pour la pièce type) | R2 donne la méthode, aucun calcul pour les HP retenus | dimensionnement | 2 |
| T16 | Up-firing DIY : non chiffré, présenté comme une approximation non certifiée | R1, R6 | option pour les locataires | 3 |

---

## 7. Vérifications directes de chiffres ou d'affirmations clés (pages primaires, 04/12/2026)

| # | Affirmation (rapport) | Page lue | Résultat | Verdict |
|---|---|---|---|---|
| V1 | Wondom GAB8 : 79 € TTC, 10 × 50 W / 4 Ω, 5 × TPA3244, USB-C 7.1, alimentation 15-30 V à part, pas de DSP documenté (R3, R8, S1) | audiophonics.fr, fiche GAB8 | 79,00 € TTC ; 10 × 50 W / 4 Ω (3 canaux caisson, crêtes à 75 W avec ventilateur) ; 5 × TPA3244 ; USB-C 7.1, 24 bits / 48 kHz, sans pilote ; 15-30 V non fournie ; aucun DSP ni bass management ; « derniers articles » | **confirmé** (+ ventilateur à noter) |
| V2 | miniDSP Flex HT+ / HTx+ : 1 099 / 1 699 €, décodage Atmos / DTS:X, 8 canaux (R3, S1) | on-mag, 17/11/2026 | prix et formats confirmés (Atmos, TrueHD, DD+, DTS:X, DTS-HD MA, Neural:X) ; jusqu'à 8 canaux ; **aucune date de disponibilité** | **confirmé**, disponibilité inconnue |
| V3 | MDF 18 mm 2 440 × 1 220 à 49,90 €, soit 16,74 €/m² (R7, S1) | bricodepot.fr, fiche EAN 3663602839613 | la page affiche « 49,90 € TTC / la pièce » **et** « 49,90 € TTC / m² » | **douteux** : à confirmer en magasin |
| V4 | Logitech Z906 à 379,95 € chez LDLC (R5) | ldlc.com, fiche PB00113078 | 379,95 € TTC, en stock | **confirmé** |
| V5 | Hypex NC252MP à 259,95 € (R8) ; « 214,83-259,95 € » (R3) | soundimports.eu | 259,95 € TTC ; 214,83 € = HT (÷ 1,21) ; 2 × 250 W / 4 Ω ; alimentation intégrée | **confirmé** ; la borne de R3 est une **erreur** (prix HT) |
| V6 | UMIK-1 à 109 € (R2, R8) | audiophonics.fr | 109,00 € TTC | **confirmé** |
| V7 | Windows : Atmos home theater par HDMI seulement, lit 7.1.4 ; DTS:X lit 8.1.4.4 ; Windows Sonic au casque (R3) | learn.microsoft.com, « Spatial Sound » (mise à jour 15/04/2026) | Atmos home theater (HDMI) : 12 statiques (7.1.4) + 20 dynamiques ; DTS:X home theater : 17 (8.1.4.4) + 32 ; Windows Sonic : casque | **confirmé** |
| V8 | Monacor SAM-300D à 249,95 € (R8) ; 309,30 € (R4) | soundimports.eu | 249,95 € TTC ; 300 W / 4 Ω ; 150 W / 8 Ω ; minimum 4 Ω | **confirmé** (R8) ; R4 contredit |
| V9 | SB13PFC25-4 à 28,45 €, versions « -4/-8 » (R8) | soundimports.eu | 28,45 € ; **4 Ω** ; −5 % par 4 ; **rupture, retour annoncé au 15/01/2027** ; aucune version 8 Ω sur la page | **partiel** : prix confirmé ; le « -8 » n'est pas vu ; rupture de stock |
| V10 | Behringer UMC1820 à 169 €, 10 sorties ligne (R3, R8) | thomann.fr | 169 € TTC ; 10 sorties ligne analogiques (20 sorties au total avec le numérique) | **confirmé** |
| V11 | Tonewinner AT-200 à 1 190 €, processeur 7.2.4 (R8, S1) | audiophonics.fr, recherche interne | 1 190,00 € TTC, en stock ; « processeur et préamplificateur A/V à 13 canaux », 7.2.4, Atmos / DTS:X | **confirmé** (pré-sorties non détaillées dans l'extrait) |
| V12 | KEF Q3 Meta à 699 €/paire (R5, non utilisée en §8) | fr.kef.com | **698 €/paire** ; 2 voies Uni-Q 16,5 cm ; 87 dB ; 4 Ω (3,2 Ω mini) | **confirmé** ; sert au recalcul du §3.1 |
| V13 | Denon AVR-X3400H utilisable comme processeur à pré-sorties (S1 A éco ; R4 hyp. 7) | manuals.denon.com, manuel AVR-X3400H (caractéristiques, face arrière) | 7 canaux amplifiés (tableau de puissance) ; PRE OUT « pour un caisson actif ou un ampli de puissance externe » ; liste des canaux en pré-sortie non trouvée | **partiel** : à confirmer canal par canal |

Non vérifiables faute de recherche web : les prix et l'existence des AVR « 2026 » (X3900H, X2900H, X4800H, X6800H) et le verdict ASR du X3900H ; les règles douanières 2026 (3 € + 2 € par catégorie ; URL douane.gouv.fr en 404) ; le prix du X1800H ; les prix d'occasion réalisés.

---

## 8. Chiffres non sourcés ou douteux qui pèsent dans les conclusions

| Chiffre | Rapport | Poids dans S1 | Statut |
|---|---|---|---|
| Finitions 12 / 25 / 55 € par m² | S1 §1.4 | 4-5 % du total, levier n° 7 | estimation (R8 §4.4 partiellement sourcé) |
| Consommables d'atelier 30 / 50 / 80 € | S1 | < 2 % | estimation |
| Boîtiers d'électronique 30-150 € + 10-20 €/carte ; interconnexions 40-100 € | S1, R8 §6.7 | 10-20 % de l'électronique A | estimation |
| Commerce + 5 % d'accessoires | S1, R5 | sur toutes les économies | estimation (R5 : 3-8 %) |
| Écart prix demandé / prix conclu des AVR d'occasion : 5-15 % | R7, R8, S1 | levier n° 3 | estimation |
| Temps de fabrication (60-140 h) | S1 §6.5 | valeur de l'heure | estimation, sous-estimée pour une conception (§3.4) |
| MDF en négoce 12-18 €/m² ; bouleau 60-90 €/m² | R8 | indicatif | estimations |
| Gain d'environ 2 dB de room gain, +8 dB pour le caisson | R1, R3 | puissance | hypothèse forfaitaire signalée |
| ×5 entre coût de fabrication et prix public ; HP ≈ 2 % du prix d'une Wilson | R6 (Headphonesty) | argument qualitatif | source secondaire, chiffres sectoriels non audités |
| BK Electronics 350-900 € rendu France | R5 | non utilisé | estimation non sourcée |
| PCB TPA3255 maison à 28-36 € par carte par 10 | R4 | argument « ne pas concevoir » | estimation (l'ordre de grandeur est robuste) |

---

## 9. Compléments de recherche nécessaires (prioritisés)

| Prio | Complément | Pourquoi | Méthode proposée |
|---|---|---|---|
| **P1** | Refaire S1 §6 à format égal (bibliothèques du commerce, ou colonne DIY médiane chiffrée) et corriger les résumés de S1 (§2) | conclusion centrale « économie DIY » faussée | ajouter un archétype colonne 2,5 voies 50 L (R2 §6) et des lignes commerce « bibliothèques » (R5 §2.3) |
| **P1** | Chiffrer 2-3 conceptions publiées réelles (kits de filtre Troels/Jantzen, Lautsprechershop, HCFR H218, SB ARA) par rôle, en éco et en médian | condition de qualité de R6 ; coût réel des filtres | configurateur Jantzen, base Lautsprechershop (R6) |
| **P1** | Vérifier canal par canal les **pré-sorties** des AVR d'occasion utilisés comme processeurs (X3300W, X3400H, X3700H, X4500H) et du X1800H | variante A éco ; hybride AVR + amplis | manuels Denon (rubriques « connecting a power amplifier ») |
| **P1** | Disponibilité et prix UE du **Flex HT+**, SAV et pré-sorties du **Tonewinner AT-200** | variante A médiane | fiches revendeurs, support miniDSP |
| **P1** | Revérifier les prix des AVR neufs 2026 (X1800H, X2900H, X3900H, X4800H, X6800H) et trancher la contradiction R5/R7 sur le X1800H | 22-46 % du total | Son-Vidéo, LDLC, Fnac (relevé manuel, son-video bloqué) |
| **P2** | Impédance et sensibilité réelles des archétypes (centrale éco, frontales 4 Ω) ; compatibilité 4 Ω des AVR retenus | conformité technique, puissance | fiches HP, notices AVR |
| **P2** | Prix réel de la plaque MDF entière (ambiguïté Brico Dépôt), MDF 22-25 mm, découpe en magasin | levier bois et caissons | relevé en magasin ou appel |
| **P2** | Prix d'occasion **conclus** (eBay vendus, Leboncoin) | levier AVR d'occasion | accès manuel (sources bloquées) |
| **P2** | Coût de pose des hauteurs (supports, encastrement), traitement acoustique minimal | trous T3, T4 | catalogues GSB et spécialistes |
| **P2** | Simulations WinISD des caissons retenus (RSS315HF-4, UMII15-22, PCS12-4) dans la pièce type | dimensionnement, SPL | WinISD, fiches Dayton |
| **P2** | Variante A « sans 230 V » (blocs externes 24-48 V certifiés) chiffrée | décision D12 | R8 §6.6 |
| **P2** | Temps réaliste par scénario (reproduction de kit / conception propre / branche A + SigmaStudio) | valeur de l'heure | retours de forums (HCFR, diyAudio) |
| **P3** | Test documenté : PC → GAB8 (ou UCM-D2A) → Equalizer APO, bass management et répartition des canaux ; WDM 8 canaux de l'UMC1820 | faisabilité A-PC | forums, notices |
| **P3** | Règles douanières 2026 (3 € + 2 € par catégorie) sur douane.gouv.fr et TVA OSS de Soundimports | sourcing Chine, prix HP | sites officiels |
| **P3** | Valeur de revente et garantie : ordres de grandeur DIY contre commerce | coût sur la durée | annonces d'occasion |

---

## 10. Décisions techniques transverses à soumettre au porteur (liste consolidée)

*Ces décisions conditionnent les chiffres. Elles ne tranchent pas l'orientation finale (kit PC, système préamplifié, ou kit passif + AVR).*

| # | Décision | Options | Ce qu'elle change | Source |
|---|---|---|---|---|
| D1 | **Pièce cible** : dimensions, surface, pièce ouverte ou fermée, distance canapé ↔ mur arrière, nombre de places et de rangs | données à fournir | 5.x ou 7.x ; nombre de caissons ; taille des caissons | R1 §8.2, §10 |
| D2 | **Plafond** : hauteur, nature (placo sur ossature, béton, dalles), statut propriétaire ou locataire | — | encastré, applique ou up-firing ; x.1.2 ou x.1.4 | R1 §2.3, §3.5 |
| D3 | **Type des hauteurs** | encastré (travaux), applique ou murale haute, modules up-firing | coût de pose, qualité, DIY possible ou non | R1, R6 §2.4, R7 §3.5 |
| D4 | **Câblage** | apparent, goulotte, encastré (câble FRNC, gaines) | coût du câble (×2 à ×5), travaux | R8 §5.2, R7 §8 |
| D5 | **Format des frontales** | colonnes (« Large » possible) ou bibliothèques + caisson à 80 Hz | coût, encombrement, comparaison commerce | R1 §10.3, S2 §3.1 |
| D6 | **Écran et centrale** | TV sur meuble, TV murale, projection (écran transparent ou non) ; hauteur disponible sous l'écran | centrale identique aux frontales ou centrale horizontale dédiée | R1 §3.3, R2 §1.3 |
| D7 | **Niveau d'écoute visé** et contraintes de voisinage | référence, −10 dB ou −15 dB | sensibilité des HP, puissance, caisson | R1 §6, R3 §3.3 |
| D8 | **Caissons** : nombre accepté, volume et poids maximum, emplacements | 1 ou 2 (ou plus) ; clos ou reflex | coût (+740 € par caisson médian), homogénéité | R1 §7, R2 §2.3 |
| D9 | **Homogénéité** | un seul design pour tous les satellites, ou LCR premium + canaux secondaires économiques | coût (−6 à −8 %), timbre, temps de conception | R1 §4, R7 §3.3, S1 §5.2 |
| D10 | **Niveau de finition** | peinture, Duratex, vinyle, placage, laque ; finition différenciée selon la visibilité | 2 à 9 % du total ; temps (30-50 % du temps total) | R2 §3.6, R7 §4.2 |
| D11 | **Mode de conception** | reproduire à l'identique une conception publiée (kit) ou concevoir soi-même | qualité garantie ou non ; filtres ×2 ; +20-40 h | R6 §7, S2 §3.2 |
| D12 | **Tolérance au risque 230 V** | aucun 230 V (blocs externes certifiés) ; modules à alimentation intégrée ; alimentations open frame en boîtier ; plaque de caisson DIY | architecture électronique, coût de la plaque de caisson, contrôle par un tiers | R3 §6, R4 §4 |
| D13 | **Achat d'occasion** | AVR, processeur, ampli d'appoint, enceintes secondaires ; acceptation sans garantie | levier −8 à −27 % du total | R7 §6, S1 §5.2 |
| D14 | **Sourcing hors UE** (AliExpress) | accepté pour les petites pièces, ou UE uniquement | −30-60 % sur la petite fourniture ; SAV ; droits forfaitaires | R7 §2.2 |
| D15 | **Mesure** : investissement et apprentissage | UMIK-1 + REW ; + DATS/impédance ; + VituixCAD | qualité du filtre et du réglage du caisson ; quasi indispensable avec 2 caissons | R2 §5, R7 §8 |
| D16 | **Usage PC** | bureau en champ proche, ou PC relié au salon par HDMI ; jeux (spatial sound, latence) | cahier des charges des enceintes, Atmos possible ou non | R1 §10.8, R3 §5.3 |
| D17 | **Sources et vidéo** | consoles, box, TV ; besoin de 4K/120 Hz et d'eARC | choix de l'AVR (HDMI 2.1, défaut des Denon 2020) | R3 §4.2, R7 §6.3 |
| D18 | **Évolutivité** | configuration cible d'emblée, ou montée progressive (5.1 → x.1.4) ; AVR à 9-11 canaux acheté dès le départ ? | évite de revendre l'AVR (−20-40 %) | R7 §8 |
| D19 | **Correction de pièce** souhaitée | Audyssey, Dirac (inclus ou payant), YPAO, DSP externe | choix de l'AVR ou du processeur, coût de licence | R5 §5.3, S2 T5 |
| D20 | **Complexité logicielle acceptée** (branche A) | aucune (modules finis), plugins miniDSP, SigmaStudio, Equalizer APO | temps (10-30 h), risque pour les tweeters | R4 §2.4 |
| D21 | **Bruit et encombrement admis** | ventilateurs (GAB8, NX3000D), poids des caissons (30-55 kg), place des boîtiers d'électronique | choix des amplis et des caissons | R2 §6, R7 hyp. 9 |
| D22 | **Budget temps et calendrier** ; importance de la revente et de la garantie | heures disponibles, étalement | gamme réaliste, nombre de canaux, achat en promotion | S1 §6.5, R6 §4.3 |

---

## Hypothèses et incertitudes

1. Le quota WebSearch était épuisé pendant toute la section S2. Toutes les vérifications ont été faites par lecture directe des pages (WebFetch) ; des recherches de recoupement plus larges n'ont pas été possibles.
2. Le recalcul du §3.1 remplace seulement les frontales par les bibliothèques de la même ligne (prix R5 §2.3, sauf la KEF Q3 Meta vérifiée). Les autres choix de R5 (centrale, caisson, +5 %) sont conservés. Les autres lignes (Polk XT20, Klipsch R-50M, RP-600M II) reprennent R5 sans nouvelle vérification.
3. Le surcoût des filtres de conception publiée (§3.2) est extrapolé à partir de deux exemples de prix Jantzen cités par R6 (estimation).
4. L'écart de prix MDF 18 → 22-25 mm (+30-50 %) et le coût des supports de hauteur sont des estimations.
5. Les valeurs de l'heure corrigées (§2.7) reprennent les temps de S1, eux-mêmes estimés.
6. La note OSS (TVA française appliquée au paiement chez Soundimports) n'a pas été vérifiée sur le site.
7. Cette critique ne refait pas les recherches de R1-R8. Elle signale les points à recouper ; l'absence de remarque ne vaut pas validation.

---

## Sources

**Rapports du projet** (relus le 04/12/2026) : `00-cadrage/prompt-audit.md` ; `01-recherches/R1` à `R8` ; `02-synthese/S1-modele-financier-sensibilite.md` et `S1-modele-couts.csv` (recalcul par script).

**Pages primaires consultées le 04/12/2026 (WebFetch)** :
- Audiophonics, Wondom GAB8 : https://www.audiophonics.fr/fr/modules-amplificateurs/wondom-gab8-p-18755.html
- on-mag, miniDSP Flex HT+ / HTx+ (17/11/2026) : https://on-mag.fr/index.php/multiroom/news/29180-minidsp-flex-ht-et-htx-deux-nouveaux-processeurs-compacts-dolby-atmos-et-dts-x-sur-8-canaux
- Brico Dépôt, MDF 18 mm 2,44 × 1,22 m : https://www.bricodepot.fr/p/3663602839613/panneau-de-fibres-de-bois-mdf-l-2-44-m-x-l-1-22-m-x-ep-18-mm
- LDLC, Logitech Z906 : https://www.ldlc.com/fiche/PB00113078.html
- Soundimports, Hypex NC252MP : https://www.soundimports.eu/en/nc252mp-2x250w-amp-board.html
- Audiophonics, miniDSP UMIK-1 : https://www.audiophonics.fr/fr/micros-de-mesure/minidsp-umik-1-micro-de-mesure-usb-omnidirectionnel-a-faible-bruit-p-8269.html
- Microsoft Learn, Spatial Sound (mise à jour 15/04/2026) : https://learn.microsoft.com/windows/win32/coreaudio/spatial-sound
- Soundimports, Monacor SAM-300D : https://www.soundimports.eu/en/monacor-sam-300d.html
- Soundimports, SB Acoustics SB13PFC25-4 : https://www.soundimports.eu/en/sb-acoustics-sb13pfc25-4.html
- Thomann, Behringer UMC1820 : https://www.thomann.fr/behringer_umc1820.htm
- Audiophonics, recherche Tonewinner AT-200 : https://www.audiophonics.fr/fr/recherche?search_query=tonewinner+AT-200
- KEF France, Q3 Meta : https://fr.kef.com/products/q3-meta
- Denon, manuel AVR-X3400H (index, caractéristiques, noms des pièces, face arrière) : https://manuals.denon.com/AVRX3400H/EU/EN/index.php ; https://manuals.denon.com/AVRX3400H/EU/EN/GFNFSYbsjxinov.php ; https://manuals.denon.com/AVRX3400H/EU/EN/GFNFSYejdyaxwr.php ; https://manuals.denon.com/AVRX3400H/EU/EN/GFNFSYedpbextw.php

## Sources bloquées

| Source | Problème | Donnée manquante |
|---|---|---|
| WebSearch | quota de recherches épuisé pour toute la section | recoupements : AVR 2026, ASR X3900H, prix X1800H, douane 2026, prix d'occasion |
| douane.gouv.fr (URL d'actualité « petits colis 2026 ») | HTTP 404 | confirmation du droit forfaitaire de 3 € et des frais de 2 € par catégorie |
| Manuel Denon AVR-X3400H | liste des canaux en pré-sortie absente des pages lues | aptitude réelle du X3400H comme processeur 11 canaux |
| Rappel des sources bloquées de R1-R8 et S1 | voir chaque rapport | son-video.com, eBay (ventes conclues), Leroy Merlin, THX, Audioholics, prix Tide16 et Flex HT+ en stock UE |
