# C4 — Vérifications techniques : impédance et sensibilité des archétypes, centrale sous TV, simulations de caissons, besoins par niveau d'écoute

*Complément C4 de l'étude de faisabilité « Système d'enceintes home-cinéma DIY » (branche A active/préamplifiée, PC compris ; branche B kit passif + ampli A/V). Rédigé le **4 décembre 2026**. Il traite les points de la critique S2 §5.1, §5.2, T15, P2 « impédance et sensibilité réelles » et P2 « simulations caissons », sous les décisions D1 (pièce de 25 m²), D4 (TV sur meuble), D5 (salon et référence chiffrés tous les deux) et D17 (pas de contrainte de volume pour les caissons). Prix en euros TTC, marché France/UE (Soundimports, relevé du 04/12/2026). Les simulations sont **calculées par l'auteur** (script Python à partir des paramètres Thiele-Small des fiches revendeur). Toute estimation est signalée. Aucune des trois orientations finales n'est recommandée.*

---

## Résumé (≤ 10 lignes)

1. **Impédance** : la centrale éco de S1 (2 × SB13PFC25-4 en parallèle) descend à **≈ 1,9 Ω** (calcul). Elle est hors spécification sur tous les AVR relevés (minimum 4 Ω, C2). **Trois archétypes sont limites (3,1-3,4 Ω)** : la centrale médiane (2 × SB15NRXC30-8 en parallèle), la colonne ambitieuse (2 × Revelator 18W en parallèle) et la centrale ambitieuse. Tous les autres restent au-dessus de 3,5 Ω.
2. **Correctif à coût nul pour la centrale éco** : câbler les deux HP en série (≈ 6,8 Ω). Sa sensibilité tombe alors à ≈ 84 dB/2,83 V, la même que celle des frontales éco. Autre option, moins chère (−29 €) : une 2 voies couchée identique à la frontale éco.
3. **La sensibilité réelle** des archétypes, après la compensation de baffle step, est de **83,5-85 dB/2,83 V en éco et en médian** (89-90 dB seulement pour les centrales à deux boomers). Ce n'est pas les 87-90 dB supposés dans R1/R3.
4. **Niveau salon (−10/−15 dB)** : 7-64 W par canal suffisent. Les satellites éco et médian sont **limités par le débattement** vers 80 Hz (86-90 dB crête à 3 m). Une coupure à 100-120 Hz sur les surround et les frontales éco résout le problème (0 €).
5. **Niveau référence (105 dB crête)** : **aucun satellite éco ou médian n'y arrive** (limite thermique 93-97 dB en continu, débattement 90-94 dB à 100 Hz). Il faut 2 boomers par canal, ≥ 87-90 dB effectifs et 150-350 W par canal.
6. **Caissons** (simulés en clos et en reflex) : le caisson éco de S1 (PCS12-4 en clos de 60 L, plaque de 100 W) donne **≈ 96 dB à 25 Hz** au point d'écoute (estimation). C'est insuffisant même à −15 dB. Le même HP en **reflex de 150 L** donne ≈ 108 dB, pour +68 €.
7. **LFE 115 dB à 25 Hz** : il faut **2 caissons reflex** de 30 cm haut de gamme (RSS315HF-4 ou UMII12-22 en 150 L), 2 reflex de 38 cm, ou 3 à 4 caissons clos. Un seul caisson clos de S1 n'y arrive dans aucune gamme.
8. **Centrale sous TV (D4)** : MTM couchée à 103-232 € (lobing : −7 à −15 dB vers 2,5 kHz pour les places latérales) ; 3 voies à médium vertical à 190-400 € en conception propre (600-740 € en conception publiée, C1) ; coaxial à 75-430 €. Le facteur limitant est la **hauteur libre sous l'écran**.
9. **Coût différentiel** (estimation) : passer du niveau salon à la référence coûte **+1 400 à +2 800 € en gamme médiane** (+23 à +93 %). Le surcoût vient surtout des caissons et, en branche B, de l'amplification externe. Les écarts entre −15 et −10 dB restent de 0 à 85 €.

---

## 1. Méthode et conventions

| Élément | Convention retenue | Justification |
|---|---|---|
| Sensibilité | dB SPL à 1 m pour 2,83 V (fiche revendeur, mesurée en demi-espace) | les AVR et les modules se comportent en sources de tension |
| Baffle step | **−5 dB** pour une enceinte posée loin des murs ; −4 dB pour une surround près d'un mur ; −2 dB pour une hauteur en applique au plafond (frontière proche) | R2 §3.5 (≈ sensibilité du boomer − 5 dB), ESP, Megann |
| Deux HP identiques | parallèle : +6 dB/2,83 V et Z/2 ; série : 0 dB/2,83 V et Z × 2. **Par watt, les deux câblages sont identiques** (+3 dB) | loi d'addition cohérente sous la fréquence de lobing |
| Distance | 3 m (−9,5 dB par rapport à 1 m) | S1 §1.1 |
| Gain de pièce des satellites | +2 dB | hypothèse S1/S2 (R3 prend +3 dB) |
| Crête et RMS | les cibles 105 dB (canaux) et 115 dB (LFE) sont des **crêtes**. Un sinus de puissance RMS P donne une crête de SPL RMS + 3 dB | convention CEA-2010 pour les caissons ; R3 prenait crête = RMS, d'où des puissances 2 fois plus élevées chez R3 |
| Impédance minimale | modèle électromécanique du boomer dans son coffret clos + 0,3 Ω de résistance de la self de filtre (minimum entre 60 Hz et 1,5 kHz). Branche tweeter supposée ≥ 4 Ω (atténuateur série) | estimation : la Zmin réelle dépend du filtre, à mesurer (DATS) |
| Caissons | modèle Thiele-Small complet, piloté en tension (Re, Le, Bl, Mms, Cms et Rms déduits de Fs, Qes, Qms, Vas, Sd), coffret clos ou reflex (pertes QL = 7). Rayonnement en demi-espace (sol) à 1 m | méthode équivalente à WinISD (R2 §5) ; WinISD n'est pas utilisable dans cet environnement |
| SPL max des caissons | min(limite de puissance, limite Xmax crête). La puissance est le minimum entre celle de la plaque et la tenue thermique RMS du HP | Xmax est strict : le Xmech réel donne souvent +2 à +4 dB, la compression thermique en retire 1 à 3 |
| Passage au point d'écoute (caissons) | SPL(1 m, 2π) − 9,5 dB (3 m) + 3 dB (caisson contre un mur) + gain de pièce G(f) = min(10·log(1 + (30/f)⁴) ; 8 dB) | **estimation** : salon de 25 m² (5,5 × 4,5 × 2,5 m), premier mode axial ≈ 31 Hz ; le plafond de +8 dB reprend l'hypothèse S2/R3 |
| Vitesse d'évent | ≤ 17 m/s à la sortie maximale (crête) | R2 §2.4 |

Script de calcul : `/tmp/claude-0/s/836929315630/scratchpad/sim/` (subs.py, spl.py, sat.py, zmin.py, lobe.py, ncost.py, misc.py ; scratchpad de session, non conservé dans le dépôt).

**Contrôle du modèle** : il a été recoupé avec les volumes publiés par Dayton (fiches Soundimports). RSS315HF-4 : Dayton annonce un F3 de 22 Hz en reflex de 128 L ; le modèle donne 22,2 Hz à 100 L et 18,8 Hz à 150 L. RSS390HF-4 : Dayton annonce un F3 de 37 Hz en clos de 81,6 L ; le modèle donne 33 Hz à 86 L. UMII15-22 : Dayton annonce 36 Hz en clos de 85 L ; le modèle donne 32,7 Hz à 93 L. UM12-22 : R2 donne 107 L et 31 Hz à Qtc 0,707 ; le modèle donne 112 L et 31,3 Hz. **Les F3 du modèle sont donc optimistes de 3 à 5 Hz (10-20 %)** par rapport à Dayton (Le, pertes du coffret et référence de niveau différents). Les SPL max, eux, ne dépendent pas de cette référence.

