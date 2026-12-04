# R8 — Base de prix BOM détaillée et sourcée (décembre 2026)

> Section R8 de l'étude de faisabilité « Système d'enceintes home-cinéma DIY ». Prix relevés le **04/12/2026**, en euros TTC, marché France/UE, **hors frais de port** sauf mention. Ce document est une **base de données de prix** réutilisable par S1 (modélisation financière). Il ne recommande aucune orientation.

## Résumé (10 lignes)

1. **Haut-parleurs** (prix unitaires, Soundimports NL, recoupés avec Audiophonics FR à ±1 € près) : tweeter **15-25 €** (budget) / **30-55 €** (médian) / **70-200 €** (ambitieux) ; boomer 13-17 cm **17-35 € / 45-100 € / 110-340 €** ; coaxial 13-16 cm **42-65 € / 88-155 € / 200-480 €** ; HP caisson 25-38 cm **60-150 € / 190-300 € / 310-450 €** ; radiateur passif 25-38 cm **50-90 € / 110-170 € / 170-350 €**.
2. **Filtre passif** : selfs 3-45 €, condensateurs film 1-30 € (au-delà = « audiophile »), électrolytiques bipolaires 1-6 €, résistances 1-7 € ; soit 12-60 € (satellite) à 50-250 € (3 voies) par enceinte (R3).
3. **Coffret** : MDF 18 mm **23-34 €/m²** en grande surface (petits formats), contreplaqué feuillus 18 mm **44 €/m²**, eucalyptus 18 mm **34 €/m²** ; panneaux nécessaires : ≈ 0,4-0,7 m² par satellite, 1,5-2,5 m² par caisson 30-38 cm.
4. **Consommables par enceinte** (colle, vis, amortissant, bornier, câblage interne, évent) : **10-25 €** (budget) à **40-80 €** (ambitieux) ; finitions **5-15 €** (peinture) à **30-60 €** (placage, laque).
5. **Câble HP** : **0,41-0,60 €/m** (2 × 2,5 mm², bobine 100 m) à **1,7-3 €/m** au détail ; câble encastrable sans halogène (FRNC) **2,2-4,7 €/m**.
6. **Amplification** : TPA3116 2 × 50 W **8-27 €** ; TPA3255 2 × 160-300 W **50-125 €** ; module **6 canaux 3 × TPA3255 159 €** ; **10 canaux Wondom GAB8 (USB 7.1) 79 €** ; Hypex/ICEpower/Purifi **110-650 €** par module ; plaque caisson **150-700 €**.
7. **DSP** : ADAU1701 **20-90 €** ; miniDSP 2x4 HD **270-279 €** ; Dayton DSP-408 **259-313 €** ; miniDSP Flex HT (HDMI, 8 canaux, sans décodage Atmos) **799 €**. Alimentations : blocs externes 24-48 V **27-110 €**, open frame Mean Well **16-80 €**.
8. **Sortie multicanal PC** : 7.1 analogique carte mère **0 €** ; carte USB 7.1 **50-150 €** ; interface Behringer UMC1820 **169 €** ; convertisseur USB → 8 sorties analogiques Wondom **57,90 €**.
9. **AVR neufs** (R5) : 5.2 **499 €**, 7.2 Atmos **649-1 449 €**, 9.x/11.4 **990-3 690 €** ; **occasion** (annonces Leboncoin) : Denon X1700H/X2700H **400-550 €**, X3700H/X4500H **680-720 €**, X4700H **1 150 €**. Processeurs Atmos à pré-sorties : Tonewinner AT-200 7.2.4 **1 190 €**.
10. Les écarts budget → ambitieux sont **× 5 à × 10 sur les haut-parleurs** et **× 10 à × 20 sur l'électronique** ; le bois et les consommables pèsent peu (≈ 10-20 % d'une enceinte budget, < 10 % d'une enceinte ambitieuse).

---

## 0. Méthode, fournisseurs et conventions

### 0.1 Fournisseurs relevés

| Fournisseur | Pays | Rôle dans cette base | Port France | Remarques |
|---|---|---|---|---|
| **Soundimports** (soundimports.eu) | Pays-Bas (UE) | source principale HP, filtres, accessoires, modules, DSP (4 333 références relevées) | **8,45 €**, gratuit dès **199 €**, 2-4 jours ouvrés (page « Shipping & returns », 04/12/2026) | prix affichés TTC (données structurées « lowPrice ») ; TVA appliquée : voir § Hypothèses |
| **Audiophonics** (audiophonics.fr) | France | modules ampli, DSP, alimentations, câbles, borniers, HP Dayton, processeurs | partie fixe + partie variable selon poids (calculé au panier) | prix TTC et HT affichés ; sert de recoupement |
| **Castorama** (castorama.fr) | France | panneaux bois, colles, vis, isolants, peintures, placage adhésif | variable ; retrait magasin possible ; service de découpe annoncé | certaines offres sont de la marketplace (« mkp ») |
| **Thomann** (thomann.de/fr) | Allemagne (UE) | câble HP au mètre et en bobine, interface audio | port offert dès 69 € | — |
| **LDLC** (ldlc.com) | France | cartes son 7.1 | — | — |
| **Leboncoin** | France | prix demandés d'AVR d'occasion | — | prix **demandés** (et non prix de vente conclus) |
| R5 / R3 (rapports du projet) | — | AVR neufs, cartes son, plaques caisson | — | repris par renvoi, non re-relevés |

### 0.2 Conventions

