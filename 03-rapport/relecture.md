# Relecture du rapport final : constats et corrections

*Étape 5 du cadrage. Éditeur final, 4 décembre 2026. Fichier relu : `03-rapport/rapport-final.md`, avant correction (9 074 mots), puis après (≈ 10 260 mots).*

## 1. Méthode

- Trois relecteurs indépendants ont rendu 84 constats : technique (24), chiffres et sources (28), rédaction (32).
- Chaque constat a été vérifié dans les fichiers du projet. S1v2 (texte et script) fait foi pour les coûts. Ont aussi servi : les CSV `S1v2-modele-couts.csv` et `S1v2-leviers-evolution-commerce.csv`, R1-R8, C1-C5, S2 et `decisions.md`.
- Les fourchettes contestées ont été recalculées en Python sur les CSV :
  - écarts au commerce, case par case ;
  - parts de l'AVR et des caissons ;
  - colonnes en conception propre ;
  - mesure de l'A-PC.
- Les plans de section des sources ont été relevés (`grep '^##'`) pour corriger les renvois.
- Aucune recherche web : tout se vérifie dans les fichiers du projet.
- Corrections appliquées par remplacements exacts, chacun contrôlé comme unique dans le texte. Copie de l'état d'avant : `/tmp/claude-0/s/836929315630/scratchpad/ed/rapport-avant.md`.
- Règle de décision :
  - constat fondé : corrigé ;
  - constat partiellement fondé : corrigé sur la partie vérifiée, rejeté sur le reste ;
  - constat infondé : rien n'est changé.
- La règle de non-recommandation (règle 4) a été vérifiée après correction : aucune formulation ne favorise une orientation, et les superlatifs ont été remplacés par des faits.

## 2. Bilan

| | Nombre |
|---|---|
| Constats reçus | 84 (3 bloquants, 40 majeurs, 41 mineurs) |
| Appliqués | 79 |
| Appliqués en partie (sous-point rejeté, justifié) | 5 |
| Rejetés en totalité | 0 |
| Bloquants ou majeurs fondés laissés sans correction | 0 |

Beaucoup de constats se recoupent d'un relecteur à l'autre : ampli stéréo pris pour Dirac, Z906, 230 V, renvois, contreplaqué, D8. Chacun est compté une fois par relecteur.

## 3. Tableau des constats

T = technique, C = chiffres et sources, R = rédaction. B = bloquant, M = majeur, m = mineur.