---

## 2. (a) Impédance minimale et sensibilité réelle des archétypes S1

### 2.1 Paramètres des HP utilisés (Soundimports, 04/12/2026)

| HP (rôle S1) | Z nom. | Re | Fs | Qts | Vas | Xmax | Sd | Sens. 2,83 V | Pe RMS | Prix TTC | Stock |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SB16PFC25-4 (F éco) | 4 Ω | 3,2 Ω | 35 Hz | 0,34 | 32,6 L | 4,5 mm | 124 cm² | 89,5 dB | 40 W | 33,45 € | rupture, retour 30/01/2027 |
| SB13PFC25-4 (C et S éco) | 4 Ω | 3,2 Ω | 44 Hz | 0,29 | 13,3 L | 4,5 mm | 87 cm² | 89 dB | 40 W | 28,45 € | rupture, retour 15/01/2027 |
| SB13PFCR25-8 (alternative 8 Ω) | 8 Ω | « 3,2 Ω » (sic) | 45 Hz | 0,33 | 13,4 L | 4,5 mm | 87 cm² | 87 dB | 40 W | 31,45 € | rupture, retour 15/01/2027 |
| SB17NRXC35-8 (F méd) | 8 Ω | 5,7 Ω | 32 Hz | 0,34 | 44,5 L | 5,5 mm | 118 cm² | 89 dB | 60 W | 72,95 € | rupture, retour 15/01/2027 |
| SB15NRXC30-8 (C et S méd) | 8 Ω | 5,7 Ω | 38 Hz | 0,33 | 20,7 L | 5 mm | 82 cm² | 88 dB | 50 W | 68,45 € | rupture, retour 07/12/2026 |
| Scan-Speak 18W/8531G00 (F amb) | 8 Ω | 5,8 Ω | 28 Hz | 0,36 | 58 L | 6,5 mm | 150 cm² | 87 dB | 60 W | 214,95 € | 10+ en stock |
| Satori MW16P-8 (C et S amb) | 8 Ω | 6,2 Ω | 29 Hz | 0,33 | 47,9 L | 6 mm | 119 cm² | 87,5 dB | 60 W | 174,95 € | rupture, retour 15/01/2027 |
| Dayton CX120-8 (H éco) | 8 Ω | 6,22 Ω | 87,5 Hz | 0,48 | 3 L | 3 mm | 52,5 cm² | 88,5 dB | 40 W | 41,95 € | 10+ en stock |
| SB16PFC25-4-COAX (H méd) | 4 Ω | 3,2 Ω | 36 Hz | 0,31 | 32,6 L | 4,65 mm | 124,7 cm² | 90 dB | 40 W | 56,95 € | 6 en stock |
| Dayton ND25FA-4 (tweeter éco) | 4 Ω | 3,2 Ω | 1 350 Hz | — | — | — | — | 90 dB | 20 W | 15,95 € | 10+ en stock |

Les pages Soundimports affichent deux prix. Le second est le prix **HT** : 28,45 / 1,21 = 23,51 € ; 33,45 / 1,21 = 27,64 € ; 72,95 / 1,21 = 60,29 €. Ce n'est pas une promotion. Le Re de 3,2 Ω affiché pour le SB13PFCR25-8 (8 Ω nominal) est **probablement une erreur de la page** : un 8 Ω a d'ordinaire un Re de 5,5-6,5 Ω. À vérifier sur la fiche SB Acoustics. **Sept HP sur dix sont en rupture**, avec des retours annoncés du 07/12/2026 au 30/01/2027 (risque de réassort déjà signalé par S2 §5.5).

### 2.2 Impédance minimale, sensibilité effective, limites de niveau

Limite thermique : SPL crête à 3 m à la puissance Pe RMS du (des) boomer(s), puis avec des crêtes brèves à 4 × Pe (+6 dB, estimation usuelle). Limite Xmax : SPL crête à 3 m quand le cône atteint Xmax, à 80 / 100 / 125 Hz. Cette limite ne dépend pas du filtre.

| Archétype S1 | Câblage | Z nom. | **Zmin estimée** | Sens. brute | **Sens. effective** (après BSC) | Limite thermique à 3 m (continu / crêtes) | Limite Xmax à 3 m (80 / 100 / 125 Hz) | Verdict impédance |
|---|---|---|---|---|---|---|---|---|
| F éco (SB16PFC25-4 + ND25FA-4, 15 L) | — | 4 Ω | 3,5 Ω | 89,5 dB | **84,5 dB** | 93 / 99 dB | 89 / 93 / 97 dB | conforme (réglage « 4ohms » sur Denon, C2) |
| F méd (SB17NRXC35-8 + SB26STC, 15 L) | — | 8 Ω | 6,0 Ω | 89 dB | **84 dB** | 97 / 103 dB | 90 / 94 / 98 dB | conforme |
| F amb (2 × 18W/8531G00, colonne 3 voies) | parallèle | 4 Ω | **3,2 Ω** | 93 dB | **87,5 dB** | 101 / 107 dB | 100 / 104 / 108 dB | **limite** (comme la KEF Q3 Meta, 3,2 Ω mini, S2) |
| **C éco (2 × SB13PFC25-4 + ND25FA-4, 20 L)** | **parallèle** | 2 Ω | **1,9 Ω** | 95 dB | 90 dB | 98 / 104 dB | 92 / 96 / 100 dB | **non conforme** (minimum 4 Ω sur tous les AVR relevés, C2 §5.1) |
| C éco corrigée | série | 8 Ω | 6,8 Ω | 89 dB | 84 dB | 98 / 104 dB | 92 / 96 / 100 dB | conforme |
| C méd (2 × SB15NRXC30-8 + SB26STC) | parallèle | 4 Ω | **3,15 Ω** | 94 dB | 89 dB | 101 / 107 dB | 92 / 96 / 100 dB | **limite (< 3,2 Ω)** |
| C amb (2 × MW16P-8, 3 voies) | parallèle | 4 Ω | 3,4 Ω | 93,5 dB | 88,5 dB | 102 / 108 dB | 97 / 101 / 105 dB | limite, acceptable |
| S éco (SB13PFC25-4 + ND25FA-4, 7 L) | — | 4 Ω | 3,5 Ω | 89 dB | 85 dB | 93,5 / 99,5 dB | 86 / 90 / 94 dB | conforme (« 4ohms ») |
| S méd (SB15NRXC30-8, 9 L) | — | 8 Ω | 6,0 Ω | 88 dB | 84 dB | 96,5 / 102,5 dB | 86 / 90 / 94 dB | conforme |
| S amb (MW16P-8, 10 L) | — | 8 Ω | 6,5 Ω | 87,5 dB | 83,5 dB | 97 / 103 dB | 91 / 95 / 99 dB | conforme |
| H éco (CX120-8, 5 L) | — | 8 Ω | 6,6 Ω | 88,5 dB | 86,5 dB | 98 / 104 dB | 78 / 82 / 86 dB (90 dB à 160 Hz) | conforme ; **couper à 150 Hz ou plus** |
| H méd (SB16PFC25-4-COAX, 5 L) | — | 4 Ω | 3,5 Ω | 90 dB | 88 dB | 96,5 / 102,5 dB | 89 / 93 / 97 dB | conforme (« 4ohms ») |