- **Bas / Médian / Haut** : « bas » = premier prix fonctionnel et raisonnable (pas le gadget le moins cher) ; « médian » = choix « value » réputé dans la communauté DIY ; « haut » = gamme premium encore cohérente pour du home-cinéma (on exclut les références exotiques à > 500 € l'unité, citées à titre indicatif seulement).
- Prix **à l'unité** sauf mention « paire » / « lot ».
- Les URL Soundimports suivent le schéma `https://www.soundimports.eu/en/<référence>.html` ; la référence de page est donnée dans la colonne « Réf. page ». Toutes consultées le 04/12/2026.
- « (estimation) » = valeur non sourcée par un relevé, à confirmer.

---

## 1. Haut-parleurs

### 1.1 Tweeters (dôme 19-29 mm, AMT, compression)

| Gamme | Modèle | Type | Prix | Réf. page Soundimports | Recoupement |
|---|---|---|---|---|---|
| Bas | Dayton ND20FA-6 | dôme 20 mm néodyme | 14,95 € | dayton-audio-nd20fa-6 | Audiophonics 13,89 € |
| Bas | **Dayton ND25FA-4** | dôme 25 mm | **15,95 €** | dayton-audio-nd25fa-4 | Audiophonics **14,90 €** |
| Bas | Dayton ND25FW-4 | dôme 25 mm + guide d'onde | 17,95 € | dayton-audio-nd25fw-4 | — |
| Bas | Peerless BC25SC55-04 | dôme 25 mm | 22,95 € | peerless-by-tymphany-bc25sc55-04 | — |
| Bas | Dayton DC25T-8 | dôme 25 mm | 22,95 € | dayton-audio-dc25t-8 | — |
| Bas | Peerless BC25SC06-04 | dôme + guide d'onde | 24,95 € | peerless-by-tymphany-bc25sc06-04 | — |
| Bas | SB Acoustics SB19ST-C000-4 | dôme 19 mm | 25,95 € | sb-acoustics-sb19st-c000-4 | — |
| Médian | Peerless XT25SC90-04 | anneau (ring radiator) | 26,95 € | peerless-by-tymphany-xt25sc90-04 | — |
| Médian | SB Acoustics SB26ST-C000-5 | dôme textile 26 mm | 30,95 € | sb-acoustics-sb26st-c000-5 | — |
| Médian | Dayton DC28F-8 | dôme 28 mm | 31,45 € | dayton-audio-dc28f-8 | — |
| Médian | **SB Acoustics SB26STC-C000-04** | dôme textile 26 mm (référence « value ») | **34,95 €** | sb-acoustics-sb26stc-c000-04 | — |
| Médian | Dayton AMT Mini-8 | AMT | 36,45 € | dayton-audio-amt-mini-8 | — |
| Médian | SB21SDCN-C000-4 | dôme 21 mm | 39,95 € | sb-acoustics-sb21sdcn-c000-4 | — |
| Médian | Scan-Speak Discovery D2604/830000 | dôme 26 mm | 44,95 € | scan-speak-d2604830000 | — |
| Médian | Seas Prestige 27TFFNC/G (H1396) | dôme 27 mm | 47,95 € | seas-27tffnc-g | — |
| Médian | SB26ADC-C000-4 | dôme alu/céramique | 52,45 € | sb-acoustics-sb26adc-c000-4 | — |
| Médian | Scan-Speak Discovery R2604/832000 | anneau | 52,95 € | scan-speak-r2604-832000 | — |
| Médian | Redcatt AMT2838 | AMT | 52,95 € | redcatt-amt2838 | — |
| Médian | SB29RDAC-C000-4 | anneau 29 mm | 56,95 € | sb-acoustics-sb29rdac-c000-4 | — |
| Haut | Seas Prestige 27TDFC (H1189) | dôme textile 27 mm | 86,95 € | seas-27tdfc | — |
| Haut | SB26STWGC-4 | dôme + guide d'onde | 84,95 € | sb-acoustics-sb26stwgc-4 | — |
| Haut | Scan-Speak Discovery D2608/913000 | dôme 26 mm | 93,45 € | scan-speak-d2608-913000 | — |
| Haut | Satori TW29D-B | dôme 29 mm | 142,95 € | sb-acoustics-satori-tw29d-b | — |
| Haut | Scan-Speak Illuminator D3004/602200 | dôme 30 mm | 149,95 € | scan-speak-d3004602200 | — |
| Haut | Satori TW29DN-8 / TW29RN | dôme / anneau | 154,95 € / 174,95 € | sb-acoustics-tw29dn-8 / sb-acoustics-tw29rn | — |
| Haut | Mundorf AMTU40W1.2 | AMT | 189,95 € | mundorf-amtu40w11 | — |
| Haut | Seas Excel T25CF001 | dôme | 199,95 € | seas-t25cf001 | — |
| Compression (option pavillon) | SB Audience Bianco-25CD-P / Bianco-34CD-T | moteur 1" / 1,4" | 24,95 € / 56,45 € | sb-audience-bianco-25cd-p / -34cd-t | — |

**Fourchettes de chiffrage — tweeter (unité) : bas 15-25 € (médiane 18 €) ; médian 30-57 € (médiane 40 €) ; haut 85-200 € (médiane 150 €).**

### 1.2 Boomers / bas-médiums 10-18 cm

| Gamme | Modèle | Ø | Prix | Réf. page Soundimports | Recoupement |
|---|---|---|---|---|---|
| Bas | Dayton TCP115-4/-8 | 10 cm | 16,95 € | dayton-audio-tcp115-4 | Audiophonics 16,89 € |
| Bas | Visaton W 170 | 17 cm | 23,45 € | visaton-w-170 | — |
| Bas | SB12PFC25-4 | 12 cm | 27,45 € | sb-acoustics-sb12pfc25-4 | — |
| Bas | **SB13PFC25-4/-8** | 13 cm | **28,45 €** | sb-acoustics-sb13pfc25-4 | — |
| Bas | Peerless SDS-P830656 | 13-17 cm | 29,95 € | peerless-by-tymphany-sds-p830656 | — |
| Bas | Dayton DC130B-4 | 13 cm | 31,45 € | dayton-audio-dc130b-4 | — |
| Bas | **SB16PFC25-4/-8** | 16 cm | **33,45 €** | sb-acoustics-sb16pfc25-8 | — |
| Bas/Médian | Dayton DSA135-8 / DSA175-8 | 13 / 17 cm | 41,95 € / 64,95 € | dayton-audio-dsa135-8 / -dsa175-8 | — |
| Médian | SB15SFCR39-8 | 15 cm | 47,45 € | sb-acoustics-sb15sfcr39-8 | — |
| Médian | Dayton RS125-8 | 13 cm | — | — | Audiophonics 55,00 € |
| Médian | Scan-Speak Discovery 15W/8424G00 | 15 cm | 63,95 € | scan-speak-15w-8424g00 | — |
| Médian | SB15NRXC30-8 | 15 cm | 68,45 € | sb-acoustics-sb15nrxc30-8 | — |
| Médian | Dayton RS150P-8A | 15 cm | 72,45 € | dayton-audio-rs150p-8a | — |
| Médian | **SB17NRXC35-8 / SB17MFC35-8** | 17 cm | **72,95 €** | sb-acoustics-sb17nrxc35-8 | — |
| Médian | Scan-Speak Discovery 18W/8424G00 | 18 cm | 74,95 € | scan-speak-18w-8424g00 | — |
| Médian | Dayton RS150-8 | 15 cm | 82,95 € | dayton-audio-rs150-8 | — |
| Médian | SB17NBAC35-4 | 17 cm | 84,95 € | sb-acoustics-sb17nbac35-4 | — |
| Médian | Dayton RS180-8 | 18 cm | 99,95 € | dayton-audio-rs180-8 | Audiophonics RS180S-8 109,90 € |
| Haut | SB17CRC35-8 | 17 cm | 109,95 € | sb-acoustics-sb17crc35-8 | — |
| Haut | Seas Prestige CA15RLY (H1216) / CA18RLY | 15 / 18 cm | 124,95 € | seas-ca15rly / seas-ca18rly | — |
| Haut | Seas Prestige ER18RNX-8 | 18 cm | 144,95 € | seas-er18rnx-8 | — |
| Haut | Satori MW13P-8 / MW16P-8 / MR16P-8 | 13 / 16 cm | 166,95 € / 174,95 € / 189,95 € | sb-acoustics-mw13p-8 / -mw16p-8 / -mr16p-8 | — |
| Haut | Scan-Speak Revelator 15W/8531K00 / 18W/8531G00 | 15 / 18 cm | 199,95 € / 214,95 € | scan-speak-15w-8531k00 / -18w-8531g00 | — |
| Haut (indicatif) | Purifi PTT4.0X08-NFC-01 / Satori MW16TX-8 / Illuminator 18WU/8747T00 | 10-18 cm | 299,95 € / 299,95 € / 339,95 € | purifi-ptt40x08-nfc-01 / sb-acoustics-satori-mw16tx-8 / scan-speak-18wu-8747t00 | — |

**Fourchettes — boomer 13-17 cm (unité) : bas 17-35 € (médiane 30 €) ; médian 45-100 € (médiane 73 €) ; haut 110-215 € (médiane 170 €), « hors norme » 300-340 €.**

### 1.3 Médiums (3 voies)

| Gamme | Modèle | Type | Prix | Réf. page |
|---|---|---|---|---|
| Bas | FSL-0512R01-08 / PA130-8 | cône 10-13 cm | 24,95 € / 33,45 € | (catégorie mid-range-woofer) |
| Bas | SB13PFCR25-8 (utilisé en médium) | cône 13 cm | 31,45 € | sb-acoustics-sb13pfcr25-8 |
| Médian | SB Audience Bianco-8MW125 | cône 8" pro | 62,45 € | sb-audience-bianco-8mw125 |
| Médian | Dayton RS52FN-8 | dôme médium 52 mm | 62,95 € | (catégorie mid-range-woofer) |
| Médian | Scan-Speak Discovery 15W/8434G00 / 15M/4624G00 | cône 15 cm | 69,95 € / 83,95 € | scan-speak-15w8434g00 / scan-speak-15m-4624g00 |
| Médian | Dayton Epique E150MR-4 | cône 15 cm | 89,95 € | (catégorie mid-range-woofer) |
| Haut | Scan-Speak Discovery D7608/920000 | dôme 75 mm | 99,95 € | scan-speak-d7608-920000 |
| Haut | Satori MR13P-8 / MD60N-6 | cône 13 cm / dôme 60 mm | 179,95 € / 174,95 € | sb-acoustics-mr13p-8 / sb-acoustics-satori-md60n-6 |
| Haut | Scan-Speak Revelator 15M/8631G00 | cône 15 cm | 199,95 € | scan-speak-15m-8631g00 |

**Fourchettes — médium (unité) : bas 25-35 € ; médian 60-90 € ; haut 100-200 €.**

### 1.4 Coaxiaux (centrale compacte, surround, plafond Atmos)

| Gamme | Modèle | Ø | Prix | Réf. page |
|---|---|---|---|---|
| Bas | Dayton CX120-8 | 12 cm | 41,95 € | dayton-audio-cx120-8 |
| Bas | Peerless SLS-P85S25CP05-08 | 13 cm | 44,95 € | peerless-by-tymphany-sls-p85s25cp05-08 |
| Bas | **SB13PFC25-4-COAX / SB16PFC25-4-COAX** | 13 / 16 cm | **54,95 € / 56,95 €** | sb-acoustics-sb13pfc25-4-coax / -sb16pfc25-4-coax |
| Bas | SB16PFCR25-4-COAX | 16 cm | 64,95 € | sb-acoustics-sb16pfcr25-4-coax |
| Médian | PRV 6CX380-4 SLIM / 8CX380-4 SLIM | 16 / 20 cm (pro) | 87,95 € / 99,95 € | prv-audio-6cx380-4-slim / -8cx380-4-slim |
| Médian | Redcatt CX6F140F | 16 cm | 93,45 € | redcatt-cx6f140f |
| Médian | SB15BAC30-8-COAX | 15 cm | 139,95 € | sb-acoustics-sb15bac30-8-coax |
| Médian | Sica 6,5 C 1,5 CP | 16 cm | 154,95 € | sica-65-c-15-cp |
| Haut | Seas Prestige L12RE/XFC | 12 cm | 199,95 € | seas-l12re-xfc |
| Haut | Morel Integra 624 | 16 cm | 229,95 € | morel-integra-624 |
| Haut | Seas MR18REX/XF / T18REX/XFC | 18 cm | 264,95 € / 274,95 € | seas-mr18rex-xf / seas-t18rex-xfc |
| Haut | Satori MT19CP-8 | 19 cm | 279,95 € | sb-acoustics-mt19cp-8 |
| Haut (indicatif) | Seas Excel C16N001/F / C16NX001/F | 16 cm | 369,95 € / 479,95 € | seas-c16n001-f / seas-c16nx001-f |

**Fourchettes — coaxial (unité) : bas 42-65 € ; médian 88-155 € ; haut 200-280 € (Excel 370-480 €).**

### 1.5 HP de plafond / encastrables (tout faits, pour comparaison avec un coaxial DIY)

| Gamme | Modèle | Format | Prix | Prix unitaire | Réf. page |
|---|---|---|---|---|---|
| Bas | Dayton CS620CT (ligne 70 V) | 16,5 cm 2 voies, **paire** | 109,95 € | 55 € | (catégorie built-in-speakers) |
| Bas | Dayton ME650C | 16,5 cm 2 voies, **paire** | 131,95 € | 66 € | idem |
| Médian | Dayton ME620C | 16,5 cm 2 voies, **paire** | 195,95 € | 98 € | idem |
| Médian | Dayton ME820C | 20 cm 2 voies, **paire** | 227,45 € | 114 € | idem |
| Médian | Dayton ME625W / ME825W (mural) | 16,5 / 20 cm, **paire** | 269,45 € / 281,45 € | 135-141 € | idem |
| Médian | Dayton ME525MTM (LCR mural) | **unité** | 159,95 € | 160 € | idem |
| Haut | QI 65 CW Stereo / QI 80 CP | unité | 299,95 € / 359,95 € | 300-360 € | idem |

URL catégorie : https://www.soundimports.eu/en/home-audio/speakers/built-in-speakers/ (04/12/2026). Pour un HP plafond **DIY**, compter un coaxial (§ 1.4) + un petit filtre (§ 2) + un caisson arrière en MDF (≈ 0,3 m², § 3) + une grille (§ 4.5) ; voir la fiche type au § 9.

### 1.6 HP de caisson 20-46 cm

| Gamme | Modèle | Ø | Prix | Réf. page | Recoupement |
|---|---|---|---|---|---|
| Bas | GRS 10SW-4 / 12SW-4 | 25 / 30 cm | 39,95 € / 41,95 € | grs-10sw-4 / grs-12sw-4 | — |
| Bas | Dayton PCS10-4 / **PCS12-4** | 25 / 30 cm | 59,95 € / **66,95 €** | dayton-audio-pcs10-4 / -pcs12-4 | — |
| Bas | SB26SFCL38-4 | 26 cm | 72,95 € | sb-acoustics-sb26sfcl38-4 | — |
| Bas | GRS 12SW-4HE / 10SW-4HE | 30 / 25 cm | 83,95 € / 99,95 € | grs-12sw-4he / grs-10sw-4he | — |
| Bas | Peerless SLS-P830668 / -669 | 25-30 cm | 89,95 € / 99,95 € | peerless-by-tymphany-sls-p830668 / -669 | — |
| Bas/Médian | Dayton SD315A-88 | 30 cm | 114,95 € | dayton-audio-sd315a-88 | — |
| Bas/Médian | SW26SFC38-4 (faible profondeur) | 26 cm | 119,95 € | sb-acoustics-sw26sfc38-4 | — |
| Médian | Dayton DCS255-4 / DCS305-4 / DCS385-4 | 25 / 30 / 38 cm | 144,95 € / 159,95 € / 259,95 € | dayton-audio-dcs255-4 / -dcs305-4 / -dcs385-4 | — |
| Médian | SB29NRX75-6 | 29 cm | 189,95 € | sb-acoustics-sb29nrx75-6 | — |
| Médian | Faital 10RS350-4P / 15PR400-8P (pro) | 25 / 38 cm | 189,95 € / 279,95 € | faitalpro-10rs350-4p / -15pr400-8p | — |
| Médian | SB34NRX75-6 | 34 cm | 219,95 € | sb-acoustics-sb34nrx75-6 | — |
| Médian | Dayton UMII10-22 / **UMII12-22** | 25 / 30 cm | 239,95 € / **299,95 €** | dayton-audio-umii10-22 / (UMII12-22) | — |
| Médian | Dayton **RSS265HF-4** | 25 cm | **259,95 €** | dayton-audio-rss265hf-4 | Audiophonics **259,90 €** |
| Médian | Dayton **RSS315HF-4** | 30 cm | **299,95 €** | dayton-audio-rss315hf-4 | Audiophonics **299,90 €** |
| Médian | SW26DAC76-4 | 26 cm | 299,95 € | sb-acoustics-sw26dac76-4 | — |
| Haut | Dayton RSS315HO-4 | 30 cm | 359,95 € | dayton-audio-rss315ho-4 | Audiophonics 328,10 € |
| Haut | Scan-Speak Discovery 26W/4558T00 / 30W/4558T00 | 26 / 30 cm | 319,95 € / 349,95 € | scan-speak-26w-4558t00 / -30w-4558t00 | — |
| Haut | Dayton Signature SS12-22 | 30 cm | 349,95 € | dayton-audio-ss12-22 | — |
| Haut | Dayton UMII15-22 | 38 cm | 379,95 € | dayton-audio-umii15-22 | — |
| Haut | Dayton RSS390HF-4 | 38 cm | 389,95 € | dayton-audio-rss390hf-4 | Audiophonics 379,90 € |
| Haut | Dayton SDX10 / UMII18-22 / SDX12 | 25 / 46 / 30 cm | 399,95 € / 449,95 € / 549,95 € | (catégorie subwoofer) | — |

**Fourchettes — HP caisson (unité) : bas 60-120 € (25-30 cm) ; médian 145-300 € ; haut 320-450 € (SDX12 550 €).**

### 1.7 Radiateurs passifs

| Ø | Bas | Médian | Haut |
|---|---|---|---|
| 13-17 cm (satellites, enceinte PC compacte) | Dayton ND140-PR 19,95 € ; SB13PFCR-00 21,95 € ; SB16PFCR-00 22,95 € | Dayton DSA135-PR 24,45 € ; DSA175-PR 28,95 € ; SB15SFCR-00 32,95 € | Purifi PTT5.25PR / PTT6.5PR 129,95 € |
| 20-22 cm | SB20PFCR-00 29,95 € ; DS215-PR 33,45 € | DSA215-PR 38,45 € ; SB23MFCL-0 92,45 € | RSS210-PR 99,95 € ; Seas SP22R 129,95 € |
| 25-27 cm | DS270-PR 49,95 € | DSA270-PR 69,95 € ; SB29NRX-00 113,95 € | RSS265-PR 154,95 € ; SW26DAC-00 169,95 € ; Scan 26W/0 169,95 € |
| 30-34 cm | DS315-PR 62,95 € | DSA315-PR 89,95 € ; SS12-PR 139,95 € ; SB34NRX2-00 142,95 € | RSS315-PR 169,95 € ; Scan 30W/0 199,95 € |
| 38-46 cm | — | SS15-PR 179,95 € | RSS390-PR 269,95 € ; RSS460-PR 349,95 € |

Source : https://www.soundimports.eu/en/audio-components/woofers/passive-radiator/ (71 références, 04/12/2026). Un caisson à radiateurs passifs en utilise **1 à 2** par HP actif : poste à ajouter au HP lui-même.

### 1.8 Synthèse « par rôle » pour le chiffrage (unité)

| Rôle | Bas | Médian | Haut |
|---|---|---|---|
| Tweeter | 18 € (15-25) | 40 € (30-57) | 150 € (85-200) |
| Boomer 13-17 cm | 30 € (17-35) | 73 € (45-100) | 170 € (110-215) |
| Médium | 30 € (25-35) | 75 € (60-90) | 175 € (100-200) |
| Coaxial 13-16 cm | 55 € (42-65) | 120 € (88-155) | 240 € (200-280) |
| HP plafond tout fait (unité) | 60 € (55-66) | 100 € (98-140) | 330 € (300-360) |
| HP caisson 25-30 cm | 70 € (60-120) | 260 € (145-300) | 360 € (320-400) |
| HP caisson 38 cm | 260 € (DCS385) | 280-380 € | 390-450 € |
| Radiateur passif 25-30 cm | 50-63 € | 70-140 € | 155-200 € |

Les valeurs centrales sont des **médianes calculées** sur les modèles listés ci-dessus (pas des moyennes pondérées par les ventes).

---

## 2. Composants de filtre passif

Source principale : catégories « crossover-components » de Soundimports (04/12/2026) ; recoupement Audiophonics (Dayton DMPC, DNR). Les ordres de grandeur par enceinte (nombre de pièces, coût total) sont dans **R3 § 1.5** (satellite 2 voies : 6-8 pièces, **12 / 25 / 60 €** ; 2 voies sérieuse : 10-15 pièces, **25 / 50 / 120 €** ; MTM : **30 / 60 / 150 €** ; 3 voies : 14-25 pièces, **50 / 100 / 250 €+**).

### 2.1 Selfs

| Type | Bas | Médian | Haut | Exemples relevés |
|---|---|---|---|---|
| **À air** petite valeur (0,1-0,5 mH) | 3,25-5,45 € | 5,45-9,45 € | 12-19 € (fil 15 AWG) | AC20-10 0,10 mH 20 AWG 3,25 € ; 0,22 mH 22 AWG 5,45 € ; 0,47 mH 18 AWG 9,45 € ; 0,6 mH 15 AWG 18,95 € |
| **À air** valeur moyenne (0,6-1,5 mH) | 6,45-8,25 € (24-20 AWG) | 10,45-17,95 € (18 AWG) | 20-37 € (13-15 AWG) | 1,5 mH 24 AWG 6,45 € ; 1,0 mH 18 AWG 11,95 € ; 1,5 mH 17 AWG 20,45 € ; 1 mH 13 AWG 36,95 € |
| **À air** forte valeur (2,5-6,4 mH) | 13,95 € (21 AWG) | 22-27 € (18 AWG) | 34-45 € (14-15 AWG) | 4,7 mH 21 AWG 13,95 € ; 4 mH 18 AWG 22,45 € ; 2,7 mH 14 AWG 45,45 € |
| **Noyau fer / tôles** (1-22 mH, faible DCR) | 5,45-9 € | 10-19 € | 22-37 € | 1 mH 18 AWG 8,95 € ; 4,7 mH 18 AWG 15,45 € ; 10 mH 18 AWG 18,95 € ; 8,2 mH 14 AWG 36,95 € |
| **Noyau ferrite** | 6,45-10 € | 11-22 € | 38-78 € | Mundorf HQR32 0,68 mH 6,45 € ; P100 0,82 mH 12,45 € ; BH100 4,7 mH 18,95 € ; CO92 6,8 mH 78,45 € |

R3 cite aussi : Intertechnik LU44/30-AG 1 mH 0,8 mm 15,90 € (Audiophonics) ; Mundorf F71 3,3 mH ferrite 13,90 €.

### 2.2 Condensateurs

| Type | Bas | Médian | Haut (« audiophile », gain non démontré, cf. R3) | Exemples |
|---|---|---|---|---|
| **Film MKT/MKP** 0,1-10 µF | 0,99-2,95 € | 3,45-7,45 € | 12-55 € | 0,12 µF 400 V 0,99 € ; 3,3 µF 400 V 1,99 € ; 6,8 µF 3,95 € ; 10 µF 400 V 6,95 € ; Dayton DMPC-10 4,90 € (Audiophonics) ; Mundorf MCap 1 µF 7,45 € ; Claritycap CSA 6,8 µF 22,45 € ; CMR 3,3 µF 54,95 € |
| **Film** 15-47 µF (cellules de grave) | 8,95 € (27 µF 250 V) | 9,95-14,95 € (15-33 µF) | 18,95-89,95 € | DMPC-27 8,95 € ; 27 µF 400 V 11,45 € ; MCap 22 µF 18,95 € ; 82 µF 27,95 € |
| **Électrolytique bipolaire** 1-100 µF | 0,99-2,45 € | 2,49-8,45 € | 14-21 € (fortes valeurs 820-1 200 µF) | 12 µF 1,49 € ; 47 µF 2,45 € ; ERA 100 µF 8,45 € ; Jantzen EleCap 33 µF 2,80 € (R3) |

### 2.3 Résistances de puissance

| Type | Bas | Médian | Haut | Exemples |
|---|---|---|---|---|
| Ciment 5-20 W, 5 % | 0,95-1,49 € | — | — | 10 Ω 5 W 0,99 € ; 4,7 Ω 10 W 1,49 € |
| Céramique / MOX 10 W, 1-2 % | 1,90-1,99 € | 2,99-3,49 € | 6,45-6,95 € | Dayton DNR 10 W 1,90 € (Audiophonics) ; MOX10 2,99 € ; Mundorf MR10 3,49 € ; DPR20 20 W 6,95 € |
| « Audiophile » (Mundorf MResist Supreme…) | — | — | 24,95 € | MRES20 24,95 € |

### 2.4 Supports et filtres assemblés

| Poste | Bas | Médian | Haut | Source |
|---|---|---|---|---|
| Plaque perforée / PCB universel | 5,95 € (79 × 110 mm) | 10,45 € (140 × 102 mm) | 20,95 € (BlockBoard 135 × 100 mm) | catégorie printed-circuit-boards-pcb |
| Support bois (chute de MDF), colliers, colle chaude | 1-3 € (estimation) | — | — | — |
| PCB sur mesure (fabrication en Asie, 5 exemplaires 2 couches ~100 × 100 mm) | ≈ 2-10 € + port 10-25 € (estimation, à confirmer par R4) | — | — | — |
| Bornier à vis pour PCB 2-4 voies (Phoenix 5,08 mm) | 0,80-2,90 € | — | — | Audiophonics |
| Filtre 2 voies **tout fait** (générique) | 20,95 € (207222) | 34,95 € (XO2W-2K) ; 55,95 € (DN-1218P avec protection) | 89,95 € (ZC02810) ; FD-350 3 voies 334,95 € la paire | catégorie assembled-crossovers |
| Atténuateur L-pad | voir catégorie electromechanics/l-pad-attenuators (non relevé en détail) | — | — | — |

Un filtre générique tout fait **n'est pas calculé pour les HP réels** : il ne remplace pas un filtre conçu et mesuré (R2/R3). Il sert de borne basse de prix.

---

## 3. Coffrets : panneaux bois

### 3.1 Prix relevés (Castorama, 04/12/2026)

| Matériau | Format | Prix | **€/m²** | URL |
|---|---|---|---|---|
| **MDF brut 18 mm** | 1 600 × 800 mm | 28,90 € | **22,6 €/m²** | https://www.castorama.fr/panneau-en-mdf-bois-brut-ep-18-mm-1600x800-mm/3663449007077_CAFR.prd |
| MDF 18 mm (marketplace) | 1 200 × 600 mm | 20,90 € | 29,0 €/m² | https://www.castorama.fr/mkp/panneau-mdf-1200-x-600-x-18-mm/3461870051313_CAFR.prd |
| MDF 18 mm (marketplace) | 800 × 400 mm | 10,89 € | 34,0 €/m² | https://www.castorama.fr/mkp/panneau-m-dium-mdf-800-x-400-x-18-mm/3461870051283_CAFR.prd |
| MDF noir teinté masse 18 mm | 800 × 400 mm | 19,90 € | 62,2 €/m² | https://www.castorama.fr/panneau-en-mdf-noir-ep-18mm-800x400-mm/3663449007114_CAFR.prd |
| MDF brut 10 mm | 1 600 × 800 mm | 20,90 € | 16,3 €/m² | https://www.castorama.fr/panneau-en-mdf-bois-brut-ep-10-mm-1600x800-mm/3663449007060_CAFR.prd |
| MDF 10 mm (marketplace) | 1 200 × 600 mm | 13,30 € | 18,5 €/m² | https://www.castorama.fr/mkp/panneau-mdf-1200-x-600-x-10-mm/3461870051061_CAFR.prd |
| **Contreplaqué feuillus 18 mm** | 2 440 × 1 220 mm | 129,90 € | **43,6 €/m²** | https://www.castorama.fr/panneau-contreplaque-de-feuillus-244-x-122-cm-ep-18-mm-vendu-au-panneau-/3663602840565_CAFR.prd |
| Contreplaqué feuillus 15 mm | 2 440 × 1 220 mm | 109,90 € | 36,9 €/m² | (même gamme, ép. 15 mm) |
| Contreplaqué feuillus 18 mm (petit format) | 810 × 405 mm | 23,90 € | 72,9 €/m² | https://www.castorama.fr/panneau-contreplaque-de-feuillus-81-x-40-5-cm-ep-18-mm-vendu-au-panneau-/3663602840718_CAFR.prd |
| **Contreplaqué eucalyptus 18 mm** (Produx) | 2 440 × 1 220 mm | 100,90 € | **33,9 €/m²** | https://www.castorama.fr/panneau-contreplaque-eucalyptus-244-x-122-x-1-8-cm-produx/7640327569014_CAFR.prd |
| Contreplaqué eucalyptus 15 mm | 2 440 × 1 220 mm | 89,90 € | 30,2 €/m² | (même gamme) |
| Contreplaqué marine 15 mm | 2 440 × 1 220 mm | 154,90 € | 52,0 €/m² | https://www.castorama.fr/panneau-contreplaque-marine-244-x-122-cm-ep-15-mm-vendu-au-panneau-/5059340069685_CAFR.prd |
| Contreplaqué « powerplex » 15 mm (marketplace) | 1 200 × 600 mm | 23,50 € | 32,6 €/m² | (marketplace Castorama) |
| **Contreplaqué bouleau multiplis 18 mm** (« Baltic birch », BB/BB) | — | non trouvé en ligne en GSB | **60-90 €/m² (estimation)** | à confirmer chez un négociant bois |
| **MDF grand panneau 2 800 × 2 070 × 19 mm** (négoce) | — | non relevé (Leroy Merlin bloqué) | **12-18 €/m² (estimation)** | à confirmer |
| Flatpack prêt à coller (Overnight Sensations, bibliothèque) | 1 paire | 89,95 € | — | Soundimports, catégorie bookshelf-speaker-cabinets |
| Coffret caisson flatpack 15" Ultimax II / 113 L MDF | 1 unité | 229,95 € / 399,95 € | — | Soundimports, catégorie subwoofer-speaker-cabinets |
| Coffrets assemblés Swan DIY2.2-A / DIY3.1-A | paire | 149,95-199,95 € | — | idem |

**Découpe** : Castorama annonce un service « Découpe sur mesure » (pied de page du site, 04/12/2026) ; le tarif n'a pas pu être relevé en ligne. **Estimation** : quelques coupes gratuites puis 0,5-1,5 € par coupe en GSB ; découpe précise (CNC) chez un menuisier ou un service en ligne : 30-100 € par paire d'enceintes. À confirmer.

### 3.2 Quantité de panneau par type de coffret (calcul indicatif, 18 mm)

| Coffret type | Dimensions extérieures (exemple) | Surface de panneau (avec renforts, chutes +20 %) | Coût MDF 23 €/m² | Coût contreplaqué 44 €/m² |
|---|---|---|---|---|
| Satellite / surround 13 cm (≈ 7-10 L) | 20 × 32 × 25 cm | ≈ 0,45-0,6 m² | 10-14 € | 20-26 € |
| Bibliothèque 17 cm (≈ 15-20 L) | 22 × 38 × 30 cm | ≈ 0,6-0,8 m² | 14-18 € | 26-35 € |
| Centrale MTM couchée | 55 × 20 × 25 cm | ≈ 0,7-0,9 m² | 16-21 € | 31-40 € |
| Colonne 2 × 17 cm (≈ 50 L) | 22 × 100 × 32 cm | ≈ 1,7-2,0 m² | 39-46 € | 75-88 € |
| Caisson arrière de HP plafond (back-box) | 25 × 25 × 15 cm | ≈ 0,3 m² (MDF 10-12 mm) | 5-7 € | — |
| Caisson 25-30 cm clos (≈ 40-60 L) | 40 × 45 × 45 cm | ≈ 1,3-1,6 m² (+ 2e épaisseur de façade) | 30-37 € | 57-70 € |
| Caisson 38 cm reflex (≈ 120-150 L) | 50 × 65 × 60 cm | ≈ 2,5-3,0 m² (25 mm conseillé) | 58-70 € (18 mm) | 110-132 € |

Surfaces = calcul géométrique simple (6 faces + 20 % renforts et chutes) ; les volumes sont des exemples, pas des conceptions.

---

## 4. Consommables, quincaillerie, finitions

### 4.1 Colles

| Produit | Prix | Unité | URL |
|---|---|---|---|
| Colle bois Sader prise progressive 500 ml | 13,90 € | flacon | https://www.castorama.fr/colle-bois-sader-prise-progressive-transparente-500-ml/3549212478711_CAFR.prd |
| Colle bois Sader prise rapide 650 g | 15,50 € | flacon | https://www.castorama.fr/colle-bois-sader-prise-rapide-transparente-650-g/3184410409435_CAFR.prd |
| Colle bois Sader PRO D3 250 g | 15,50 € | flacon | https://www.castorama.fr/colle-bois-sader-pro-d3-bois-humide-translucide-250-g/3549212468675_CAFR.prd |
| Colle PU Sader 250 g / 500 ml | 17,50 € / 19,90 € | flacon | https://www.castorama.fr/colle-a-bois-exterieur-polyurethane-sader-500-ml/3549212494629_CAFR.prd |
| Colle à bois sans PU UHU, cartouche 380 g | 17,50 € | cartouche | https://www.castorama.fr/colle-a-bois-sans-pu-uhu-cartouche-380g/4026700123098_CAFR.prd |
| Colle mastic UHU Poly Max 425 g (fixation HP, joints) | 12,50 € | cartouche | https://www.castorama.fr/colle-mastic-extra-forte-uhu-poly-max-gris-425g/4026700135718_CAFR.prd |
| Pistolet à cartouche | 4,99-17,50 € | — | Castorama (Diall SGS03, Wolfcraft MG400) |

Consommation (estimation) : ≈ 50-100 g de colle par satellite, 200-300 g par caisson → **1-5 € de colle par enceinte**.

### 4.2 Visserie et inserts

| Produit | Prix | Unité / prix unitaire | Source |
|---|---|---|---|
| Vis agglo 4 × 40 Torx, boîte de 200 | 7,96-8,99 € | 0,04 €/vis | Castorama (Acton, Spax) |
| Vis 4 × 40, boîte de 500 / 1 000 | 12,86-24,16 € / 22,34 € | 0,02-0,05 €/vis | Castorama (Heco) |
| Vis Spax 4,5 × 40, boîte de 200 | 17,47 € | 0,09 €/vis | Castorama |
| Vis à tôle / bois pour HP (pièce) | 0,11-0,22 € | pièce | Soundimports, catégorie screws-and-bolts |
| Écrou à enfoncer M8 (Monacor MZF-8608) | 0,99 € | pièce | soundimports.eu/en/monacor-mzf-8608.html |
| Écrous-griffes / inserts M4-M5 pour HP | 0,10-0,40 € | pièce (estimation) | — |
| Plots de grille mâle / femelle (Jantzen) | 0,49 € / 0,69 € | pièce | Soundimports 051-0100 / 051-0104 |
| Guides de grille à enfoncer | 0,45-0,49 € | pièce | Soundimports 260-366 / 260-367 |
| Joint mousse HP (Intertechnik DB-6, 5 × 10 m) | 12,45 € | lot | soundimports.eu/en/it-intertechnik-db6.html |

**Par enceinte** : 1-4 € de visserie (estimation : 20-40 vis + 8 inserts).

### 4.3 Amortissants

| Produit | Prix | Quantité | **€/m² ou €/kg** | Source |
|---|---|---|---|---|
| Laine de roche Rockwool Rocksilence 40 mm | 69,90 € | lot de 8 (6,48 m²) | **10,8 €/m²** | https://www.castorama.fr/panneau-laine-de-roche-rocksilence-ep-4cm-1-35x0-6m-lot-de-8-rockwool/353731104306 (URL tronquée dans le relevé) |
| Laine de roche Rockwool Firerock 30 mm | 14,94 € | 1 panneau 0,6 m² | 24,9 €/m² | Castorama |
| Laine de roche Rockmur kraft 40 mm | 61,13 € | 14 panneaux (11,3 m²) | 5,4 €/m² | Castorama |
| Ouate polyester (rembourrage) | 22,95 € / 26,95 € | 600 g / 1 200 g | 22-38 €/kg | Castorama (Creative Deco) |
| Muhwolle (laine de mouton) | 14,95 € | 1 kg | 15 €/kg | soundimports.eu/en/muhwolle.html |
| Intertechnik Sonofil (natte) | 13,45 € | 1 natte (taille non relevée) | — | soundimports.eu/en/it-intertechnik-sonofil-black.html |
| Feutre acoustique 8 mm | 9,95 € | 1 pièce (taille non relevée) | — | soundimports.eu/en/vibrofiltr-felt-acoustic-8.html |
| Mousse Tyrofoam 10 mm / 30 mm | 7,95 € / 19,95 € | 245 × 325 mm | 100 / 250 €/m² | Soundimports (Intertechnik) |
| Alubutyl 3 mm (anti-vibration) | 6,95 € | 500 × 350 mm | 40 €/m² | soundimports.eu/en/vibrofiltr-premium-3.html |
| Bondum 800 (mousse lourde) | 29,95 € | 300 × 500 × 20 mm | 200 €/m² | soundimports.eu/en/it-intertechnik-bondum800.html |
| Acousta-Fill (nylon) | 122,45 € | 2,25 kg | 54 €/kg | soundimports.eu/en/acousta-fill-5.html |
| Bande bitumineuse adhésive | 21,90 € | 5 m × 15 cm (0,75 m²) | 29 €/m² | Castorama (Soprema) |

**Par enceinte** (estimation) : satellite **1-5 €** (laine de roche ou ouate) à **10-20 €** (mousses spécialisées) ; caisson **5-15 €** (clos rempli de laine de roche ou ouate).

### 4.4 Finitions

| Produit | Prix | Couverture | €/enceinte (estimation) | Source |
|---|---|---|---|---|
| Peinture murs et boiseries satin GoodHome 0,5 L | 13,90 € | ≈ 5-6 m²/couche (fabricant usuel ; estimation) | 3-8 € (satellite, 2-3 couches) | https://www.castorama.fr/peinture-murs-et-boiseries-noir-liberty-satin-goodhome-0-5-l/5063022754004_CAFR.prd |
| Peinture bois satin 0,5 L (GoodHome / Syntilor / V33) | 21,90-29,90 € | idem | 5-12 € | Castorama |
| Sous-couche / apprêt MDF | non relevé | — | 3-6 € (estimation) | — |
| Kit Duratex (peinture texturée, rouleau) noir / blanc | 32,95 € / 52,45 € | « environ deux coffrets 30 × 30 × 45 cm » (fiche produit) | 16-26 € | soundimports.eu/en/acry-tech-dtkp-b.html |
| Duratex 1 gallon (pistolet) | 99,95 € | — | 10-15 € en série (estimation) | soundimports.eu/en/acry-tech-sg-black-1g.html |
| Rouleaux texturés (lot de 2) | 8,95 € | — | — | soundimports.eu/en/acry-tech-4inch-roller-2-pack.html |
| Placage chêne autocollant 100 × 50 cm | 24,99 € | 0,5 m² | **50 €/m²** → 15-30 €/satellite | https://www.castorama.fr/mkp/placage-de-meuble-autocollant-en-ch-ne-100x50/4066864667700_CAFR.prd |
| Film adhésif vinyle (vendu au mètre, largeur non indiquée dans le relevé) | 16,87 €/m linéaire | ≈ 0,45-0,6 m² (estimation) | 10-25 € | Castorama (marketplace) |
| Placage bois véritable à coller (non adhésif) + colle contact | non relevé | — | 20-40 €/satellite (estimation) | — |
| Laque / vernis pistolet (rendu « meuble ») | non relevé | — | 20-60 € (estimation, hors matériel) | — |

### 4.5 Grilles

| Produit | Prix | Unité | Source |
|---|---|---|---|
| Tissu acoustique noir / blanc 75 × 150 cm | 9,95 € | 1,125 m² → **8,8 €/m²** | soundimports.eu/en/dynavox-202427.html |
| Cadre de grille DIY (MDF 6-10 mm + tissu + 4 plots) | — | **3-8 €/enceinte (estimation)** sur la base des § 3.1 et 4.2 | calcul |
| Grille de protection métal 5" | 5,95 € | pièce | Soundimports |
| Grille polyéthylène 6" / 8" | 12,95 € | pièce | Soundimports 6GRILL-POLY / 8GRILL-POLY |
| Grille acier 2 pièces 6,5" / 8" | 12,45 € / 14,95 € | pièce | Soundimports 260-422 / 260-424 |
| Grilles décoratives Vifa 13 cm | 16,95 € | **paire** | Soundimports 690101 |
| Grille magnétique Satori 13 / 16 / TW29 | 19,95 € / 26,45 € / 23,95 € | pièce | Soundimports |
| Grille métal formée 38 × 56 cm / 71 × 46 cm | 41,95 € / 73,45 € | **paire** | Soundimports 262-882 / 262-884 |

### 4.6 Évents (bass-reflex)

| Gamme | Exemples | Prix |
|---|---|---|
| Bas | Monacor MBR-45 ; Jantzen Ø35 × 120 mm ; Jantzen Ø68 × 116 mm | 3,25 € ; 3,99 € ; 4,99 € |
| Médian | Intertechnik BR50 ; Monacor MBR-75 ; Jantzen Ø100 × 197 mm ; évent courbe | 6,25 € ; 6,99 € ; 9,95 € ; 10,95-14,95 € |
| Haut (caisson) | Jantzen tube Ø100 × 400 mm ; coude 90° Ø100 ; kit évacé 3" Precision Sound ; kit Ø100 × 400 ; kit coudé Ø100 | 24,95 € ; 19,95 € ; 29,95 € ; 49,95 € ; 69,95 € |

Source : https://www.soundimports.eu/en/accessories/cabinet-hardware/bassreflex-ports/ (54 références, 04/12/2026). Alternative (estimation) : tube PVC d'évacuation Ø 100 mm, quelques euros le mètre en GSB.

### 4.7 Pieds, supports, fixations

| Produit | Prix | Unité | Source |
|---|---|---|---|
| Pieds caoutchouc adhésifs (12) | 9,95 € | lot | Soundimports 320-435 |
| Pointes de découplage (4) | 9,95-23,95 € | lot | Soundimports (Dynavox, Dayton DSS2/DSS3) ; Audiophonics DSS2-BK 14,90 € |
| Pieds alu (4) | 10,95 € | lot | Dynavox 207270 |
| Amortisseurs silicone EDS20 / EDS50 | 6,95 € / 19,95 € | lot | Dynavox 208092 / 208094 |
| Pointes haut de gamme / outriggers | 39,95-87,95 € | lot | Dayton OA-4 ; Soundcare by SEAS |
| Supports muraux bas profil Dayton SB-LP | 11,95 € | **paire** | soundimports.eu/en/dayton-audio-sb-lp.html |
| Pieds d'enceinte Dayton SSWB6 / SSWB28 / SSWB36 | 84,99 € / 153,95 € / 177,95 € | **paire** | Soundimports, catégorie speaker-stands |
| Pieds DIY (MDF + tube ou bois massif, lest sable) | 20-50 €/paire (estimation) | — | — |
| Supports muraux orientables du commerce (hors relevé) | 15-40 €/paire (estimation) | — | — |

### 4.8 Borniers et connectique d'enceinte

| Produit | Prix | Unité | Source |
|---|---|---|---|
| Bornier encastré à ressort 54 × 24 mm | 1,45 € | pièce | Soundimports 260-300 |
| Bornier encastré à vis 54 × 24 mm | 2,95 € | pièce | Soundimports 260-301 |
| Bornier encastré 72 × 50 mm | 3,60 € | pièce | Audiophonics |
| Cuvette ronde / carrée à vis 79-110 mm | 9,95-15,45 € | pièce | Soundimports 260-293 / 260-312 / dynavox-207319 |
| Cuvette bi-câblage 95 × 75 mm / 122 × 95 mm | 9,90 € / 20,45 € | pièce | Audiophonics / Soundimports 260-286 |
| Borniers paire Jantzen 012-0160 / Dayton BPA-38SN / BPA-38G | 7,95 € / 10,45 € / 12,95-14,91 € | **paire** | Soundimports ; Audiophonics |
| Borniers paire Jantzen 012-0210 / Dayton BPP-SN | 20,95 € / 33,95 € | **paire** | Soundimports |
| Plaque alu pour borniers (Dayton SBPP) | 11,90-17,45 € | pièce | Audiophonics / Soundimports |
| Plaque bornier kit Jantzen 100 × 100 mm | 39,95-47,95 € | pièce | Soundimports 012-0051 / 012-0061 |
| Mundorf MConnect (haut de gamme) | 86,90-87,92 € | **paire** | Audiophonics |
| Fiches banane (vrac / paire / 2 paires) | 0,99 € / 3,95-9,95 € / 15,95-69,95 € | — | Soundimports, catégorie banana-plugs |
| Fil de câblage interne (fil souple / HP 2 × 1,5 mm²) | 0,75-1,30 €/m ; 1,08-1,49 €/m | m | Soundimports (Velleman) ; Thomann (sssnake SPK215, pro snake 54000) |
| Cosses Faston / bornes de soudure HP | 0,05-0,20 € (estimation) | pièce | — |
| Passe-fils / presse-étoupe (sortie de câble) | 0,76-7,59 € | pièce / lot de 5 | Castorama (Legrand PG11, Schneider M20) |

---

## 5. Câbles

### 5.1 Câble haut-parleur

| Gamme | Produit | Section | Prix | **€/m** | Source |
|---|---|---|---|---|---|
| Bas | Sonero 2,5 mm², bobine 100 m | 2 × 2,5 mm² | 41 € | **0,41 €** | Thomann (recherche « câble haut-parleur au mètre », 04/12/2026) |
| Bas | Sonero 2,5 mm², 50 m / 25 m | 2 × 2,5 mm² | 19,70 € / 9,70 € | 0,39 € / 0,39 € | Thomann |
| Bas | ELBAC HP2075C (au mètre) | 2 × 0,75 mm² | 0,60 € | 0,60 € | Audiophonics |
| Bas | pro snake 54000 / the sssnake SPK215 | 2 × 1,5 mm² | 1,19 € / 1,08 € | 1,1-1,2 € | Thomann |
| Bas | Cordial CLS 215 / 100 m | 2 × 1,5 mm² | 144 € | 1,44 € | Thomann |
| Médian | **the sssnake SPK225** (au mètre) | 2 × 2,5 mm² | 1,66 € | **1,66 €** | Thomann |
| Médian | Audiophonics MS2W | 2 × 2,5 mm² | 1,75 € | 1,75 € | Audiophonics |
| Médian | the sssnake SSK 225 BK 100 m | 2 × 2,5 mm² | 206 € | 2,06 € | Thomann |
| Médian | Cordial CLS 225 BK / ELBAC HP225 | 2 × 2,5 mm² | 2,59 € / 2,50 € | 2,5-2,6 € | Thomann / Audiophonics |
| Médian | Câble hi-fi 2 × 2,5 mm² 10 m / 5 m (GSB) | 2 × 2,5 mm² | 27,90 € / 16,90 € | 2,79 € / 3,38 € | Castorama |
| Médian | Sommer Meridian SP225 / Orbit 225 MKII | 2 × 2,5 mm² | 3,70-4,90 € | 3,7-4,9 € | Audiophonics / Thomann |
| Médian | Cordial CLS 240 / Sonero 4 mm² 50 m | 2 × 4 mm² | 3,77 € / 27 € | 3,77 € / 0,54 € | Thomann |
| Haut | Sommer Tribun 225 (plat, sous tapis) | 2 × 2,5 mm² | 3,99-4,60 € | 4-4,6 € | Thomann / Audiophonics |
| Haut | Neotech NES-5005 / Van den Hul Skyline | 2 × 2,5 / 2,04 mm² | 5,90 € / 5,50 € | 5,5-5,9 € | Audiophonics |
| Haut (« audiophile », gain non démontré) | Viablue SC-1 / Oyaide | 4 / 0,75 mm² | 8,00-8,90 € | 8-9 € | Audiophonics |

### 5.2 Câble d'encastrement (dans les murs / plafond)

| Produit | Caractéristique | Prix | **€/m** | Source |
|---|---|---|---|---|
| Cordial CLS 225 Black FRNC | sans halogène, 2 × 2,5 mm² | 3,09 €/m | 3,09 € | Thomann |
| Helukabel FRNC 2 × 2,5 mm², 100 m | sans halogène | 215 € | **2,15 €** | Thomann |
| Sommer SC-Meridian SP225 FRNC | sans halogène | 3,85 €/m (Thomann) ; 4,70 €/m (Audiophonics) | 3,9-4,7 € | Thomann / Audiophonics |
| Sommer Meridian SP225 FG FRNC blindé | blindé, sans halogène | 6,95 €/m | 6,95 € | Audiophonics |
| Cordial CLS 425 / sssnake SSK 425 (4 conducteurs : 2 canaux dans une gaine) | 4 × 2,5 mm² | 4,66 € / 3,90 €/m ; 100 m 393-458 € | 3,9-4,7 € | Thomann |
| Gaine ICTA Ø 20 mm (passage en cloison) | — | non relevé (Leroy Merlin bloqué) | 0,4-0,8 €/m (estimation) | — |
| Plaque murale 2 / 4 borniers HP | — | 8,90 € / 12,90 € | pièce | Audiophonics (Dynavox) |
| Plaque murale Decora 1 poste | — | 2,99 € | pièce | Soundimports (Leviton 80401-W) |

Note : la réglementation et les bonnes pratiques d'encastrement (câble en gaine, séparation des réseaux courant fort / courant faible) sont hors périmètre R8 ; le surcoût FRNC vs câble standard est d'environ **+1 à +3 €/m**.

### 5.3 Câbles de modulation et numériques (estimation)

| Poste | Fourchette | Commentaire |
|---|---|---|
| Câble RCA 1-3 m (caisson, pré-sorties AVR) | 5-25 € (estimation) | un câble coaxial 75 Ω générique suffit pour le caisson |
| Câble HDMI 2.1 certifié 2 m (PC/console → AVR) | 10-30 € (estimation) | — |
| Câble jack 6,35 TRS (interface pro) ou multipaire 8 canaux | 5-15 € l'unité ; 40-80 € le multipaire (estimation) | — |
| Long câble RCA caisson 10 m | 15-30 € (estimation) | — |

---

## 6. Électronique (branche A surtout ; caisson actif en branche B)

### 6.1 Modules amplificateurs classe D

| Catégorie | Modèle | Canaux × puissance (fabricant) | Prix | Source |
|---|---|---|---|---|
| **Stéréo bas** | Module TPA3116D2 avec volume | 2 × 50 W / 4 Ω | 7,90 € | Audiophonics |
| Stéréo bas | Wondom AA-AB32178 (TPA3116) | 2 × 50 W / 4 Ω | 26,90 € (Audiophonics) ; 33,95 € (Soundimports) | |
| Stéréo bas | Module 2.1 TPA3116 (volume, tonalité, coupure) | 2 × 50 W + 100 W | 34,90-39,90 € | Audiophonics |
| **Stéréo médian** | **Module TPA3255** | 2 × 160 W / 4 Ω | **49,90 €** | Audiophonics |
| Stéréo médian | Wondom BVS2300 (TPA3255, Bluetooth) | 2 × 300 W / 4 Ω | 49,90 € | Audiophonics |
| Stéréo médian | Module MA12070 | 2 × 80 W / 4 Ω | 49,90 € | Audiophonics |
| Stéréo médian | Wondom AAM8 (2 × TPA3255) | 2 × 300 W / 4 Ω | 89,00 € | Audiophonics |
| Stéréo médian | 3E Audio 260-2-29A PFFB (TPA3255) | 2 × 260 W / 4 Ω | 124,90 € | Audiophonics |
| Stéréo médian | Sylph Audio D100 P02 PFFB (TPA3251) | 2 × 125 W / 4 Ω | 175,00 € | Audiophonics |
| **Multicanal bas** | Wondom AA-AB33184 / AA-AB33182 | 4 × 100 W (TDA7498 / STA516B) | 52,90 € / 54,90 € | Audiophonics |
| Multicanal bas | Wondom JAB5 (ADAU1701 + 4 canaux) | 4 × 100 W / 6 Ω | 69,90 € (Audiophonics) ; 83,95 € (Soundimports) | |
| Multicanal bas | **Wondom AA-AB34181 6 canaux** (TDA7498) | 6 × 70 W / 6 Ω | **69,90 €** (Audiophonics) ; 79,95 € (Soundimports) | |
| Multicanal bas | **Wondom GAB8** (5 × TPA3244, **entrée USB-C 7.1**) | **10 × 50 W / 4 Ω** (7.3, 7.1, 5.1…) | **79,00 €** | Audiophonics ; Soundimports 99,95 € |
| Multicanal bas | Tinysine TSA7804B/C (TPA3116 + DSP) | 4 × 50 W | 64,90-66,90 € | Audiophonics |
| Multicanal médian | Dayton KABD-4100 (ADAU1701 + 4 canaux) | 4 × 100 W | 139,95 € | Soundimports |
| Multicanal médian | **Dayton SAB-1060** (7.3, DAC) | **10 × 60 W / 4 Ω** | **149,00 €** (Audiophonics) ; 149,95 € (Soundimports) | |
| Multicanal médian | Wondom JAB6 (ADAU1701 + TPA3255 PFFB) | 4 × 300 W / 4 Ω | 124,90 € (Audiophonics) ; 149,95 € (Soundimports) | |
| Multicanal médian | **Module 6 canaux 3 × TPA3255** | **6 × 260 W / 4 Ω** | **159,00 €** | Audiophonics |
| **Mono (caisson)** bas | Module subwoofer TPA3116 | 1 × 50 W / 8 Ω | 19,90 € | Audiophonics |
| Mono bas | Wondom AA-AB31282 / AA-AB31191 | 1 × 200 W / 1 × 300 W | 39,90 € / 54,90 € | Audiophonics |
| Mono médian | 3E Audio 480-1-29A PFFB (TPA3255) | 1 × 480 W / 2 Ω | 129,00 € | Audiophonics |
| Mono médian | Wondom AA-BK31394 (STA516BE) | 1 × 1 000 W / 2 Ω | 125,00 € | Audiophonics |
| **Haut de gamme** | Hypex UcD180HG / UcD400HG HxR | 1 × 180 W / 1 × 400 W | 109 € / 129 € (Audiophonics) ; 109,95 € / 129,95 € (Soundimports) | alim. symétrique à prévoir |
| Haut | ICEpower 125ASX2 (alimentation intégrée) | 2 × 125-215 W | 239,95 € (Soundimports, prix de liste) ; ≈ 105 € cité par R3 | à vérifier |
| Haut | Hypex NC122MP / NC252MP / NC502MP (alimentation intégrée) | 2 × 125 / 2 × 250 / 2 × 500 W | 239,95 € / 259,95 € / 629,95 € | Soundimports |
| Haut | Purifi 1ET400A / 1ET6525SA / 1ET7040SA | mono 400-500 W | 329,95 € / 399,95 € / 449,95 € | Soundimports |
| Haut | ICEpower 1200AS2 / 2000AS2 | 2 × 600 / 2 × 2 000 W | 449,95 € / 569,95-649 € | Soundimports / Audiophonics |

Sources : recherches Audiophonics « TPA3116 », « TPA3255 », « 6 canaux », « 8 canaux », « Hypex », « Purifi », « ICEpower » (04/12/2026) ; Soundimports https://www.soundimports.eu/en/audio-components/amplifier-modules/ (161 références). Les puissances sont celles des fiches (souvent à 10 % de distorsion pour les modules chinois) : voir R3 pour la lecture critique.

**Coût par canal amplifié (calcul)** : GAB8 7,9 €/canal ; SAB-1060 14,9 €/canal ; AB34181 11,7 €/canal ; 6 × TPA3255 26,5 €/canal ; NC252MP 130 €/canal ; Purifi 330-450 €/canal (mono) — **hors alimentation et boîtier**.

### 6.2 Amplificateurs tout faits (boîtier) utiles en branche A

| Modèle | Canaux | Prix | Source |
|---|---|---|---|
| Aiyima A07 MAX (TPA3255) | 2 × 225 W / 4 Ω | 69 € | Audiophonics |
| Fosi Audio TB10D / V3-48V / BT20A PRO | 2 canaux TPA3255 | 99 € / 109 € / 119 € | Audiophonics |
| Fosi Audio BT30D PRO / MC351 | 2.1 | 119 € / 199 € | Audiophonics |
| **Fosi Audio HT4S** (2 × TPA3116) | **5 × 30 W / 4 Ω** (4.1) | **139 €** (Audiophonics) ; 139,95 € (Soundimports) | |
| Fosi Audio V3 Mono (TPA3255) / pack 2 × V3 Mono + alim. 48 V 10 A | 1 × 240 W | 159,95 € / 299 € | Soundimports / Audiophonics |
| Soundimpress HY122-2CH / HY52-4CH (Hypex) | 2 × 125 W / 4 × 50 W | 499,95 € / 599,95 € | Soundimports |
| Tonewinner AD-5100PA+ (classe AB) | 5 × 130 W / 4 Ω | 629 € | Audiophonics |
| Ampli stéréo d'appoint pour AVR 9 canaux | 2 × 100 W | à partir de 149 € | R5 (Son-Vidéo) |

### 6.3 Plaques d'amplification pour caisson

| Gamme | Modèle | Puissance / fonctions | Prix | Source |
|---|---|---|---|---|
| Bas | Lepai LP210PA (mini) | 2.1 compact | 104,95 € | Soundimports |
| Bas | **Dayton SPA100-D** | 100 W, plaque | **149,95 €** | Soundimports |
| Bas/Médian | Monacor SAM-200D | 200 W | 184,95 € (Soundimports) ; 180-259 € (R3) | |
| Médian | Dayton SPA300-D (boîtier de table) | 300 W | 239,95 € | Soundimports / R3 |
| Médian | **Monacor SAM-300D** | 300 W | **249,95 €** | Soundimports |
| Médian | Dayton SPA250 | 250 W | 282,45 € | Soundimports |
| Médian | Hypex FusionAmp FA251 (DSP) | 1 × 250 W, DSP ADAU1450 | 349,95 € (Soundimports) ; 369 € (Audiophonics) | |
| Médian | Dayton SPA250DSP | 250 W + DSP | 369 € (Audiophonics) ; 438,45 € (Soundimports) | |
| Haut | Monacor SAM-500D | 500 W | 399,95 € | Soundimports |
| Haut | minidsp PWR-ICE125 / PWR-ICE250 (DSP) | ICEpower | 449,95 € / 543,20-629,95 € | Soundimports / Audiophonics |
| Haut | **Hypex FusionAmp FA501** (DSP) | 1 × 500 W | **499,95 €** | Soundimports / Audiophonics 499 € |
| Haut | Dayton SPA500 / SPA1000 | 500 / 1 000 W | 574,95 € / 699,95 € | Soundimports |
| Haut (3 voies actif) | Hypex FA122 / FA123 / FA252 / FA253 / FA502 / FA503 | 2-3 canaux + DSP | 429,95 € / 499,95 € / 569,95 € / 649,95 € / 699,95 € / 789,95 € | Soundimports |

Kits caisson complets du commerce DIY (référence) : 8" 249,95 € ; 15" Reference 529,95 € ; 12" SDX12 749,95 € ; 15" Reference + radiateur passif 999,95-1 899,95 € (Soundimports, catégorie diy-subwoofer-kits) ; Atohm Eurus SWB-X (actif) 780 € l'unité (Audiophonics).

### 6.4 DSP et processeurs

| Gamme | Modèle | E/S | Prix | Source |
|---|---|---|---|---|
| Bas | Wondom ADAU1701 compact / avec carte RCA | 2 in / 4 out | 19,90 € / 31,90 € | Audiophonics |
| Bas | Tinysine TSA1701 / TSA1702B | ADAU1701 | 22,90 € / 32,57 € | Audiophonics |
| Bas | Programmateur USBi (Tinysine) / ICP5 Wondom | — | 23,91 € / 25-30 € (R3) | Audiophonics |
| Bas | Wondom AA-AP23123 (ADAU1701 préampli 2 → 4) | 2 / 4 | 42,90 € (Audiophonics) ; 49,95 € (Soundimports) | |
| Bas | Berrybak BDSP2.4U / PRO / MAX | 2 / 4 | 54,90 € / 69,90 € / 84,90 € | Audiophonics |
| Bas | Tinysine TSA1452B / TSA1453B (ADAU1452) | — | 84,90 € / 98,67 € | Audiophonics |
| Médian | York DSP 2x2 / York 2x4 (ADAU1466) | 2 / 2-4 | 89 € / 139 € | Audiophonics |
| Médian | miniDSP 2x4 (boîtier) | 2 / 4 | 119,95 € | Soundimports |
| Médian | **miniDSP 2x4 HD** | 2 / 4 + USB | **269,95-279 €** | Soundimports / Audiophonics |
| Médian | **Dayton DSP-408** | 4 / 8 | **259 €** (Audiophonics) ; 312,95 € (Soundimports) | |
| Médian | DSPeaker Anti-Mode 8033 Cinema / 8033S-II (correction grave caisson) | — | 349 € / 399-399,95 € | Audiophonics / Soundimports |
| Haut | miniDSP DDRC-24 (Dirac) | 2 / 4 | 469,95-509 € | Soundimports / Audiophonics |
| Haut | Dayton AXIS-8 | 8 canaux | 549-599,95 € | Audiophonics / Soundimports |
| Haut | miniDSP C-DSP 8x12 V2 (USB 8 → 12) | 8 / 12 | 594,15-699,95 € | Audiophonics / Soundimports |
| Haut | miniDSP Flex / Flex Eight | 2 / 4-8 | 649-799,95 € | Audiophonics / Soundimports |
| Haut | **miniDSP Flex HT** (HDMI ARC/eARC, 8 canaux LPCM, **sans décodage Atmos**) | 8 | **799 €** | Audiophonics / Soundimports |
| Haut | miniDSP Flex HTx | 8 sym. | 1 290-1 299,95 € | Audiophonics / Soundimports |
| Haut | miniDSP Harmony DSP 8x12 (12 × 40 W intégrés, Dirac) | 8 / 12 | 1 499 € | Audiophonics |
| Haut | miniDSP Flex HT+ / HTx+ (**décodage Atmos/DTS:X**, 8 canaux) | 8 | 1 099 € / 1 699 € | R3 (annonce on-mag, 17/11/2026) |
| Très haut | miniDSP Tide16 (processeur AV immersif) | 16 | 4 599,95 € | Soundimports |

### 6.5 Processeurs / préamplis A/V à pré-sorties (pour amplis ou enceintes actives DIY en Atmos)

| Modèle | Format | Prix | Source |
|---|---|---|---|
| **Tonewinner AT-200** | préampli-processeur 13 canaux, **7.2.4** Atmos | **1 190 €** | Audiophonics |
| Tonewinner AT-500 | préampli 16 canaux, 9.3.4 / 7.3.6 | 1 390 € | Audiophonics |
| Tonewinner AT-600 | préampli 16 canaux | 2 249 € | Audiophonics |
| Tonewinner AT-2700 / AT-2300PRO | AVR 7 canaux Atmos | 1 290 € / 1 490 € | Audiophonics |
| Pack Tonewinner AT-300 + AD-5100PA+ | processeur 16 canaux + ampli 5 canaux | 1 590 € | Audiophonics |
| Marantz AV 30 + Amp 30 / AV 20 + Amp 20 | séparés | 7 590 € / 11 000 € | R5 |

### 6.6 Alimentations

| Type | Modèle | Caractéristiques | Prix | Source |
|---|---|---|---|---|
| **Bloc externe** (aucun 230 V à câbler) | Adaptateur 24 V 5 A / 24 V 6 A | 120-144 W | 23,91 € / 26,90 € | Audiophonics |
| Bloc externe | Mean Well GST60A24 / GST90A24 / GST120A24 | 60 / 90 / 120 W | 29,95 € / 49,95 € / 69,95 € | Soundimports |
| Bloc externe | Fosi PS-32V-5A | 160 W | 32,45 € | Soundimports |
| Bloc externe | Adaptateur 36 V 6 A | 216 W | 44,91 € | Audiophonics |
| Bloc externe | Adaptateur 24 V 10 A | 240 W | 46,90 € | Audiophonics |
| Bloc externe | Fosi 48 V 5 A / GaN 48 V 5 A | 240 W | 56,95-69 € / 89 € | Soundimports / Audiophonics |
| Bloc externe | Adaptateur 48 V 8 A / 48 V 7 A / Huntkey 48 V 10 A | 336-480 W | 69 € / 99 € / 109 € | Audiophonics |
| **Open frame** (230 V dans le boîtier) | Mean Well RS-50-24 / RS-100-24 / RS-150-24 | 50-150 W | 15,90-24,95 € / 27,90-39,95 € / 44,95 € | Audiophonics / Soundimports |
| Open frame | **Mean Well LRS-150-36 / LRS-200-36** | 150 / 200 W | 24,57 € / 32,57 € | Audiophonics |
| Open frame | **Mean Well LRS-350-24 / -36 / -48** | 350 W | 39,90-49,90 € | Audiophonics |
| Open frame | Mean Well LRS-450-36 / -48 | 450 W | 54,90-55,90 € | Audiophonics |
| Open frame | Mean Well LRS-600-24 / -48 | 600 W | 75 € / 79,90 € | Audiophonics |
| Open frame PFC | MP-H250S48 / Mornsun LOF550 | 250 / 550 W | 44,90 € / 99-109 € | Audiophonics |
| Open frame | Mean Well RSP-200 / RSP-320 (PFC) | 200 / 320 W | 74,95-79,95 € / 89,95 € | Soundimports |
| Open frame | Mean Well SE-450-48 / SE-600-36 / SE-1000-48 | 450-1 000 W | 99 € / 109 € / 259 € | Audiophonics |
| Symétrique (Hypex UcD, IRS2092) | Connex SMPS300RE ± 24/36/48 V / SMPS240QR ± 36 V | 240-300 W | 74,91-104,90 € | Audiophonics |
| Accessoire | Hypex softstart | — | 45,90-46,95 € | Audiophonics / Soundimports |
| Accessoire | Transformateur torique 100 VA 2 × 24 V | — | 69,90 € | Audiophonics |
| Accessoire | Embase IEC avec fusible et interrupteur, câblage, fusibles | — | 5-15 € (estimation) | — |
| Accessoire | Protection HP / temporisation (LJM, UPC1237) | — | 8,90-12,90 € | R3 (Audiophonics) |

### 6.7 Boîtiers d'électronique (estimation)

| Poste | Fourchette | Commentaire |
|---|---|---|
| Boîtier aluminium du commerce (type « Galaxy » ou profilé) pour ampli multicanal | 30-120 € (estimation) | non relevé |
| Boîtier DIY bois/MDF + plaque alu de face arrière | 15-40 € (estimation) | — |
| Dissipateur pour TPA3255 6 canaux | 10-30 € (estimation) | — |
| Connectique châssis (RCA, borniers, embase IEC, interrupteur) | 15-40 € (estimation) | à partir des prix unitaires § 4.8 |

### 6.8 Sortie multicanal depuis un PC

| Solution | Sorties | Prix | Source |
|---|---|---|---|
| 7.1 analogique de la carte mère (jacks 3,5 mm) | 8 | **0 €** (déjà présent) | — |
| StarTech carte son USB 7.1 + S/PDIF | 7.1 | 49,95 € | LDLC (recherche « carte son 7.1 », 04/12/2026) |
| **Wondom UCM-D2A-SA9128** (USB → 8 sorties analogiques / 4 I2S, module nu) | 8 | **57,90 €** | Audiophonics |
| ASUS Xonar U7 MKII (USB) | 7.1 | 88-138 € neuf ; 49 € occasion | R3 |
| ASUS Strix Soar (PCIe) | 7.1 | 99,95 € (rupture) | LDLC |
| Creative Sound Blaster X4 (USB) | 7.1 | 122-149 € | R3 |
| **Behringer UMC1820** (interface pro, sorties jack symétriques) | 10 sorties ligne (R3) | **169 €** | Thomann (04/12/2026) |
| miniDSP MCHStreamer (USB → I2S/TDM/ADAT) | numérique | 149-169 € | Audiophonics |
| Wondom GAB8 (USB 7.1 + amplification 10 canaux) | 10 amplifiés | 79 € + alim. | § 6.1 |
| HDMI LPCM 7.1 / Atmos vers AVR ou processeur | — | prix de l'AVR (§ 7) | R3 |

### 6.9 Mesure (rappel des prix, utile pour le budget « outillage »)

| Produit | Prix | Source |
|---|---|---|
| Dayton EMM-6 (micro électret, nécessite une interface avec alim. fantôme) | 74,95 € | Audiophonics |
| **miniDSP UMIK-1** (USB) | **109 €** | Audiophonics |
| miniDSP UMIK-2 (USB) | 265 € | Audiophonics |
| LCR-mètre (tri des composants de filtre) | 20-40 € (estimation, R3) | — |
| Dayton DATS V3 (mesure Thiele-Small) | non relevé | — |

---

## 7. Amplis-tuners A/V (branche B)

### 7.1 Neufs (repris de R5, relevés du 04/12/2026)

| Canaux amplifiés | Modèle repère | Prix | Formats possibles |
|---|---|---|---|
| 5.2 | Denon AVC-S670H / Yamaha RX-V4A | **499 €** | 5.1 (pas d'Atmos) |
| 5.2 | Marantz NR-1510 | 629 € | 5.1 |
| 7.2 | **Denon AVR-X1800H DAB** | **649 €** (prix public 889 €) | 7.1 ou 5.1.2 |
| 7.2 | Onkyo TX-NR5100 / TX-NR6100 | 690 € | 7.1 / 5.1.2 |
| 7.2 | Yamaha RX500A / RX-V6A / Sony TA-AN1000 | 699 € / 799 € / 799 € | 7.1 / 5.1.2 |
| 7.2 | Denon AVC-X2850H / AVR-X2900H DAB | 839 € / 990 € | 7.1 / 5.1.2 |
| 7.2 | Marantz Cinema 70S S2 / Cinema 60 S2 | 1 090 € / 1 449 € | 7.1 / 5.1.2 (pré-sorties) |
| 9.2 | **Onkyo TX-NR7100** | **990 €** | 5.2.4 / 7.2.2 |
| 9.2 | Onkyo TX-RZ30 / TX-RZ50 | 1 390 € / 1 690 € | 5.1.4 / 7.1.2 |
| 9.4 (traitement 11.4) | **Denon AVC-X3900H** | **1 490 €** | 7.1.4 avec 2 canaux d'ampli externe (+ 149 €) |
| 9.4 (11.4) | Denon AVC-X4800H / Marantz Cinema 50 S2 | 2 049 € / 2 090 € | idem |
| 11.2 | **Onkyo TX-RZ70** | **2 990 €** | 7.2.4 natif |
| 11.4 | **Denon AVC-X6800H** | **3 690 €** | 7.2.4 natif |
| 13.4 / 15.4 | Denon AVC-A10H / AVC-A1H | 4 690 € / 7 290 € | 7.2.6 / 9.2.4 et plus |

Détails, sources et comparaisons : **R5 § 4**.

**Prix par configuration (synthèse R5, entrée de gamme)** : 5.1 → 499 € ; 7.1 / 5.1.2 → 649 € ; 5.1.4 → 990 € ; 7.1.4 / 7.2.4 → 1 490 € + 149 € (ampli stéréo) = **1 639 €**, ou 2 990 € en 11 canaux natifs.

### 7.2 Occasion (prix demandés sur Leboncoin, toute la France, 04/12/2026)

| Modèle (année approx.) | Canaux | Prix demandé | Référence d'annonce |
|---|---|---|---|
| Denon AVR-X1200W (2015, Atmos non) | 7.2 | 230 € | leboncoin.fr/ad/photo_audio_video/3319053604 |
| Denon AVR-X1500H (2019) | 7.2 (5.1.2) | 230 € | /3316796028 |
| Denon AVR-X1400H (+ lecteur Sony, lot) | 7.2 | 320 € (lot) | /3305531663 |
| Onkyo TX-RZ710 | 7.2 | 320 € | /3305262977 |
| Denon AVR-X3300W | 7.2 | 370 € / 500 € | /3319660555 ; /2947749113 |
| Denon AVR-X3400H | 7.2 | 400 € | /3165638155 |
| **Denon AVR-X2700H** (2020, 8K) | 7.2 (5.1.2) | **400 € / 530 € / 550 €** | /3305812423 ; /3322125257 ; /3317268556 |
| Denon AVR-X4100W | 7.2 | 450 € | /3245501939 |
| Denon AVR-X2400H | 7.2 | 450 € | /2439390833 |
| Denon AVR-X3200W | 7.2 | 475 € | /2875866094 |
| Denon AVR-X1700H (dans un lot avec enceintes Jamo) | 7.2 | 550 € (lot) | /3308052607 |
| Denon AVR-X1600H | 7.2 | 600 € (prix élevé pour le modèle) | /2349286974 |
| **Denon AVC-X3700H** (9.2, 7.1.4 avec ampli externe) | 9.2 | **680 €** | /3319284684 |
| **Denon AVR-X4500H** (9.2) | 9.2 | **720 €** | /3294959063 |
| Denon AVR-X7200WA | 9.2 | 899 € | /3319224999 |
| **Denon AVC-X4700H** | 9.2 | **1 150 €** | /3320102539 |
| Denon AVC-X3900H (annoncé « neuf ») | 9.4 | 1 150 € | /3319521599 |
| Denon AVC-X6700H | 11.2 | 1 900 € | /3240444567 |

URL de la recherche : https://www.leboncoin.fr/recherche?text=ampli%20home%20cinema%20atmos%20denon (78 annonces, relevé par Firecrawl). Les liens d'annonce ont la forme `https://www.leboncoin.fr/ad/photo_audio_video/<n°>`.

**Lecture** : un 7.2 Atmos récent (X1700H/X2700H, compatible 5.1.2) se trouve à **400-550 €** d'occasion (≈ 60-85 % du prix neuf du X1800H à 649 €) ; un 9.2 capable du 7.1.4 avec ampli externe (X3700H, X4500H) à **680-720 €** (≈ 45 % du X3900H neuf) ; un 9.2 récent (X4700H) à **1 150 €**. Ce sont des prix demandés, négociables ; ajouter le risque (pas de garantie, HDMI 2.1 de première génération sur certains modèles 2020, fin des mises à jour logicielles).

---

## 8. Tableau maître de chiffrage (valeurs centrales à reprendre dans S1)

Valeurs **unitaires** sauf mention ; « bas / médian / haut » = valeur centrale (fourchette entre parenthèses). Les lignes en italique sont des estimations.

| Poste | Bas | Médian | Haut | Sections |
|---|---|---|---|---|
| Tweeter | 18 € (15-25) | 40 € (30-57) | 150 € (85-200) | 1.1 |
| Boomer 13-17 cm | 30 € (17-35) | 73 € (45-100) | 170 € (110-215) | 1.2 |
| Médium | 30 € (25-35) | 75 € (60-90) | 175 € (100-200) | 1.3 |
| Coaxial 13-16 cm | 55 € (42-65) | 120 € (88-155) | 240 € (200-280) | 1.4 |
| HP plafond tout fait | 60 € (55-66) | 100 € (98-140) | 330 € (300-360) | 1.5 |
| HP caisson 25-30 cm | 70 € (60-120) | 260 € (145-300) | 360 € (320-400) | 1.6 |
| HP caisson 38 cm | 260 € | 330 € (280-380) | 420 € (390-450) | 1.6 |
| Radiateur passif 25-30 cm | 55 € (50-63) | 110 € (70-140) | 170 € (155-200) | 1.7 |
| Filtre satellite 2 voies | 12 € | 25 € | 60 € | 2, R3 |
| Filtre 2 voies « sérieux » / MTM | 25-30 € | 50-60 € | 120-150 € | 2, R3 |
| Filtre 3 voies | 50 € | 100 € | 250 € | 2, R3 |
| Panneau 18 mm (€/m²) | 23 € (MDF) | 34 € (eucalyptus / MDF petit format) | 44 € (feuillus) ; *60-90 € (bouleau)* | 3.1 |
| Bornier (par enceinte) | 1,5-3 € | 10-15 € (paire Dayton / cuvette) | 20-40 € | 4.8 |
| Colle + visserie + joint (par enceinte) | 3 € | 5 € | 8 € | 4.1-4.2 |
| Amortissant (satellite / caisson) | 2 € / 8 € | 5 € / 15 € | 15 € / 30 € | 4.3 |
| Évent (si reflex) | 4 € | 10 € | 25-70 € | 4.6 |
| Finition (satellite) | 5 € (peinture) | 15-25 € (Duratex / vinyle) | 30-60 € (placage, laque) | 4.4 |
| Grille (par enceinte) | *4 € (DIY)* | 13-17 € | 20-40 € | 4.5 |
| Pieds / fixations (par enceinte) | 3-6 € (pieds caoutchouc / support mural) | *15-25 €* | 75-90 € (pied du commerce, moitié de paire) | 4.7 |
| Câble HP (€/m) | 0,41 € | 1,7-2,6 € | 4-6 € | 5.1 |
| Câble d'encastrement FRNC (€/m) | 2,15 € | 3,1-3,9 € | 4,7-7 € | 5.2 |
| Amplification par canal (module nu) | 8-12 € | 15-27 € | 130-450 € | 6.1 |
| Alimentation (par ampli multicanal) | 25-45 € (bloc externe) | 40-80 € (LRS / 48 V) | 100-260 € | 6.6 |
| *Boîtier + connectique ampli* | *30 €* | *60 €* | *150 €* | 6.7 |
| Plaque ampli caisson | 150 € (SPA100-D) | 250 € (SAM-300D) | 500 € (FA501) | 6.3 |
| DSP | 20-50 € (ADAU1701) | 260-280 € (DSP-408, 2x4 HD) | 600-800 € (C-DSP 8x12, Flex HT) | 6.4 |
| Sortie PC multicanal | 0 € (carte mère) | 50-60 € (USB 7.1) | 169 € (UMC1820) | 6.8 |
| AVR neuf 5.1 / 7.1-5.1.2 / 7.1.4 | 499 € / 649 € / 1 639 € | 649 € / 990 € / 2 198 € | 2 049 € / 2 049 € / 3 690 € | 7.1, R5 |
| AVR occasion 5.1.2 / 7.1.4 | 400-550 € / 680-720 € | — | 1 150 € (X4700H) | 7.2 |
| Processeur Atmos à pré-sorties (7.2.4) | 1 190 € (Tonewinner AT-200) | 1 390 € | 7 590 € (Marantz AV 30 + Amp 30) | 6.5 |
| Micro de mesure | 75 € (EMM-6, + interface) | 109 € (UMIK-1) | 265 € (UMIK-2) | 6.9 |
| Port (Soundimports) | 8,45 € ; gratuit ≥ 199 € | — | — | 0.1 |

---

## 9. Fiches de chiffrage types (calculs à partir du tableau maître)

Ces fiches **ne sont pas des conceptions** : elles additionnent des prix unitaires pour donner des ordres de grandeur réutilisables. Les choix de HP sont des exemples de prix, pas des recommandations acoustiques (le couplage HP / coffret / filtre relève de R2/R3 et des livrets ultérieurs).

### 9.1 Satellite / surround / frontale compacte 2 voies (13-16 cm + tweeter), passive

| Poste | Bas | Médian | Haut |
|---|---|---|---|
| Boomer | SB13PFC25-4 28,45 € | SB15NRXC30-8 68,45 € | Satori MW16P-8 174,95 € |
| Tweeter | ND25FA-4 15,95 € | SB26STC-C000-4 34,95 € | Satori TW29DN-8 154,95 € |
| Filtre | 12 € | 50 € | 120 € |
| Bornier | 2,95 € | 10,45 € (paire BPA-38SN) | 20,95 € (paire Jantzen) |
| Panneau | 0,5 m² MDF × 22,6 € = 11,30 € | 0,6 m² MDF × 22,6 € = 13,56 € | 0,7 m² contreplaqué × 43,6 € = 30,52 € |
| Amortissant | 2 € | 5 € | 10 € |
| Colle, vis, joint, câblage interne | 4 € | 6 € | 10 € |
| Finition | 5 € (peinture) | 15 € (peinture soignée / vinyle) | 30 € (placage) |
| Grille | — | 8 € (DIY) | 20 € |
| **Total par enceinte** | **≈ 82 €** | **≈ 211 €** | **≈ 571 €** |

### 9.2 Enceinte de plafond (Atmos) DIY à base de coaxial vs tout fait

| Poste | Bas | Médian | Haut |
|---|---|---|---|
| Coaxial | Dayton CX120-8 41,95 € | SB16PFC25-4-COAX 56,95 € | Seas L12RE/XFC 199,95 € |
| Filtre simple (passe-haut / correction) | 6 € | 15 € | 60 € |
| Caisson arrière MDF 10-12 mm (0,3 m²) + amortissant | 8 € | 10 € | 20 € |
| Grille + fixation | 12,95 € (grille poly) | 15 € | 30 € |
| Câblage, bornier | 3 € | 5 € | 8 € |
| **Total par HP DIY** | **≈ 72 €** | **≈ 102 €** | **≈ 318 €** |
| **Équivalent tout fait (unité)** | Dayton ME650C **66 €** | Dayton ME620C **98 €** | QI 65 CW / QI 80 CP **300-360 €** |

Lecture : pour l'enceinte de plafond, le DIY et l'OEM tout fait sont **au même prix** à gamme égale (relevé Soundimports).

### 9.3 Caisson de basses 30-38 cm actif (plaque d'ampli)

| Poste | Bas | Médian | Haut |
|---|---|---|---|
| HP | Dayton PCS12-4 66,95 € | Dayton RSS315HF-4 299,95 € | Dayton UMII15-22 379,95 € |
| Plaque ampli | Dayton SPA100-D 149,95 € | Monacor SAM-300D 249,95 € | Hypex FA501 499,95 € |
| Panneau | 1,6 m² MDF × 22,6 € = 36,16 € | 1,8 m² MDF × 22,6 € = 40,68 € (double façade) | 2,5 m² contreplaqué × 43,6 € = 109 € |
| Évent ou radiateur passif | évent 10 € | évent 25 € | kit évent 49,95 € |
| Amortissant | 8 € | 15 € | 25 € |
| Colle, vis, inserts, joint | 8 € | 10 € | 15 € |
| Pieds | 10 € | 15 € | 40 € |
| Finition | 15 € | 30 € | 60 € |
| **Total** | **≈ 304 €** | **≈ 686 €** | **≈ 1 179 €** |
| Repère kits DIY complets (Soundimports) | 8" 249,95 € | 15" Reference 529,95 € | 12" SDX12 749,95 € ; 15" Ref. + PR 999,95 € |

### 9.4 Électronique branche A (PC / préamplifié) — bloc électronique seul

| Poste | Bas (5.1-7.1, « tout intégré ») | Médian (7.1 + caisson) | Haut (7.1 « pro ») |
|---|---|---|---|
| Sortie PC | carte mère 0 € ou USB 7.1 intégré au GAB8 | Wondom UCM-D2A 57,90 € | Behringer UMC1820 169 € |
| Amplification | Wondom GAB8 10 × 50 W 79 € | Module 6 × TPA3255 159 € + module 2 × TPA3255 49,90 € | 4 × Hypex NC252MP = 1 039,80 € (8 canaux) |
| Alimentation | bloc 24 V 6 A 26,90 € | Mean Well LRS-350-48 39,90 € + embase/fusibles 10 € | intégrée aux NC252MP |
| DSP / gestion du grave | dans le pilote PC / GAB8 | miniDSP 2x4 HD 279 € (caisson + corrections) | miniDSP C-DSP 8x12 V2 594,15 € |
| Boîtier, connectique | 30 € | 60 € | 150 € |
| Caisson | voir 9.3 (plaque incluse) | voir 9.3 | voir 9.3 |
| **Total électronique (hors caisson)** | **≈ 136 €** | **≈ 656 €** | **≈ 1 953 €** |

### 9.5 Électronique branche B (kit passif + AVR)

| Configuration | AVR neuf entrée | AVR occasion | AVR neuf haut |
|---|---|---|---|
| 5.1 | 499 € | ≈ 230 € (X1500H, Atmos non utilisé) | 2 049 € |
| 7.1 / 5.1.2 | 649 € | 400-550 € | 2 049 € |
| 5.1.4 / 7.1.2 | 990 € (TX-NR7100) | 680-720 € (X3700H, X4500H) | 2 049 € |
| 7.1.4 / 7.2.4 | 1 639 € (X3900H + ampli stéréo) | ≈ 830-870 € (X3700H/X4500H + ampli stéréo 149 €) | 3 690 € (X6800H) |

Câble HP pour un 7.2.4 (calcul) : ≈ 11 enceintes × 8 m en moyenne = 90 m → bobine 100 m 41 € (bas) / 206 € (médian, sssnake) / ≈ 215-470 € (FRNC encastrable).

---

## 10. Paramètres de prix les plus influents (observations factuelles issues de la base)

| Paramètre | Écart observé bas → haut | Commentaire |
|---|---|---|
| Gamme des HP (par enceinte 2 voies) | 44 € → 330 € (× 7,5) | premier poste d'une enceinte, quelle que soit la gamme |
| HP caisson + plaque | 217 € → 880 € (× 4) | le caisson médian (≈ 690 €) coûte autant que 3 satellites médians |
| Électronique branche A | 136 € → 1 950 € (× 14) | l'écart le plus fort : module chinois multicanal vs modules Hypex |
| AVR (branche B) | 499 € → 3 690 € ; occasion −30 à −55 % | le passage au .4 (9-11 canaux) double le prix de l'AVR neuf |
| Filtre passif | 12 € → 120 € par 2 voies (× 10) | relativement faible en valeur absolue en gamme basse |
| Bois | 11 € → 31 € par satellite (× 3) | < 15 % du coût d'une enceinte, sauf en gamme basse |
| Finition | 5 € → 60 € par enceinte (× 12) | poste « caché » qui peut égaler le coût des HP en gamme basse |
| Câble (7.2.4) | 41 € → 470 € | dépend surtout de l'encastrement ou non |

---

## Hypothèses et incertitudes

1. **Source principale unique pour les HP** : la quasi-totalité des prix de HP vient de Soundimports (NL). Les recoupements possibles avec Audiophonics (Dayton ND25FA, TCP115, RSS265HF, RSS315HF, RSS390HF) montrent des écarts de **0 à 10 %** (Audiophonics parfois moins cher). Les autres distributeurs UE (Lautsprechershop, Hifi-Selbstbau, Intertechnik, Monacor France) n'ont pas pu être relevés ; certains HP (SB Acoustics, Seas, Scan-Speak) peuvent être 5-15 % moins chers ailleurs ou en promotion (estimation).
2. **TVA** : les prix Soundimports sont les « lowPrice » des données structurées de la page, qui correspondent au prix TTC affiché ; la page de livraison ne précise pas si la TVA française (20 %) ou néerlandaise (21 %) est appliquée à un client français. Écart possible ≈ 1 % : négligeable pour le chiffrage.
3. **Troncature du relevé** : les catégories les plus fournies (bas-médiums, selfs à air, résistances, condensateurs film) ont été relevées sur 14 pages (336 références chacune) et ne sont donc **pas exhaustives** ; un tri complémentaire « du moins cher » a été fait pour les bas-médiums. Les fourchettes restent représentatives.
4. **Prix « lowPrice »** : pour un produit à variantes (valeur de self, de condensateur, impédance), le prix affiché est le prix de la variante la moins chère.
5. **Panneaux** : les prix relevés sont ceux de **petits et moyens formats en grande surface** ; le grand panneau MDF 2 800 × 2 070 mm chez un négociant, généralement moins cher au m², n'a pas pu être relevé (Leroy Merlin, ManoMano, Brico Dépôt, Bricoman bloqués) : **12-18 €/m² est une estimation**. Le contreplaqué bouleau multiplis (« Baltic birch ») n'a pas été trouvé : **60-90 €/m² est une estimation**.
6. **Découpe** : service annoncé par Castorama, tarif non relevé ; les montants donnés sont des estimations.
7. **AVR d'occasion** : prix **demandés** sur une seule plateforme à une date donnée (78 annonces, dont une partie hors sujet) ; les prix de transaction sont généralement inférieurs de 5-15 % (estimation). eBay (ventes conclues) était inaccessible.
8. **Puissances des modules chinois** : les valeurs de puissance des fiches (souvent à 10 % de distorsion, alimentation maximale) ne sont pas comparables à celles des AVR ; voir R3.
9. **Fiches types (§ 9)** : sommes arithmétiques de prix unitaires et d'estimations ; elles n'intègrent ni le port (8,45 € par commande Soundimports sous 199 €), ni les erreurs/rebuts (prévoir 5-10 % de marge, estimation), ni l'outillage, ni le temps.
10. **Volatilité** : les prix des modules d'amplification et DSP chinois varient beaucoup selon les stocks ; les prix des AVR suivent un cycle annuel (baisse du modèle N-1 à l'arrivée du modèle N, souvent en automne).
11. **Quota de recherche** : le quota de recherches web de la session était épuisé dès le début de cette section ; la base a été construite par lecture directe des sites marchands (curl, Playwright) et de deux appels Firecrawl (dont un en échec). Aucun moteur de recherche n'a été utilisé pour R8 ; certaines références (gaine ICTA, sous-couche MDF, placage véritable, boîtiers alu) restent donc à l'état d'estimation.

## Sources (consultées le 04/12/2026)

**Soundimports (NL)** — catégories relevées intégralement ou sur 14 pages :
- Tweeters : https://www.soundimports.eu/en/audio-components/tweeters/dome-tweeter/ ; /amt-tweeter/ ; /ring-radiator-tweeter/ ; /horn-waveguide-tweeter/ ; /compression-driver/
- Woofers : https://www.soundimports.eu/en/audio-components/woofers/bass-mid-woofer/ (et `?sort=lowest`) ; /coaxial-woofer/ ; /full-range-woofer/ ; /mid-range-woofer/ ; /passive-radiator/ ; /subwoofer/
- HP encastrables : https://www.soundimports.eu/en/home-audio/speakers/built-in-speakers/
- Filtres : https://www.soundimports.eu/en/crossover-components/coils/air-core-coils/ ; /coils/ferrite-core-coils/ ; /coils/iron-core-coils/ ; /capacitors/film-foil-capacitors/ ; /capacitors/electrolytic-capacitors/ ; /resistors/ ; /printed-circuit-boards-pcb/ ; /assembled-crossovers/
- Accessoires : https://www.soundimports.eu/en/accessories/binding-posts/binding-posts/ ; /binding-posts/back-plates/ ; /binding-posts/screw-terminal-cups/ ; /binding-posts/pressfit-terminal-cups/ ; /cables/speaker-wire/ ; /cabinet-hardware/bassreflex-ports/ ; /cabinet-hardware/speaker-damping/ ; /cabinet-hardware/speaker-grills/ ; /cabinet-hardware/speaker-cloth/ ; /cabinet-hardware/speaker-cabinet-feet/ ; /cabinet-hardware/screws-and-bolts/ ; /cabinet-hardware/mounting-hardware/ ; /cabinet-hardware/cabinet-coating/ ; /cabinet-hardware/gasketing-tape/ ; /connectors/banana-plugs/ ; /stands-mounts/speaker-stands/ ; /stands-mounts/ceiling-wall-brackets/ ; /power-supplies/power-supply-modules/ ; /power-supplies/power-adapters/ ; /speaker-cabinets/bookshelf-speaker-cabinets/ ; /speaker-cabinets/subwoofer-speaker-cabinets/
- Électronique : https://www.soundimports.eu/en/audio-components/amplifier-modules/ ; /audio-components/plate-amplifiers/ ; https://www.soundimports.eu/en/home-audio/dsp-modules/ ; /home-audio/dac-converters/ ; /home-audio/amplifiers/power-amplifiers/ ; /home-audio/amplifiers/subwoofer-amplifiers/ ; https://www.soundimports.eu/en/diy-kits/diy-subwoofer-kits/ ; /diy-kits/diy-speaker-kit/
- Fiches produit consultées (exemples) : https://www.soundimports.eu/en/dynavox-202427.html ; /vibrofiltr-premium-3.html ; /acry-tech-dtkp-b.html ; /muhwolle.html ; /sure-electronics-aa-ab34181.html ; /sure-electronics-aa-ja33288.html ; /dayton-audio-sab-1060.html ; /dayton-audio-kabd-4100.html ; /sure-electronics-aa-ab32221.html ; /sure-electronics-aa-ab32511.html
- Livraison : https://www.soundimports.eu/en/service/shipping-returns/

**Audiophonics (FR)** — recherches internes `https://www.audiophonics.fr/fr/recherche?search_query=<terme>` pour : TPA3116, TPA3255, TPA3251, MA12070, 6 canaux, 8 canaux, 4 canaux, ICEpower, Hypex, Purifi, alimentation 24V / 36V / 48V, ADAU1701, ADAU1452, miniDSP, Wondom, DSP, USB 8 canaux, carte son 7.1, Dayton Audio, SB Acoustics, bornier, câble haut-parleur, Fosi, subwoofer. Fiches citées, par exemple :
- https://www.audiophonics.fr/fr/modules-amplificateurs/module-amplificateur-class-d-tpa3255-2x160w-4-ohm-p-16657.html
- https://www.audiophonics.fr/fr/modules-amplificateurs/amplificateur-de-puissance-6ch-300w-p-20463.html
- https://www.audiophonics.fr/fr/modules-amplificateurs/wondom-gab8-p-18755.html
- https://www.audiophonics.fr/fr/modules-amplificateurs/dayton-audio-sab-1060-p-22141.html
- https://www.audiophonics.fr/fr/modules-amplificateurs/wondom-aa-ab34181-module-amplificateur-tda7498-class-d-6-x-100-w… (URL tronquée au relevé)
- https://www.audiophonics.fr/fr/modules-amplificateurs/3e-audio-1ch-p-18568.html
- https://www.audiophonics.fr/fr/modules-amplificateurs/hypex-fusionamp-fa501-module-amplificateur-ncore-1x5… (URL tronquée)
- Livraison : https://www.audiophonics.fr/fr/content/1-livraison

**Castorama (FR)** — recherches `https://www.castorama.fr/search?term=<terme>` (medium, MDF, contreplaqué, colle à bois, vis 4 × 40, laine de roche, ouate, peinture 0,5 L, câble HP, presse-étoupe, placage, bitume) ; fiches citées dans les tableaux § 3-5.

**Thomann (DE/FR)** : https://www.thomann.de/fr/search_dir.html?sw=cable%20haut-parleur%20au%20metre ; https://www.thomann.de/fr/search_dir.html?sw=Behringer%20UMC1820

**LDLC (FR)** : https://www.ldlc.com/recherche/carte%20son%207.1/

**Leboncoin (FR)** : https://www.leboncoin.fr/recherche?text=ampli%20home%20cinema%20atmos%20denon (via Firecrawl)

**Rapports du projet** : `01-recherches/R3-electronique-filtrage-amplification-decodage.md` (coûts de filtre par type d'enceinte, cartes son, plaques caisson, AVR à pré-sorties) ; `01-recherches/R5-marche-commerce.md` (AVR neufs § 4, ampli stéréo d'appoint).

## Sources bloquées (demande d'accès manuelle possible)

| Site | Problème | Données manquantes |
|---|---|---|
| leroymerlin.fr | 403 (curl) ; page vide sous Playwright (protection anti-robot) | grands panneaux MDF, découpe, gaine ICTA, vinyle |
| manomano.fr | 403 | panneaux, quincaillerie |
| bricomarche.com, mr-bricolage.fr, bricoman.fr, leclercbrico.fr | 403 | panneaux, découpe |
| bricodepot.fr | 404 sur la recherche | panneaux |
| hornbach.fr | recherche 404 | panneaux, service de découpe (prix affichés en magasin) |
| son-video.com | 403 | AVR (déjà couvert par R5), câbles |
| ebay.fr (ventes conclues) | 403 (curl, Playwright, Firecrawl) | prix de transaction d'AVR d'occasion |
| conrad.fr | 403 | composants, alimentations |
| monacor.fr, loudspeakerfreaks.de | délai dépassé | HP Monacor, comparaison de prix |
| lautsprechershop.de | recherche interne non exploitable par script | recoupement des prix HP |
| WebSearch | quota de la session épuisé au démarrage de R8 | recherche de fournisseurs alternatifs (bouleau, découpe en ligne, PCB) |