| # | Angle | Grav. | Constat (résumé) | Décision | Justification / correction |
|---|---|---|---|---|---|
| T1 | T | M | §4.1 : « + Dirac 149 € » sur X3900H/X4800H | appliqué | S1v2 §1.5 : les 149 € paient un ampli stéréo d'appoint ; 9 canaux amplifiés, 11.4 traités |
| T2 | T | M | Modules de protection 9-25 € recommandés sans l'avertissement BTL | appliqué | R3 §6.2 (l. 328), R4 §2.7 ; ajouté au §3.6, au §3.8 et au §8.2 |
| T3 | T | M | §4.4 : « pas de 230 V » en branche B | appliqué | les plaques secteur vont dans un coffret DIY, et l'option plaque DIY impose un câblage 230 V ; §4.4 et §8.3 corrigés |
| T4 | T | M | §0 / §4.3 / §4.4 : l'A-PC présenté « sans 230 V » | appliqué | S1v2 §3.7 : LRS-350-48 et FA251 en ambitieux |
| T5 | T | M | Variante sans 230 V présentée comme toujours possible | appliqué | S1v2 §3.6 : chiffrée en 5.1 seulement, impossible en ambitieux ; NC252MP décrit comme « alimentation secteur intégrée » |
| T6 | T | M | §7.1 : baisse du surcoût de référence attribuée à la « puissance » de l'AVR | appliqué en partie | remplacé par l'explication de S1v2 §5.4 (pré-sorties déjà présentes, deux caissons déjà comptés), avec la réserve que C4 estimait +1 400 à +2 800 € ; renvoi corrigé en C4 §5.3, car C4 n'a pas de §9. Le chiffre de ≈ 2 253 € du relecteur n'est pas repris : il ne figure pas dans S1v2 |
| T7 | T | M | Z906 « autant » que le DIY éco | appliqué | 570 € (461 € sans micro) contre 250-380 €, soit 1,2 à 2,3 fois ; S1v2 §6.3 |
| T8 | T | M | 3 cartes TPA3255 au lieu de 4 ; WDM non vérifié | appliqué | S1v2 §3.7 : 4 × 3E Audio ; C5 §1.5 : UMC1820 en 8 canaux WDM non vérifié, APO inopérant en ASIO |
| T9 | T | M | Coupure à 80 Hz donnée pour tous les satellites | appliqué | C4 §5.1 et S1v2 §1.1 : coupure à 100-120 Hz en éco et en médian ; ajouté au §1.4 et repris au §2.5 |
| T10 | T | M | Directive basse tension mal posée | appliqué | C5 §3.3, R3 §6.3 : la directive vise la mise sur le marché ; vendre ou donner l'appareil peut faire de son auteur un fabricant |
| T11 | T | M | Seuil de 3,5-4 Ω au §8.2, incohérent | appliqué | C4 §2.2 : limite à 3,2 Ω et réglage 4 Ω |
| T12 | T | M | X3400H présenté comme sûr | appliqué | C2 §2 : pré-sorties « probables » ; photo à exiger (§4.1, §4.2, §4.4) |
| T13 | T | m | « Placage au lieu de peinture » | appliqué | base médiane en vinyle (S1v2 levier 13) |
| T14 | T | m | Levier contreplaqué inversé | appliqué | levier = bouleau de négoce (≈ 75 €/m² effectif, estimation) ; les feuillus sont la base ambitieuse |
| T15 | T | m | Kit de mesure : postes qui ne totalisent pas 318,90 € | appliqué | LCR-mètre 30 € et pied 20 €, estimations (S1v2 §1.1) |
| T16 | T | m | LRS-350 présentée comme un bloc externe ; ratio faux | appliqué | C5 §3.1 : 55-70 € câblée (230 V) ; ratio de 3 à 4 contre 180-230 € |
| T17 | T | m | La 3 voies n'est pas seulement l'archétype éco ; réglage 4 Ω | appliqué | S1v2 §1.3 : base des trois gammes ; perte de puissance mentionnée (C4 l. 82) |
| T18 | T | m | Caisson ambitieux à 106 dB à 25 Hz, moins que le médian | appliqué | SPL ajoutés dans la ligne du tableau du §6.2, avec une note sur le choix du clos |
| T19 | T | m | Un AVR ne sert d'ampli derrière un DSP qu'avec des entrées analogiques | appliqué en partie | précision ajoutée (§3.3, §3.8) ; l'estimation non sourcée « rares après 2013 » n'est pas reprise |
| T20 | T | m | HDMI des AVR d'occasion trop vague | appliqué | C2 §5.2 et S1v2 §1.5 : modèles 2016-2018 sans eARC ni 4K120 ; défaut des X2700H et X3700H, adaptateur SPK618 |
| T21 | T | m | Flex HT+ en 7.2 (2e caisson en Y) ; confusion avec le Flex HT | appliqué en partie | Y et décodage du HT+ ajoutés (§4.2), Flex HT distingué (§3.4). « Flex HT d'origine arrêté » n'est pas repris, faute de source lue |
| T22 | T | m | Carte TPA3255 à 28-36 € non signalée comme estimation | appliqué | R4 §1.4 : estimation ; carte finie 24-42 € ; 40-150 h de conception |
| T23 | T | m | Boucles de masse non mentionnées | appliqué | R3 §6.2 ; ajouté aux risques de la branche A (§4.2) |
| T24 | T | m | Renvois S1v2 et S2 erronés | appliqué | voir C1-C3 |
| C1 | C | B | Renvois S1v2 décalés (§8 → §9, §6.3 → §7, §7 → §8, §3.3 → §3.5, §4 → §3.6, §1.4 → §1.5, §1.5 → §3.7, Jantzen) | appliqué | vérifié sur le plan de S1v2 ; Jantzen renvoie à [S1v2, Hypothèses n° 2 ; C1 §8] |
| C2 | C | B | Renvois R3, R4, R6, R7, R8, R1, C1, C2, C4 et C5 inexistants ou hors sujet | appliqué | plans relevés. R4 §2.1-2.7 et §1.4 ; R3 §1.5, §2.2, §3.2, §6.2 ; R8 §6.1, §6.4, §6.6 ; C5 §1.4-1.8, §2, §2.2, §3.1, §3.3 ; R7 §2.2, §5, §7, §8 ; R6 §5.3, §7 ; R1 §3.1, §5, §7.1 ; C4 §2.2, §4.3, §4.4, §5.1 ; C2 §1.1, §2, §4, §5, §6, §7 ; R5 §5. R6 §2.4 retiré du renvoi sur le timbre |
| C3 | C | M | Renvois S2 V3, V6 et V13 | appliqué | S2 §7 : Z906 = V4, KEF Q3 = V12, SB13PFC25-4 = V9 |
| C4 | C | M | 149 € pris pour Dirac | appliqué | = T1 |
| C5 | C | M | Le scénario optimisé (−2 à −31 %) omet le +8 % en conception publiée | appliqué | CSV bloc « optimise » : en publiée, de −29 à +8 % ; deux lignes « publiée » ajoutées au §5.2 |
| C6 | C | M | Part de l'AVR (19-38 %) et des caissons (15-21 %) | appliqué | recalcul sur 14 configurations : AVR 18,5-42,2 %, caissons 9,9-29,0 % ; S1v2 §3.5 ne portait que sur 6 colonnes |
| C7 | C | M | « Plus que doubler » faux à +77 % | appliqué | double en éco et en médian (+102-103 %), +77 % en ambitieux |
| C8 | C | M | Niveau de référence en médian : +14 à +57 % au lieu de +74 % | appliqué | S1v2 §5.2 hors références : +2 583 € (+74 %) en 5.1 médian |
| C9 | C | M | Fourchettes DIY/commerce tirées d'un sous-ensemble et mal rangées | appliqué | tableau du §5.2 recalculé case par case sur le bloc « commerce » du CSV (5 lignes × 4 colonnes) ; §0 aligné |
| C10 | C | M | Z906 | appliqué | = T7 |
| C11 | C | M | A-PC présentée avec le kit de mesure complet | appliqué | CSV : mesure = 109 € ; §0, §4.3 et annexe A (D12) corrigés |
| C12 | C | M | Écart A/B en 7.2.4 médian mal expliqué | appliqué | S1v2 §3.6 : électronique et décodeur à 2 231 € contre 2 198 € pour l'AVR ; l'écart vient du kit (4 478 € contre 4 893 €) |
| C13 | C | M | « Conception mixte » au lieu du design mixte de gammes D8 | appliqué | S1v2 levier 14 ; §2.4, §7.1, §8.1 et annexe A corrigés |
| C14 | C | M | Levier contreplaqué | appliqué | = T14 |
| C15 | C | M | Quatre conditions de R6 affaiblies ; contradiction avec R7 §8 | appliqué | R6 §7 cité fidèlement ; mention que la conception propre ne remplit pas la condition 1 ; réserve R6/R7 ajoutée au §8.1 |
| C16 | C | M | 230 V et nombre de cartes en A-PC ambitieuse | appliqué | = T4 et T8 |
| C17 | C | m | Kit de mesure à 318,90 € | appliqué | = T15 ; le contenu du kit réduit est précisé |
| C18 | C | m | « Pose des hauteurs » présentée hors totaux | appliqué | remplacée par les leviers de S1v2 §4.2 ; supports inclus |
| C19 | C | m | Majoration publiée de +11 à +24 % ; gain net tiré de C1 | appliqué | CSV : +10 à +27 % ; écarts du modèle 195 / 461 / 1 279 € et 340 / 901 / 2 461 € |
| C20 | C | m | Ratio DIY colonne/bibliothèque ; surcoût en ambitieux | appliqué | 1,0-1,5 (S1v2 ; 1,9 selon C1) ; +14 à +24 % en ambitieux |
| C21 | C | m | Prix de la centrale 3 voies hors modèle | appliqué | coûts de S1v2 §2 |
| C22 | C | m | Ratio « 3 à 4 fois » | appliqué | = T16 |
| C23 | C | m | « 50-70 % du contenu utile » orphelin | appliqué | R1 §3.1 : 60-80 % des dialogues |
| C24 | C | m | Ventilateur du GAB8 ; coût de l'essai | appliqué | ventilateur à vérifier ; essai à ≈ 106 € (156 € câblé) au §9.1 |
| C25 | C | m | Estimations non signalées (décote, +5 %, revente) ; ratios R6 | appliqué | « estimation » ajouté ; revente à 85 % pour un AVR acheté d'occasion ; lignes de R6 renommées |
| C26 | C | m | AVR d'occasion −13/−20 % ; plage d'heures | appliqué | −6 à −24 % (S1v2, Résumé n° 2) ; A-PC 15-30 h ; branche A +25-45 h |
| C27 | C | m | Impédance au §8.2 | appliqué | = T11 |
| C28 | C | m | Annexe C sans URL | appliqué | URL de la section Sources de S1v2 (04/12/2026) pour les prix qui pèsent dans les totaux |
| R1 | R | B | D7 et D8 confondus | appliqué | = C13 ; titre du §2.4 étendu à D8 |
| R2 | R | M | 149 € Dirac | appliqué | = T1 |
| R3 | R | M | Z906 | appliqué | = T7 ; §0 : « moins cher » |
| R4 | R | M | Tableau du §5.2 mal rangé ; Klipsch R omis | appliqué | = C9. Valeurs du CSV complet (E2 bibliothèques propre : −6 à +28 %, non −2 à +28 %) ; ligne E2 ajoutée ; Aria cité au §0 |
| R5 | R | M | Méthode « même AVR » trompeuse | appliqué | §5.1 : enceintes seules, mesure comprise, +5 % en estimation ; dilution sur le système complet (−11 / −6 %) |
| R6 | R | M | Mesure de l'A-PC | appliqué | = C11 |
| R7 | R | M | 230 V de l'A-PC | appliqué | = T4 |
| R8 | R | M | Contreplaqué | appliqué | = T14 |
| R9 | R | M | Placage face au vinyle ; « finition » classée sous 4 % | appliqué | Lecture du §7.1 et §0 : le placage fait exception (+8 %) |
| R10 | R | M | Renvois S1v2 | appliqué | = C1 |
| R11 | R | M | Gain net de la conception propre | appliqué | = C19, formulé « coûte X € de moins » |
| R12 | R | M | Composition du scénario optimisé | appliqué | = C5 ; composition de S1v2 §7 (D8, MDF, peinture, plaques DIY) |
| R13 | R | M | 3 voies « éco » ; seuil 3,5-4 Ω | appliqué | = T17 et T11 |
| R14 | R | m | §6.3 : comparaison des colonnes à conceptions différentes | appliqué | déplacée au §6.1, à conception égale (CSV) ; branche A limitée à la conception propre |
| R15 | R | m | Branche A chiffrée en conception propre seulement ; risque « archétypes » | appliqué | §4.2 et §4.4, colonne (2) |
| R16 | R | m | Flex HT et Flex HT+ ; disponibilité | appliqué | = T21 ; livraisons « annoncées fin novembre 2026, non confirmées » (S1v2, Hypothèses n° 8) |
| R17 | R | m | Tarifs Dirac confus ; fin de promotion Marantz | appliqué | 319 / 269 / 629 € ; fin de promotion dans moins d'un mois |
| R18 | R | m | Kit de mesure | appliqué | = T15 |
| R19 | R | m | Ratio de l'alimentation | appliqué | = T16 (ratio rapporté à la LRS câblée plutôt que « 4 à 5 fois ») |
| R20 | R | m | Tableau du §2.5 illisible ; coupure | appliqué | tableau remplacé par deux phrases ; coupure harmonisée |
| R21 | R | m | Explication du niveau de référence | appliqué | = T6 |
| R22 | R | m | §7.3 : X4800H d'un côté, X6800H de l'autre | appliqué | note ajoutée sous le tableau |
| R23 | R | m | §6.4 : pose et outillage | appliqué | = C18 ; outillage déjà inclus |
| R24 | R | m | 230 V, colonne (3) | appliqué | = T3 |
| R25 | R | m | Répétitions, longueur | appliqué en partie | supprimés : tableau de coûts du §4.3 (renvoi au §6.1), prose du §4.4 condensée, reprise du « −15 à +28 % », répétition 230 V du §8.3 (renvoi au §3.7). **Conservé** : le tableau du §3.8, seul endroit qui chiffre le coffret et les PCB par bloc. Les corrections imposées font tout de même passer le texte de 9 074 à ≈ 10 260 mots |
| R26 | R | m | Historique S1 v1 ; « ±805 € » | appliqué | §2.3, §6.2 et §1.3 reformulés sans S1 v1 |
| R27 | R | m | Trois phrases mal construites | appliqué | décodeur, « économise 105 à 210 € », « 514 € de plus » |
| R28 | R | m | Jugements de valeur ; titre « en une phrase » | appliqué | faits à la place des superlatifs ; rubrique renommée « Les compromis par orientation » |
| R29 | R | m | Termes non expliqués ; LCR ; notation 7.2.4 | appliqué en partie | « lit » supprimé ; FRNC, IOSS, eARC et B1 expliqués. **Rejeté** : « LCR » n'apparaît pas dans le texte (seul « LCR-mètre ») ; la notation 7.2.4, définie au §1.1 et implicite dans le titre, reste à sa place |
| R30 | R | m | Articles devant les noms d'AVR ; X1800H dans deux classes | appliqué | « le X3700H », etc. ; note sous le tableau |
| R31 | R | m | §8.1 non classé par gain ; fourchette du X2700H | appliqué | quatre premiers leviers reclassés ; X2700H : 360 € en éco, 428 € en médian |
| R32 | R | m | §9.2 « par orientation » ; D20 ; délais D11 | appliqué | livrets thématiques ; D20 : « + page HTML privée » ; délais hors UE de C5 §2.2 ajoutés au §8.3 |