**Lecture** :
- **Sous 3,2 Ω** : la centrale éco (≈ 1,9 Ω, nettement hors spécification) et la centrale médiane (3,15 Ω, à la limite). La colonne ambitieuse est à 3,2 Ω, la centrale ambitieuse à 3,4 Ω. Ces valeurs sont **courantes dans le commerce**, mais elles imposent le réglage « 4ohms » sur un Denon. Ce réglage réduit la puissance disponible, sans chiffre publié (C2).
- **Correction de S2 §5.1** : passer la centrale éco en série ne coûte pas « environ −3 dB » mais **−6 dB par 2,83 V** (95 → 89 dB brut, 90 → 84 dB effectif). Par watt, rien ne change, et la tenue en puissance ni le débattement non plus. La centrale série a la même sensibilité effective (84 dB) que la frontale éco (84,5 dB). Le niveau de la centrale par rapport aux frontales ne pose donc aucun problème.
- **En branche A** (un canal d'ampli par voie), les modules TPA3255 sont spécifiés à 4 Ω en stéréo (R3, R8), et le JAB5 à 6 Ω (R8). La centrale éco à 2 Ω n'y est pas non plus conforme, sauf avec un canal d'ampli par boomer (+1 canal) ou en série.
- **La sensibilité effective tombe à 83,5-85 dB** pour tous les satellites à un seul boomer, contre 87-90 dB supposés dans R1 §8 et R3 §3.3. C'est la conséquence normale des boomers de 13-17 cm à 87-89,5 dB bruts. Elle double la puissance nécessaire par rapport à R3.

### 2.3 Alternatives à coût égal pour les archétypes non conformes ou limites

| Archétype | Alternative | HP (R8, Soundimports) | Écart de coût HP + filtre (estimation) | Zmin | Sens. effective | Effet |
|---|---|---|---|---|---|---|
| C éco (1,9 Ω) | **A1. Même HP, câblés en série** | 2 × SB13PFC25-4 + ND25FA-4 = 72,85 € | **0 €** (le filtre est recalculé pour 8 Ω : valeurs de selfs ×2, condensateurs ÷2) | 6,8 Ω | 84 dB | conforme ; même niveau que F éco ; lobing MTM inchangé (§3) |
| | **A2. 2 voies couchée identique à la frontale éco** | SB16PFC25-4 + ND25FA-4 = 49,40 € | **−29 €** (HP −23 €, filtre 25 € au lieu de 30 €) | 3,5 Ω | 84,5 dB | timbre identique aux frontales ; pas de lobing boomer/boomer ; un seul 16 cm, donc la moitié du débattement (−6 dB de SPL max dans le grave) |
| | A3. 2 × 8 Ω en parallèle (SB13PFCR25-8) | 2 × 31,45 + 15,95 = 78,85 € | +6 € | ≈ 3,1-3,4 Ω si Re ≈ 5,8 Ω (Re de la page douteux) | ≈ 88 dB | limite ; garde +4 dB de sensibilité |
| | A4. 2,5 voies avec les 4 Ω d'origine | 72,85 € + 1 self | +10 € | **≈ 1,9 Ω dans le grave** | 90 dB | **ne corrige pas l'impédance** : les deux HP restent en parallèle sous 300-500 Hz |
| C méd (3,15 Ω) | B1. Accepter (comme le commerce) avec « 4ohms » | — | 0 € | 3,15 Ω | 89 dB | limite |
| | B2. Série | 2 × SB15NRXC30-8 | 0 € | ≈ 12 Ω | 83 dB | sous-exploite l'ampli (−6 dB/V) ; option seulement en branche A |
| | B3. Boomers 4 Ω en série (par exemple SB15NRXC30-4, si disponible) | non relevé | ≈ 0 € (estimation) | ≈ 6,5 Ω | ≈ 83-84 dB | **à vérifier** : référence 4 Ω non vue dans R8 |
| F amb (3,2 Ω) | C1. Accepter (3 voies du commerce équivalentes) ; en référence, ampli externe à 4 Ω | — | 0 € | 3,2 Ω | 87,5 dB | — |
| | C2. Boomers en série | 2 × 18W/8531G00 | 0 € | ≈ 12 Ω | 81,5 dB | inadapté (−6 dB/V) |

---

## 3. (b) Centrale horizontale pour une TV sur meuble (D4)

### 3.1 Le lobing d'une MTM couchée, chiffré

Deux boomers jouent ensemble jusqu'à la fréquence de coupure fc. Hors axe, leurs trajets diffèrent de d·sin θ (d = entraxe des boomers). Le premier creux apparaît quand sin θ = c / (2·d·fc). Sur un canapé 3 places à 3 m, les places latérales sont à ±0,65 m, soit **±12°**. Une place en bout de canapé (≈ 1 m) est à ±18°.

| Entraxe des boomers d | fc | 1er creux | Atténuation de la paire de boomers à 15° / 25° / 35° |
|---|---|---|---|
| 18 cm (deux 10-11 cm serrés) | 1,5 kHz | 39° | −1,9 / −6,0 / −16 dB |
| 18 cm | 2,5 kHz | 22° | −6,3 / −15 / −2,9 dB |
| **23,5 cm (deux 13 cm + tweeter 25 mm : archétype éco)** | 1,5 kHz | 29° | −3,5 / −14 / −11 dB |
| 23,5 cm | **2,5 kHz** | **17°** | **−15** / −3,8 / 0 dB |
| 28 cm (deux 15-16 cm : archétype médian) | 2 kHz | 17° | −14 / −4,1 / 0 dB |
| 28 cm | 2,5 kHz | 14° | −17 / −0,5 / −2,1 dB |

*Calcul de l'auteur (deux sources ponctuelles) : pire cas à la fréquence de coupure exacte. Le tweeter comble en partie le creux dans la zone de raccordement.*

**Lecture** : avec des boomers de 13-16 cm et une coupure à 2-2,5 kHz, le creux tombe **entre 14 et 17°**, c'est-à-dire **sur les places latérales**. Abaisser la coupure à 1,5 kHz repousse le creux à 23-29°, mais demande un tweeter à Fs basse (le ND25FA-4 a une Fs de 1 350 Hz : 1,5 kHz est trop bas pour lui ; un tweeter à Fs ≤ 800 Hz ou à guide d'onde convient mieux).

### 3.2 Options et coûts (estimation, prix R8 du 04/12/2026)

Hauteur utile : une centrale posée sur le meuble doit tenir dans l'espace libre sous l'écran. Selon le pied de la TV, cet espace fait souvent 6-20 cm (**estimation**, à mesurer sur place). Les hauteurs ci-dessous sont des ordres de grandeur extérieurs (parois de 18-19 mm).

| Option | Exemple éco (HP + filtre) | Exemple médian (HP + filtre) | Hauteur extérieure mini | Lobing horizontal | Points forts / faibles |
|---|---|---|---|---|---|
| **MTM couchée (2 voies)** | 2 × SB13PFC25-4 **en série** + ND25FA-4 : 72,85 + 30 = **≈ 103 €** | 2 × SB15NRXC30-8 + SB26STC : 171,85 + 60 = **≈ 232 €** | ≈ 16-17 cm (13 cm) ; ≈ 19 cm (15 cm) | creux à 14-17° vers 2-2,5 kHz (§3.1) | la plus basse et la moins chère ; dispersion horizontale dégradée |
| **2,5 voies couchée** | 2 × SB13PFCR25-8 + ND25FA-4 : 78,85 + 40 = **≈ 119 €** | 2 × SB15NRXC30-8 + SB26STC, 2e boomer coupé vers 400 Hz : 171,85 + 70 = **≈ 242 €** | idem MTM | lobing **reporté sous ≈ 400 Hz**, où il est sans effet (λ/2 > d) ; reste un raccordement boomer/tweeter décentré | presque le prix d'une MTM ; **Zmin des 2 HP en parallèle dans le grave** : 8 Ω obligatoires (≈ 3,1-3,4 Ω) |
| **2 voies simple couchée** (= frontale) | SB16PFC25-4 + ND25FA-4 : 49,40 + 25 = **≈ 74 €** | SB17NRXC35-8 + SB26STC : 107,90 + 50 = **≈ 158 €** | ≈ 20 cm (16-17 cm) | boomer/tweeter à ≈ 13 cm : creux vers 30° à 2,5 kHz | timbre identique aux frontales ; SPL max 6 dB sous la MTM dans le grave |
| **3 voies, médium vertical** (médium au-dessus du tweeter, entre deux boomers) | 2 × SB13PFCR25-8 (coupure 400-500 Hz) + médium 10-13 cm (FSL-0512R01-08 24,95 € ou PA130-8 33,45 €) + ND25FA-4 = 103-112 € + filtre 3 voies 60-80 € + chambre de médium 10 € = **≈ 175-200 €** | 2 × SB15NRXC30-8 + dôme médium Dayton RS52FN-8 (62,95 €) + SB26STC = 234,80 € + filtre 100-150 € = **≈ 335-385 €** ; publiées : **617-739 €** (Troels Discovery Center, SEAS Center Prestige, C1) | **≈ 24-26 cm** (médium + tweeter empilés) | quasi nul horizontalement (coupure boomers 400-500 Hz) | meilleure dispersion ; la plus haute ; filtre 3 voies à concevoir (DATS indispensable) |
| **Coaxial seul** | SB13PFC25-4-COAX (54,95 €) + filtre 20 € = **≈ 75 €** | SB15BAC30-8-COAX (139,95 €) + filtre 40 € = **≈ 180 €** | ≈ 17-19 cm | aucun (source ponctuelle) | symétrique et compact ; un seul cône (SPL max limité, comme la 2 voies simple) ; tweeter différent des frontales |
| **Coaxial + 2 boomers** (principe KEF Q6 Meta, C1) | SB13PFC25-4-COAX + 2 × SB13PFCR25-8 : 117,85 + 60 = **≈ 178 €** | SB15BAC30-8-COAX + 2 × SB15NRXC30-8 : 276,85 + 100-150 = **≈ 377-427 €** ; ambitieux : Satori MT19CP-8 (279,95 €) + 2 × MW16P-8 ≈ 630 € de HP | ≈ 17-19 cm | quasi nul (boomers coupés à 300-500 Hz) | basse et sans lobing ; filtre 3 voies ; mélange d'impédances 4/8 Ω à gérer |

**Rappels des conceptions publiées (C1 §4)** : CT 323 (large bande, 160-164 €, niveau salon seulement), Yamuna (2 voies verticale, 328-334 €, 81 dB), Mirach Center (440-456 €). S1 compte 143 € (éco) et 310 € (médian) pour la centrale. Une option sans lobing coûte **+35 à +100 € en éco et +25 à +120 € en médian** en conception propre (3 voies ou coaxial + boomers), et **+300 à +430 €** en conception publiée.

**Pose sur meuble** (règles générales, estimation) : aligner le baffle sur le bord avant du meuble pour limiter la réflexion sur le plateau ; incliner de 5-10° vers les oreilles si la centrale est basse ; poser sur des patins découplants.

---

## 4. (c) Caissons : simulations en clos et en reflex (pièce de 25 m², D17)

### 4.1 Paramètres T/S des HP simulés (Soundimports, 04/12/2026)

| Gamme | HP | Ø | Z | Re | Fs | Qts | Vas | Xmax | Sd | **Vd** | Sens. | Pe RMS | Prix TTC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Éco | Dayton **PCS12-4** (S1) | 30 cm | 4 Ω | 3,5 Ω | 30 Hz | 0,67 | 88,9 L | 7 mm | 487 cm² | 341 cm³ | 90,6 dB | 180 W | 66,95 € |
| Éco | GRS 12SW-4HE | 30 cm | 4 Ω | 3,9 Ω | 22 Hz | 0,43 | 80,4 L | 12,5 mm | 507 cm² | 634 cm³ | 84,5 dB | 250 W | 83,95 € |
| Éco | Dayton SD315A-88 (8 + 8 Ω, en parallèle 4 Ω) | 30 cm | 4 Ω | 3,1 Ω | 24,2 Hz | 0,33 | 151,7 L | 7 mm | 523 cm² | 366 cm³ | 89,6 dB | 120 W | 114,95 € |
| Éco-méd. | Dayton DCS305-4 | 30 cm | 4 Ω | 3,3 Ω | 24,2 Hz | 0,40 | 92,3 L | 9,3 mm | 499 cm² | 464 cm³ | 90,5 dB | 250 W | 159,95 € |
| Médian | Dayton **RSS315HF-4** (S1) | 30 cm | 4 Ω | 3,1 Ω | 24,2 Hz | 0,39 | 84,1 L | 14,3 mm | 515 cm² | 736 cm³ | 90,3 dB | 400 W | 299,95 € (rupture, retour 22/01/2027) |
| Médian | Dayton UMII12-22 (2 + 2 Ω, série 4 Ω) | 30 cm | 4 Ω | 4,2 Ω | 31 Hz | 0,56 | 53 L | 22 mm | 528 cm² | 1 162 cm³ | 88,6 dB | 600-800 W | 299,95 € |
| Médian | SB Acoustics SB34NRX75-6 | 34 cm | 6 Ω | 4,2 Ω | 19 Hz | 0,40 | 260 L | 11 mm | 508 cm² | 559 cm³ | 90 dB | 200 W | 219,95 € |
| Ambitieux | Dayton **UMII15-22** (S1, série 4 Ω) | 38 cm | 4 Ω | 4,2 Ω | 29 Hz | 0,70 | 96 L | 24 mm | 791 cm² | 1 898 cm³ | 88,5 dB | 800-900 W | 379,95 € |
| Ambitieux | Dayton RSS390HF-4 | 38 cm | 4 Ω | 3,0 Ω | 19,5 Hz | 0,43 | 212 L | 14 mm | 830 cm² | 1 161 cm³ | 91,2 dB | 500 W | 389,95 € |
| Ambitieux (pro) | **SB Audience NERO-15SW800** | 38 cm | 8 Ω | 5,3 Ω | 31 Hz | 0,34 | 137 L | 14,3 mm | 861 cm² | 1 228 cm³ | 96 dB | 800 W | 369,95 € |
| Méd.-amb. (pro) | SB Audience ROSSO-15SW800 | 38 cm | 8 Ω | 5,2 Ω | 45 Hz | 0,46 | 87,6 L | 11,3 mm | 850 cm² | 959 cm³ | 99,2 dB | 800 W | 279,95 € |
| Éco-méd. (pro) | SB Audience BIANCO-15SW400 | 38 cm | 8 Ω | 5,6 Ω | 41 Hz | 0,48 | 111,5 L | 9,2 mm | 845 cm² | 777 cm³ | 99 dB | 400 W | 199,95 € |
| Référence R2 | Dayton UM12-22 (série 4 Ω) | 30 cm | 4 Ω | 3,2 Ω | 26,2 Hz | 0,59 | 46,8 L | 19 mm | 491 cm² | 933 cm³ | 86,7 dB | 600 W | page Soundimports en 404 (remplacé par l'UMII12-22) |

La gamme SB Audience (pro) relevée chez Soundimports ne compte aucun 30 cm. Ses HP de 15″ ont une Fs de 31-45 Hz et une sensibilité de 96-99 dB. Ils sont conçus pour le reflex « PA » et **ne descendent pas sous 25-30 Hz** sans très grand coffret.

### 4.2 Alignements : volume et F3 (anéchoïque, sans gain de pièce)

| HP | Clos Qtc 0,707 | Clos Qtc 0,8 | Clos Qtc 0,9 | Reflex (alignement plat, ondulation ≤ 1 dB) |
|---|---|---|---|---|
| PCS12-4 | impossible (Qts 0,67) | 212 L, 32,7 Hz | 112 L, 34,3 Hz | pas d'alignement plat ; 150 L accordé à 24 Hz : F3 21,5 Hz avec bosse de +2,9 dB |
| GRS 12SW-4HE | 47 L, 36,4 Hz | 33 L, 37,8 Hz | 24 L, 39,8 Hz | 100 L / 15,5 Hz → 27 Hz ; 150 L / 17 Hz → 16 Hz |
| SD315A-88 | 44 L, 51 Hz | 32 L, 53 Hz | — | 150 L / 24 Hz → 24,6 Hz ; 200 L / 21,5 Hz → 21,8 Hz |
| DCS305-4 | 42 L, 43 Hz | 30 L, 45 Hz | 22 L, 47 Hz | 100 L / 22,5 Hz → 23 Hz ; 150 L / 19,5 Hz → 19,5 Hz |
| RSS315HF-4 | 36 L, 44 Hz | 26 L, 45 Hz | 19 L, 47 Hz | 100 L / 22 Hz → 22,2 Hz ; **150 L / 19 Hz → 18,8 Hz** ; 200 L / 17 Hz → 16,8 Hz |
| UMII12-22 | 93 L, 38,9 Hz | **52 L, 39,8 Hz** | 34 L, 41 Hz | 100 L / 22,5 Hz → 21,8 Hz ; **150 L / 19,5 Hz → 18,2 Hz** |
| SB34NRX75-6 | 119 L, 34 Hz | **85 L, 35 Hz** | 63 L, 36,7 Hz | 150 L / 19,5 Hz → 24 Hz ; **200 L / 19,5 Hz → 20,9 Hz** ; 300 L / 17,5 Hz → 17,6 Hz |
| UMII15-22 | impossible (Qts 0,70) | 316 L, 29,9 Hz | **148 L, 31,1 Hz** (100 L : Qtc ≈ 0,98, 32,5 Hz) | seulement 300 L / 15 Hz → 23 Hz plat ; **300 L / 18 Hz → 15,8 Hz** (+1,4 dB) |
| RSS390HF-4 | 124 L, 32,3 Hz | 86 L, 33 Hz | 62 L, 34,5 Hz | 150 L / 20 Hz → 22 Hz ; **250 L / 18 Hz → 17,7 Hz** |
| NERO-15SW800 | 42 L, 64 Hz | — | — | 200 L / 26,5 Hz → 26,7 Hz ; **300 L / 23 Hz → 22,8 Hz** |
| ROSSO-15SW800 | 63 L, 70 Hz | — | — | 300 L / 26,5 Hz → 26,1 Hz |
| BIANCO-15SW400 | 95 L, 61 Hz | — | — | 300 L / 26,5 Hz → 25,8 Hz |
| UM12-22 (R2) | 112 L, 31,3 Hz | 57 L, 32 Hz | 36 L, 33,5 Hz | 150 L / 15,5 Hz → 14,4 Hz |

Rappel du §1 : ces F3 sont optimistes de 3 à 5 Hz par rapport aux simulations publiées par Dayton. Les HP à Qts bas (SD315A-88, SB Audience) ne conviennent pas au clos. Les HP à Qts élevé (PCS12-4, UMII15-22) conviennent mal au reflex, sauf en très grand coffret.

### 4.3 SPL maximal (crête) au point d'écoute, 25 m², caisson contre un mur

Plaques : SPA100-D 100 W en éco, SAM-300D 300 W / 4 Ω en médian (≈ 200 W retenus sous 6 Ω), FA501 500 W / 4 Ω en ambitieux (≈ 250 W retenus sous 8 Ω, estimation). « 1 m » = SPL crête simulé à 1 m en demi-espace, plaque de S1. « Écoute » = estimation au canapé à 3 m (§1).

| Gamme | HP et charge | F3 | 1 m : 25 Hz | Écoute 20 Hz | **Écoute 25 Hz** | Écoute 31,5 Hz | Écoute 40 Hz | Écoute 63 Hz | Limite dominante | Évent (17 m/s) |
|---|---|---|---|---|---|---|---|---|---|---|
| Éco | **PCS12-4, clos 60 L (S1)** | 37,5 Hz | 98 dB | 95,5 | **96,4** | 98,2 | 100,9 | 106,8 | Xmax sous 50 Hz | — |
| Éco | PCS12-4, clos 112 L | 34,3 Hz | 98 dB | 95,5 | 96,4 | 98,2 | 100,9 | 105,9 | Xmax | — |
| Éco | **PCS12-4, reflex 150 L / 24 Hz** | 21,5 Hz | 109,5 dB | 102,0 | **107,8** | 105,5 | 104,7 | 107,1 | Xmax à 31-40 Hz, puissance au-delà | Ø 14 cm, L ≈ 40 cm |
| Éco | GRS 12SW-4HE, clos 50 L | 36,4 Hz | 100 dB | 98,0 | 98,4 | 99,2 | 100,4 | 102,2 | puissance (84,5 dB) | — |
| Éco | GRS 12SW-4HE, reflex 150 L / 19 Hz | 17,2 Hz | 107 dB | 108,5 | 105,4 | 103,2 | 102,3 | 102,3 | puissance (100 W) | Ø 14 cm, L ≈ 77 cm |
| Éco | SD315A-88, reflex 150 L / 22 Hz | 29,3 Hz* | 110 dB | 107,8 | 108,7 | 104,5 | 104,6 | 106,7 | Xmax | Ø 13 cm, L ≈ 42 cm |
| Éco-méd. | DCS305-4, clos 60 L | 42,9 Hz | 101 dB | 98,2 | 99,1 | 100,5 | 101,8 | 104,1 | Xmax / puissance | — |
| Éco-méd. | DCS305-4, reflex 150 L / 19,5 Hz | 19,5 Hz | 108 dB | 109,3 | 106,7 | 104,7 | 103,9 | 104,4 | puissance | Ø 15 cm, L ≈ 86 cm |
| Médian | **RSS315HF-4, clos 65 L (S1)** | 44,6 Hz | 105 dB | 102,2 | **103,1** | 104,9 | 106,0 | 107,8 | Xmax sous 40 Hz | — |
| Médian | **RSS315HF-4, reflex 150 L / 19 Hz** | 18,8 Hz | 112 dB | 114,0 | **110,3** | 108,7 | 107,9 | 108,2 | Xmax à 25 Hz, puissance au-delà | Ø 17 cm, L ≈ 110 cm (ou évent plat replié) |
| Médian | UMII12-22, clos 55 L | 39,5 Hz | 103,5 dB | 101,0 | 101,8 | 103,2 | 104,9 | 106,8 | **puissance** (Xmax : 108,8 dB à 1 m) | — |
| Médian | UMII12-22, reflex 150 L / 19,5 Hz | 18,2 Hz | 111 dB | 112,1 | 109,2 | 107,7 | 107,1 | 107,0 | puissance | Ø 17 cm, L ≈ 106 cm |
| Médian | SB34NRX75-6, clos 85 L | 34,8 Hz | 102 dB | 99,8 | 100,7 | 102,5 | 105,2 | 110,2 | Xmax | — |
| Médian | SB34NRX75-6, reflex 200 L / 19,5 Hz | 20,9 Hz | 110 dB | 113,5 | 108,5 | 106,6 | 107,5 | 110,2 | Xmax | Ø 16 cm, L ≈ 63 cm |
| Ambitieux | **UMII15-22, clos 100 L (S1)** | 32,5 Hz | 108 dB | 105,3 | **106,4** | 108,2 | 109,9 | 110,5 | puissance (Xmax : 113 dB à 1 m) | — |
| Ambitieux | UMII15-22, clos 150 L | 31,1 Hz | 109 dB | 106,6 | 107,6 | 108,8 | 109,8 | 110,1 | puissance | — |
| Ambitieux | **UMII15-22, reflex 300 L / 18 Hz** | 15,8 Hz | 115 dB | 115,4 | **113,1** | 112,1 | 111,5 | 110,4 | puissance | Ø 18 cm, L ≈ 65 cm |
| Ambitieux | RSS390HF-4, clos 90 L | 32,7 Hz | 109 dB | 106,2 | 107,1 | 108,8 | 111,6 | 112,5 | Xmax | — |
| Ambitieux | RSS390HF-4, reflex 250 L / 18 Hz | 17,7 Hz | 115 dB | 118,1 | 113,2 | 112,2 | 113,0 | 112,4 | Xmax / puissance | Ø 19 cm, L ≈ 87 cm |
| Ambitieux (pro) | NERO-15SW800, reflex 300 L / 23 Hz | 22,8 Hz | 118,5 dB | 115,5 | **117,0** | 113,6 | 112,2 | 112,8 | puissance (250 W / 8 Ω) | Ø 25 cm, L ≈ 71 cm |
| Méd.-amb. (pro) | ROSSO-15SW800, reflex 300 L / 26,5 Hz | 26,1 Hz | 119,5 dB | 106,7 | 117,9 | 115,5 | 113,8 | 114,5 | sous Fb : Xmax et chute rapide | Ø 25 cm, L ≈ 53 cm |
| Référence | UM12-22, clos 57 L, 500 W | 32 Hz | 107 dB | 104,3 | 105,2 | 106,6 | 107,5 | 108,2 | Xmax | — |

\* SD315A-88 : F3 de l'alignement simulé à 150 L / 22 Hz, réglage choisi pour le SPL plutôt que pour la platitude (200 L / 21,5 Hz donne 21,8 Hz).

**Avec une plaque plus puissante** (P = Pe du HP), l'UMII12-22 en clos gagne +3 dB (104,9 dB à 25 Hz) et en reflex +3 dB (112,2 dB). L'UMII15-22 en reflex atteint 115,2 dB, et la NERO-15SW800 (800 W) 121,5 dB. Les HP limités par Xmax (PCS12-4, RSS315HF-4, SB34NRX75-6 en clos) ne gagnent rien.

**Lecture** :
- **En clos, le SPL à 20-30 Hz est fixé par Vd (Sd × Xmax)**, quelle que soit l'égalisation (Linkwitz transform, Sub EQ). La limite Xmax ne dépend que du HP et du coffret. Les 30 cm à faible Xmax (PCS12-4 : 341 cm³) plafonnent à 96-98 dB à 25 Hz au canapé. Les HP longue course (UMII12-22 : 1 162 cm³ ; UMII15-22 : 1 898 cm³) ne sont limités que par la plaque.
- **Le reflex gagne 7 à 12 dB autour de l'accord** à HP égal. C'est le levier « à coût égal » le plus fort de toute l'étude : il ne demande que du bois (+1,2 m² de panneau, ≈ +70 €). D17 lève la contrainte de volume, mais un reflex de 150-300 L pèse 40-70 kg (estimation) et demande un évent de 0,6 à 1,1 m (évent plat replié ou deux évents).
- Le **caisson éco de S1** est le point faible du modèle : **96 dB à 25 Hz**, soit −19 dB sous la référence LFE et en dessous même du niveau salon −15 dB (100 dB).
- Le **caisson médian de S1** (RSS315HF-4, clos 65 L) donne 103 dB à 25 Hz : il suffit à −15 dB, pas à −10 dB. Notons que S1 associe ce HP à faible Qts (0,39), naturellement fait pour le reflex, à un clos.

### 4.4 Nombre de caissons nécessaires (même modèle, placés pour s'additionner, +6 dB par doublement)

| Caisson | Coût unitaire (estimation) | N pour 100 dB à 25 Hz (−15) | N pour 105 dB (−10) | **N pour 115 dB (LFE référence) à 25 Hz** | N pour 115 dB à 31,5 Hz |
|---|---|---|---|---|---|
| PCS12-4, clos 60 L (S1) | 308 € (S1 : 293 €) | 2 | 3 | **9** | 7 |
| PCS12-4, reflex 150 L | 376 € | 1 | 1 | 3 | 3 |
| GRS 12SW-4HE, reflex 150 L | 393 € | 1 | 1 | 4 | 4 |
| DCS305-4, reflex 150 L | 469 € | 1 | 1 | 3 | 4 |
| RSS315HF-4, clos 65 L (S1) | 686 € (S1 : 681 €) | 1 | 2 | **4** | 4 |
| RSS315HF-4, reflex 150 L | 769 € | 1 | 1 | **2** | 3 |
| UMII12-22, reflex 150 L | 769 € | 1 | 1 | 2 | 3 |
| SB34NRX75-6, reflex 200 L | 720 € | 1 | 1 | 3 | 3 |
| UMII15-22, clos 100 L (S1) | 1 193 € (S1 : 1 232 €) | 1 | 1 | **3** | 3 |
| UMII15-22, reflex 300 L | 1 457 € | 1 | 1 | **2** | 2 |
| RSS390HF-4, reflex 250 L | 1 413 € | 1 | 1 | 2 | 2 |
| NERO-15SW800, reflex 300 L (FA501) | 1 447 € | 1 | 1 | **1** (117 dB, 115,5 à 20 Hz) | 2 |

Coût unitaire : HP + plaque S1 (149,95 / 249,95 / 499,95 €) + panneau de 25 mm (surface calculée, +20 % de renforts ; 30 / 34 / 65 €/m², **estimation** : le MDF de 25 mm n'est pas relevé, S2 §2.8) + finition S1 + accessoires S1 + évent 20 € (estimation).

**Lecture** :
- La somme de N caissons (+20·log N) suppose des signaux en phase au point d'écoute. Avec des caissons sur des murs opposés (placement Welti, R1), le gain réel à 25-40 Hz est plutôt **+4 à +6 dB** par doublement (estimation). Le principal bénéfice de deux caissons est l'**homogénéité d'une place à l'autre** (R1). Sur un Denon, des réglages indépendants par caisson demandent au moins un X3900H (C2).
- Avec le grave redirigé (bass management), le caisson reçoit aussi le grave des satellites. La somme peut dépasser 115 dB (≈ 120 dB en phase, R1 §3.6, source forum). Les marges ci-dessus sont donc des minimums.

---

## 5. (d) Besoins par niveau d'écoute (D5)

### 5.1 Puissance par canal et sensibilité requise (satellites, 3 m, +2 dB de pièce)

Puissance d'ampli RMS à l'impédance nominale pour atteindre la crête visée (crête = RMS + 3 dB).

| Archétype | Sens. eff. | Z | **−15 dB (90 dB crête)** | **−10 dB (95 dB crête)** | **Référence (105 dB crête)** | Atteignable ? (thermique / Xmax à 100 Hz) |
|---|---|---|---|---|---|---|
| F éco | 84,5 | 4 Ω | 20 W | 64 W | 639 W | non : 93-99 / 93 dB |
| F méd | 84 | 8 Ω | 11 W | 36 W | 359 W | non : 97-103 / 94 dB |
| F amb | 87,5 | 4 Ω | 10 W | 32 W | 320 W | presque : 101-107 / 104 dB |
| C éco (série) | 84 | 8 Ω | 11 W | 36 W | 359 W | non : 98,5-104,5 / 96 dB |
| C méd | 89 | 4 Ω | 7 W | 23 W | 227 W | presque : 101,5-107,5 / 96 dB à 100 Hz |
| C amb | 88,5 | 4 Ω | 8 W | 25 W | 255 W | presque : 102-108 / 101 dB |
| S éco | 85 | 4 Ω | 18 W | 57 W | 570 W | non : 93,5-99,5 / 90 dB |
| S méd | 84 | 8 Ω | 11 W | 36 W | 359 W | non : 96,5-102,5 / 90 dB |
| S amb | 83,5 | 8 Ω | 13 W | 40 W | 402 W | non : 97-103 / 95 dB |
| H éco | 86,5 | 8 Ω | 6 W | 20 W | 202 W | non dans le grave (82 dB à 100 Hz) ; coupure ≥ 150 Hz |
| H méd | 88 | 4 Ω | 9 W | 29 W | 286 W | non : 96,5-102,5 / 93 dB |

**Sensibilité effective requise pour 105 dB crête à 3 m** (calcul) : 92,5 dB avec 50 W / 8 Ω ; **89,5 dB avec 100 W** ; 86,5 dB avec 200 W ; 83,5 dB avec 400 W.

**Débattement requis pour 105 dB crête à 3 m** (Vd = Sd × Xmax, enceinte en espace libre / contre un mur) : **348 / 174 cm³ à 80 Hz**, 223 / 111 cm³ à 100 Hz, 155 / 77 cm³ à 120 Hz. À −10 dB : 110 / 55 cm³ à 80 Hz. À −15 dB : 62 / 31 cm³. À comparer avec un SB17NRXC35-8 (65 cm³), un SB16PFC25-4 (56 cm³) et un SB13PFC25-4 (39 cm³).

**Lecture** :
- **−15 dB** : tous les archétypes conviennent, avec 6-20 W par canal (tout AVR, tout module TPA3116/TPA3255).
- **−10 dB** : 20-64 W par canal. Un AVR d'entrée de gamme suffit en 8 Ω. Les archétypes éco en 4 Ω (57-64 W en mode « 4ohms ») sont à la limite (estimation : la puissance tous canaux chargés des AVR d'entrée de gamme n'est pas publiée). **Le débattement limite les satellites à 86-90 dB à 80 Hz** : il faut couper à **100 Hz (frontales éco et médianes) et à 120 Hz (surround)**, ce qui charge un peu plus le caisson. Coût : 0 €.
- **Référence** : 200-640 W par canal, pour des HP de 40-60 W RMS. Les archétypes à un boomer de 13-17 cm ne peuvent pas y arriver. Il faut, pour LCR et idéalement pour les surround : **2 boomers de 16-18 cm (ou un 20-25 cm) par canal**, une sensibilité effective ≥ 87-90 dB, une coupure à 80-100 Hz et 150-350 W par canal. Ce sont des 2,5 voies, des MTM ou des 3 voies, voire des HP « pro » à pavillon (Klipsch 96 dB dans le commerce, R5). Les hauteurs sont souvent réglées 2-3 dB plus bas en pratique (estimation).

### 5.2 Caissons par niveau (25 Hz au canapé, §4.4)

| Niveau | Cible LFE (crête) | Éco | Médian | Ambitieux |
|---|---|---|---|---|
| −15 dB | 100 dB | S1 (PCS12-4 clos) : **insuffisant** (96 dB) → 1 reflex 150 L | S1 (RSS315HF-4 clos) : suffisant (103 dB) | S1 (UMII15-22 clos) : suffisant (106 dB) |
| −10 dB | 105 dB | 1 PCS12-4 reflex 150 L (108 dB) | S1 : −2 dB → 1 reflex 150 L (110 dB) ou 2 clos | S1 : suffisant (106 dB) |
| Référence | 115 dB | 3 reflex 150 L (PCS12-4 ou DCS305-4) | **2 RSS315HF-4 ou UMII12-22 reflex 150 L** | 2 UMII15-22 reflex 300 L, ou 3 clos 100 L, ou 1 NERO-15SW800 reflex 300 L |

### 5.3 Coût différentiel estimé par rapport à S1 (gamme médiane, estimation)

Base S1 : 5.1 médian B + AVR neuf = **3 003 €** ; 7.2.4 médian B + AVR neuf = **6 359 €** ; A actif 5.1 = **3 972 €** ; A 7.2.4 = **6 142 €**.

| Poste | −15 dB | −10 dB | Référence 5.1 (B) | Référence 7.2.4 (B) | Référence en branche A |
|---|---|---|---|---|---|
| Enceintes : 2e boomer par canal (+72,95 € de HP, +0,25 m² de coffret ≈ 13 €, +30 € de filtre, +5 €) | 0 € | 0 € (coupure 100-120 Hz) | LCR 3 × ≈ 120-150 € + S 2 × 120 € = **≈ 630 €** | LCR ≈ 390 € + S 4 × 120 € + H 4 × ≈ 60 € = **≈ 1 110 €** | idem B (+1 canal d'ampli par boomer si actif, inclus ci-dessous) |
| Amplification | 0 € | 0 € | X1800H (pas de pré-sorties, C2) → **X3900H 1 499 €** (+850 €) **+ ampli 5 × ≈ 150 W / 8 Ω** : 3 × Wondom AAM8 (89 €) + 2 × LRS-350-48 (39,90 €) + boîtier et câblage 100 € ≈ **450 €** → **≈ +1 300 €** (Emotiva BasX A7 du commerce : 899 £, R3) | X4800H (pré-sorties 11.4) conservé ; l'ampli stéréo de 149 € est remplacé par un ampli 11 canaux DIY (6 × AAM8 + 3 alimentations + boîtier ≈ 800 €) → **≈ +650 €** | JAB6 (4 × 300 W / 4 Ω) déjà en place ; alimentations à renforcer : **≈ +80 à +160 €** |
| Caissons | éco : PCS12-4 reflex 150 L **+68 €** ; médian 0 € | éco +68 € ; médian : 1 reflex 150 L **+83 €** (ou 2e clos +706 €) | 1 clos (686 €) → 2 RSS315HF-4 reflex 150 L (1 538 € + câble 20 €) = **+872 €** | 2 clos (1 372 €) → 2 reflex 150 L (1 538 €) = **+166 €** | identique à B |
| **Total différentiel** | **0 à +68 €** | **+68 à +83 €** | **≈ +2 800 € (+93 %)** | **≈ +1 930 € (+30 %)** | 5.1 : **≈ +1 580 € (+40 %)** ; 7.2.4 : **≈ +1 400 € (+23 %)** |

En gamme éco, la référence exige 3 caissons reflex (≈ +830 € par rapport à S1, 5.1) et une refonte complète des satellites (les HP de 13-16 cm à 40 W ne suffisent pas). En gamme ambitieuse, les satellites sont proches de la référence (101-108 dB). L'écart porte surtout sur les caissons (5.1 : 1 clos de 100 L → 2 reflex de 300 L, ≈ +1 720 €) et sur l'ampli externe en branche B.

**Lecture** : l'écart entre −15 et −10 dB est négligeable (0-85 €) si l'on corrige le caisson éco et la fréquence de coupure. **La référence change de catégorie** : elle double presque le budget d'un 5.1 médian en branche B. Ce surcoût se répartit en trois tiers à peu près égaux : enceintes, amplification (AVR à pré-sorties + ampli externe) et caissons. En 7.2.4, l'AVR 11 canaux de S1 a déjà des pré-sorties et deux caissons sont déjà comptés : l'écart relatif tombe à +23-30 %. La branche A est moins pénalisée sur l'amplification, puisqu'elle a déjà un canal d'ampli de forte puissance par voie.

---

## 6. Corrections à reporter dans S1 v2 (constats, sans orientation)

| # | Constat | Correction proposée | Impact coût |
|---|---|---|---|
| 1 | Centrale éco à ≈ 1,9 Ω | câblage série (0 €) ou 2 voies couchée (−29 €) | 0 à −29 € |
| 2 | Centrale médiane à 3,15 Ω | signaler « limite » ; réglage « 4ohms » | 0 € |
| 3 | Sensibilité effective 83,5-85 dB (et non 87-90 dB) | refaire les puissances de R3 §3.3 avec ces valeurs | — |
| 4 | Caisson éco 96 dB à 25 Hz | reflex 150 L (PCS12-4 ou GRS 12SW-4HE) | +68 à +85 € par caisson |
| 5 | Caisson médian (HP à Qts 0,39 en clos) | reflex 150 L pour −10 dB | +83 € par caisson |
| 6 | Hauteur éco CX120-8 | coupure ≥ 150 Hz dans l'AVR | 0 € |
| 7 | Panneaux de caisson en 18 mm | 25 mm (coûts unitaires du §4.4) | +15 à +60 € par caisson (estimation) |
| 8 | Référence 105/115 dB non chiffrée | ligne « référence » : +1 400 à +2 800 € en médian | voir §5.3 |

---

## Hypothèses et incertitudes

1. **Paramètres T/S** : ils viennent des pages Soundimports, pas des fiches PDF des fabricants (sauf l'UM12-22, fiche Dayton). Dispersion usuelle entre lots et après rodage : ±10-20 % (R2). Certaines pages se contredisent : UMII15-22 à 800 ou 900 W, clos à 85 L / F3 36 Hz ou 3,8 pi³ / F3 34 Hz ; UMII12-22 à 600 ou 800 W. Le Re de 3,2 Ω du SB13PFCR25-8 est probablement faux.
2. **Satellites** : leur Qms n'est pas publié sur les pages lues. Un Qms de 4 a été supposé pour déduire Qes. L'effet sur la Zmin est inférieur à 0,1 Ω (elle est dominée par Re). La Zmin du système dépend du filtre réel (tweeter, correction de baffle step) : elle reste **à mesurer** (DATS, R2/D12).
3. **Baffle step** : les −5 dB sont une moyenne (3-6 dB selon la proximité des murs). Une centrale sur meuble contre un mur perd moins (3-4 dB) : sa sensibilité effective peut être 1-2 dB meilleure.
4. **Passage au point d'écoute des caissons** : −9,5 dB + 3 dB (mur) + G(f) plafonné à +8 dB. C'est une **estimation** : dans une pièce de 25 m², le grave est dominé par les modes, avec des écarts de ±10 dB d'une place à l'autre. Les valeurs « 1 m » sont les plus robustes. Une pièce ouverte sur une autre réduit fortement le gain de pièce : −3 à −8 dB à 20-30 Hz (estimation).
5. **Xmax strict** : il est conservateur (Xmech > Xmax ; distorsion de 10 % souvent atteinte vers 1,2-1,5 × Xmax). La compression thermique n'est pas modélisée (−1 à −3 dB à pleine puissance). Les deux effets se compensent en partie.
6. **Modèle de simulation** : il ne remplace pas WinISD ou Hornresp. Il ignore les pertes d'absorption du coffret et les résonances d'évent (un évent de 1,1 m résonne vers 150 Hz : à vérifier). Ses F3 sont 3-5 Hz plus bas que les simulations Dayton.
7. **Coûts** : le MDF de 25 mm, les évents, l'ampli externe DIY et les filtres 3 voies sont estimés. L'AAM8 (2 × 300 W / 4 Ω) a été pris à ≈ 150 W / 8 Ω, sans vérification. La conversion de l'Emotiva BasX A7 (899 £) n'est pas faite.
8. **Cibles** : 105 dB crête par canal et 115 dB LFE sont les valeurs de R1. Le grave redirigé peut faire dépasser 115 dB au caisson.
9. **Hauteur libre sous la TV** : 6-20 cm est un ordre de grandeur non vérifié. Elle décide de l'option de centrale possible (3 voies ≈ 25 cm, coaxial ou MTM ≈ 16-19 cm).
10. **Stocks** : 7 HP satellites sur 10 et le RSS315HF-4 sont en rupture au 04/12/2026 (retours annoncés jusqu'au 30/01/2027).

---

## Sources

Relevés du 04/12/2026 (prix TTC ; le second prix affiché est le HT, ratio 1,21).

**Haut-parleurs satellites (Soundimports)**
- SB Acoustics SB13PFC25-4 : https://www.soundimports.eu/en/sb-acoustics-sb13pfc25-4.html
- SB Acoustics SB16PFC25-4 : https://www.soundimports.eu/en/sb-acoustics-sb16pfc25-4.html
- SB Acoustics SB13PFCR25-8 : https://www.soundimports.eu/en/sb-acoustics-sb13pfcr25-8.html
- SB Acoustics SB17NRXC35-8 : https://www.soundimports.eu/en/sb-acoustics-sb17nrxc35-8.html
- SB Acoustics SB15NRXC30-8 : https://www.soundimports.eu/en/sb-acoustics-sb15nrxc30-8.html
- Scan-Speak Revelator 18W/8531G00 : https://www.soundimports.eu/en/scan-speak-18w-8531g00.html
- SB Acoustics Satori MW16P-8 : https://www.soundimports.eu/en/sb-acoustics-mw16p-8.html
- Dayton Audio CX120-8 : https://www.soundimports.eu/en/dayton-audio-cx120-8.html
- SB Acoustics SB16PFC25-4-COAX : https://www.soundimports.eu/en/sb-acoustics-sb16pfc25-4-coax.html
- Dayton Audio ND25FA-4 : https://www.soundimports.eu/en/dayton-audio-nd25fa-4.html

**Haut-parleurs de caisson**
- Dayton RSS315HF-4 (Soundimports) : https://www.soundimports.eu/en/dayton-audio-rss315hf-4.html ; recoupement Loudspeaker Database : https://loudspeakerdatabase.com/Dayton/RSS315HF-4 ; Parts Express : https://www.parts-express.com/Dayton-Audio-RSS315HF-4-12-Reference-Series-HF-Subwoofer-4-Ohm-295-464
- Dayton PCS12-4 : https://www.soundimports.eu/en/dayton-audio-pcs12-4.html
- Dayton UMII15-22 : https://www.soundimports.eu/en/dayton-audio-umii15-22.html
- Dayton UMII12-22 : https://www.soundimports.eu/en/dayton-audio-umii12-22.html
- Dayton RSS390HF-4 : https://www.soundimports.eu/en/dayton-audio-rss390hf-4.html
- Dayton SD315A-88 : https://www.soundimports.eu/en/dayton-audio-sd315a-88.html
- Dayton DCS305-4 : https://www.soundimports.eu/en/dayton-audio-dcs305-4.html
- GRS 12SW-4HE : https://www.soundimports.eu/en/grs-12sw-4he.html
- SB Acoustics SB34NRX75-6 : https://www.soundimports.eu/en/sb-acoustics-sb34nrx75-6.html
- SB Audience NERO-15SW800 : https://www.soundimports.eu/en/sb-audience-nero-15sw800.html
- SB Audience ROSSO-15SW800 : https://www.soundimports.eu/en/sb-audience-rosso-15sw800.html
- SB Audience BIANCO-15SW400 : https://www.soundimports.eu/en/sb-audience-bianco-15sw400.html
- SB Audience, liste de la marque : https://www.soundimports.eu/en/brands/sb-audience/
- Dayton UM12-22, fiche PDF : https://www.daytonaudio.com/images/resources/295-512--dayton-audio-um12-22-specifications.pdf

**Rapports du projet** : R1 §3.6 et §6 (cibles SPL, deux caissons) ; R2 §1.3, §2.4, §3.5, §5 (T/S, évents, baffle step, outils) ; R3 §3.3-3.5 (puissances, plaques, amplis) ; R8 §1 (prix des HP), §6 (amplis) ; C1 §4 (centrales publiées) ; C2 §1-§5 (pré-sorties, sorties caisson, 4 Ω) ; S1 §1.3-§2 et `S1-modele-couts.csv` (archétypes et totaux) ; S2 §2.8, §5.1-5.2, T15.

**Méthodes (références générales déjà citées par R2)** : ESP, « Baffle step » : https://www.sound-au.com/bafflestep.htm ; A. Megann, « Baffle step compensation » : https://t-linespeakers.org/tech/bafflestep/bstepcompo.html ; subwoofer-builder.com (WinISD, vitesse d'évent) : https://www.subwoofer-builder.com/WinISD.htm

## Sources bloquées

| Source | Problème | Donnée manquante |
|---|---|---|
| Soundimports, Dayton UM12-22 | HTTP 404 (référence retirée, remplacée par l'UMII12-22) | prix et disponibilité de l'UM12-22 (T/S pris sur la fiche PDF Dayton) |
| SB Audience, HP de caisson de 30 cm | aucune référence trouvée (recherche web + liste Soundimports, page 1 sur 3) | un 30 cm SB Audience à comparer aux Dayton ; pages 2 et 3 de la liste non lues |
| Fiches PDF SB Acoustics (SB13PFCR25-8, SB15NRXC30-8…) | non consultées (crédits limités) | Re réel du SB13PFCR25-8 ; Qms et courbes d'impédance des satellites |
| Satori L12RE/XFC, SB26STC, TW29DN-8 | non consultés | sensibilité et impédance des tweeters (raccordement, Zmin dans l'aigu) |
| WinISD / Hornresp | non exécutables dans cet environnement | simulation de contrôle par un outil reconnu (remplacée par un modèle Python, §1) |
| Hypex FA501, Wondom AAM8 (puissance sous 8 Ω) | non revérifiés | puissance réelle des plaques et modules sous 6-8 Ω |
| Notices Denon (puissance en mode « 4ohms ») | non publiée (C2) | perte réelle de puissance des AVR avec les archétypes de 4 Ω |