Les cinq constats appliqués en partie sont T6, T19, T21, R25 et R29. Pour chacun, seule la partie vérifiable ou utile a été retenue. Les sous-points écartés sont : un chiffre absent de S1v2 (T6), une estimation non sourcée (T19), un statut commercial non lu (T21), la suppression du §3.8 (R25), et le sigle « LCR », absent du texte, ainsi que le déplacement de la notation (R29).

## 4. Points restant ouverts

1. ~~S1v2 contredit ses CSV~~ : **résolu** après la relecture. Les parts AVR/caissons (§3.5), la majoration publiée (§3.4) et les fourchettes DIY/commerce (Résumé n° 6, §6.2) ont été recalculées sur les CSV et corrigées. Le rapport final a été ajusté aux §2.4 et §2.5.
2. **Hypothèses non vérifiées**, à lever avant achat (§9.1 du rapport) :
   - pré-sorties du X3400H ;
   - 7.1 WDM de l'UCM-D2A et de l'UMC1820 avec Equalizer APO ;
   - GAB8 + Equalizer APO, et présence du ventilateur du GAB8 ;
   - Dirac et livraison effective du Flex HT+.
3. **Variante sans 230 V** : chiffrée en 5.1 seulement. Au-delà, la valeur est extrapolée (estimation).
4. **Niveau de référence en 7.2.4** : **expliqué**. La fourchette de C4 mélangeait trois cas ; pour le 7.2.4 B, la valeur comparable est d'environ +1 930 €. L'écart de ≈ 940 € avec le modèle (+988 €) se décompose dans la note de S1v2 §5.4 : amplification, caissons de base, hauteurs. Le modèle reste inchangé ; l'asymétrie de la base 11 canaux éco (X3900H + ampli stéréo) reste signalée.
5. **Statut commercial du Flex HT d'origine (799 €)** : non vérifié, donc non affirmé.
6. **Filtre « height cue » des up-firing** (relecteur technique) : on ne sait pas s'il est appliqué dans l'enceinte ou dans l'AVR. Point non tranché, sans effet sur les coûts.
7. **Longueur** : ≈ 10 260 mots. On pourrait encore gagner 5 à 10 % en fusionnant le §3.8 avec les verdicts du §3, au prix de la synthèse par bloc.
