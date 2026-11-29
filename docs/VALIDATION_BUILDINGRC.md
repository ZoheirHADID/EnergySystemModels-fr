# Validation de BuildingRC sur la littérature

**Date** : 2026-11-29. Document compagnon de
`COMPARAISON_BUILDINGRC_LITTERATURE.md`.

Valider signifie ici **reproduire avec `BuildingRC` des exemples publiés**.

---

## 1. Bilan

| Source | Exemple reproduit | Référence | Verdict |
|---|---|---|---|
| **BESTEST** (Judkoff & Neymark, 1995, NREL/TP-472-6231) | cas 600, 620, 900, 920, 600FF, 900FF | 8 logiciels | **reproduit** |
| **Wang & Xu**, 2006, `10.1016/j.ijthermalsci.2005.06.009` | mur multicouche, régime dynamique | CTF et tableau 2 | **reproduit** |
| **Vivian et al.**, 2017, `10.1016/j.enbuild.2017.06.021` | pièce et appartement, 96 configurations | TRNSYS | **reproduit en chauffage ; froid reproduit à Palerme et Venise, pas à Vienne ni Helsinki** |

Domaine couvert : zone unique, bilan sensible, vitrages sud, est et ouest, sans
brise-soleil, consignes constantes par saison.

---

## 2. BESTEST

Montage **figé avant la lecture des résultats de référence**, entièrement tiré
de la spécification (coefficients combinés des tableaux 1-5 et 1-6, répartition
solaire du tableau 1-9, transmission angulaire du tableau 1-8, infiltration
corrigée de l'altitude).

### 2.1 Besoins et pointes : 16 sur 16 dans l'intervalle de référence

| Cas | Chauffage MWh | Froid MWh | Pointe chaud kW | Pointe froid kW |
|---|---|---|---|---|
| 600 | 4,62 [4,30 ; 5,71] | 6,90 [6,14 ; 7,96] | 3,83 [3,44 ; 4,35] | 6,38 [5,97 ; 6,81] |
| 620 | 4,85 [4,61 ; 5,94] | 4,32 [3,42 ; 5,00] | 3,84 [3,59 ; 4,38] | 3,94 [3,63 ; 5,10] |
| 900 | 1,39 [1,17 ; 2,04] | 2,80 [2,13 ; 3,42] | 3,37 [2,85 ; 3,80] | 3,48 [2,89 ; 3,57] |
| 920 | 3,44 [3,31 ; 4,30] | 2,72 [1,84 ; 3,09] | 3,60 [3,31 ; 4,06] | 2,97 [2,39 ; 3,51] |

### 2.2 Écarts entre cas (sensibilités) : 11 sur 12

620−600, 900−600 et 920−900. **Seul hors intervalle** : chauffage 920−900,
2,054 MWh pour [2,070 ; 2,505].

### 2.3 Évolution libre : 4 sur 6 dans l'étendue des huit programmes

| | T max °C | T min °C | T moyenne °C |
|---|---|---|---|
| 600FF | 68,6 [64,9 ; 69,8] | −17,5 [−18,8 ; −10,0] | **26,06** [24,2 ; 25,9] |
| 900FF | 43,8 [41,8 ; 44,8] | −2,7 [−6,4 ; −1,6] | **26,08** [24,5 ; 25,9] |

Les deux températures moyennes dépassent la plus haute valeur d'environ 0,2 K.

### 2.4 Rayonnement incident annuel (`SolarSystem`), kWh/m²

| Sud | Est | Ouest | Nord | Horizontal |
|---|---|---|---|---|
| 1509 [1456 ; 1566] | 1158 [959 ; 1217] | 972 [857 ; 1086] | 371 [367 ; 457] | **1851** [1797 ; 1832] |

L'horizontale dépasse d'environ 1 %.

### 2.5 Sensibilité aux choix

| Variante | Besoins et pointes dans l'intervalle | T moyenne libre °C |
|---|---|---|
| montage figé | 16/16 | 26,1 |
| + rayonnement du ciel | 16/16 | 25,0 (dans l'étendue) |
| parois en 3R2C | 16/16 | 26,1 |
| solaire au prorata des surfaces | 15/16 | 26,3 |
| angle générique `pvlib` `physical` | 14/16 | 27,1 |
| sans correction d'angle | 10/16 | 28,0 |

**La transmission du vitrage selon l'angle est le paramètre déterminant.**
Fournir la table du vitrage (`Fenetre.modificateur_angle`) quand elle est
disponible.

Non reproduits : 610, 630, 910, 930 (brise-soleil), 640, 940 (réduit de nuit),
650, 950 (ventilation nocturne), 960 (véranda), 990 (sol).

---

## 3. Wang & Xu (2006)

| Contrôle | Résultat |
|---|---|
| paramètres du 3R2C optimal (tableau 2) | retrouvés à moins de 2,5 % |
| réponse en fréquence contre les CTF (tableau 1) | 0,6 % en amplitude à 24 h |
| `BuildingRC`, parois par couches, flux horaire contre CTF | **écart moyen 1,85 %**, déphasage −0,07 h |
| `BuildingRC`, parois 3R2C | écart moyen 9,4 %, environ 1 h de retard |

Le retard du 3R2C vient de la réduction (vérifié sur les réponses en
fréquence). Le profil air-soleil utilisé est le nôtre : ces écarts ne se
comparent pas aux 3,4 % de l'article. La résistance totale imprimée au
tableau 2 (0,5455) est inexacte : les couches et les CTF donnent 0,5464.

**Recommandation** : `discretisation='couches'` (défaut).

---

## 4. Vivian et al. (2017)

Chaque fichier météo reçoit l'instant solaire qui accorde le mieux **ses
propres colonnes** (`ghi` et `dni·cos z + dhi`, à 1 W/m² près) : +60 min pour
les fichiers IGDG (Palerme, Venise), +30 min pour les IWEC (Vienne, Helsinki).
Ce critère n'utilise pas TRNSYS. Il a été ajouté après le premier calcul.

### 4.1 Écart absolu médian à TRNSYS

| Bâtiment, grandeur | BuildingRC | 5R1C article | 7R2C article |
|---|---|---|---|
| pièce, besoin chauffage | 7,0 % | 8,1 % | 6,4 % |
| appartement, besoin chauffage | 4,2 % | 4,6 % | 4,1 % |
| pièce, pointe chauffage | 4,4 % | 6,3 % | 4,1 % |
| appartement, pointe chauffage | 5,2 % | 4,2 % | 2,0 % |
| pièce, pointe froid | 19,2 % | 20,0 % | 5,8 % |
| appartement, pointe froid | **18,7 %** | 13,2 % | 2,2 % |
| pièce, besoin froid | **31,1 %** | 4,0 % | 3,5 % |
| appartement, besoin froid | **28,4 %** | 3,8 % | 1,5 % |

La comparaison avec les colonnes 5R1C et 7R2C n'est pas à armes égales : les
auteurs y injectent les gains solaires de TRNSYS, `BuildingRC` calcule les
siens. La correction d'horodatage améliore les besoins et **dégrade la pointe
de froid** d'environ 3 points.

### 4.2 Besoin de froid par ville (écart médian signé)

| Palerme | Venise | Vienne | Helsinki |
|---|---|---|---|
| +1,9 % | −2,1 % | **−50,1 %** | **−59,1 %** |

L'accord à Palerme n'est pas exempt de compensations : pointe de froid à
+22 %.

### 4.3 Enquête sur Vienne et Helsinki : écart NON RÉSOLU

| Piste | Constat |
|---|---|
| fichiers météo incohérents | non : colonnes de rayonnement accordées à 1 W/m² |
| horodatage | non : Vienne et Helsinki sont déjà au bon décalage |
| modèle de ciel | non : isotrope, Hay-Davies et Perez diffèrent de 2 à 8 % en façade ; Perez ramène l'écart de −50 à −48 % (Vienne) et de −59 à −55 % (Helsinki) |
| rayonnement vers le ciel | non : sans lui, −42 % et −53 % |
| consigne de froid | à 22 °C au lieu de 26, il reste −16 % et −19 % |
| **rayonnement diffus × 1,6** | ramène besoin de froid, pointe de froid et chauffage ensemble à moins de 8 % à Vienne et à Helsinki ; dégrade fortement Palerme et Venise |

Le facteur sur le diffus est un **diagnostic**, jamais appliqué au modèle. Il
revient à ajouter 36 à 42 % de rayonnement sur les façades.

**Contrôle indépendant (PVGIS, moyennes satellitaires pluriannuelles)** :
rapport façade / horizontale du 15/05 au 15/09.

| Ville, façade | `SolarSystem` / PVGIS | avec diffus × 1,6 / PVGIS |
|---|---|---|
| Vienne sud | −2,8 % | +33,6 % |
| Vienne ouest | −5,2 % | +32,7 % |
| Helsinki sud | −4,8 % | +29,3 % |
| Helsinki ouest | −12,7 % | +23,6 % |

(Palerme et Venise : −0,6 à −0,8 % au sud, −9 à −12 % à l'ouest.)

**Conclusion prudente** : le niveau de soleil nécessaire pour retrouver TRNSYS
dans ces deux villes n'est pas soutenu par PVGIS. L'hypothèse la plus plausible
est un traitement du rayonnement des fichiers IWEC différent dans la référence ;
**elle n'est pas démontrée**. Pour trancher : les gains solaires horaires de
TRNSYS, ou le même cas dans un autre simulateur détaillé (script préparé
localement pour EnergyPlus, **non exécuté**).

### 4.4 Hypothèses

Absentes de l'article et fixées avant le premier calcul : consignes 20 et
26 °C, albédo 0,2, échange radiatif intérieur 5 W/m²K, 9 % du solaire vers
l'air, apports 50 % radiatifs, angle `pvlib physical`. Aucune n'a été ajustée.
L'albédo agit fortement sur le froid (albédo nul : environ −53 %, mesuré avant
la correction d'horodatage).

**Choix pris après le premier calcul** : les pointes excluent les 24 premières
heures de chaque saison (relance de la consigne idéale ; les valeurs brutes
restent calculées).

---

## 4 bis. Le module solaire et le photovoltaïque

| Contrôle | Résultat |
|---|---|
| rayonnement incident BESTEST, 4 façades | dans l'étendue des 8 logiciels |
| horizontale BESTEST | environ 1 % au-dessus |
| BESTEST avec ciel de Perez (option) | 16 / 16 dans l'intervalle |
| plan à 35° sud, 4 sites, contre PVGIS : irradiation | −4,2 à −0,2 % |
| idem : énergie en **courant continu** | −3,9 à −0,1 % |
| idem : énergie après onduleur | −11,9 à −7,2 % (PVGIS calculé sans pertes système) |

À Paris, la perte continu vers alternatif de 8,3 % vient presque entièrement de
la conversion (7,9 %) : le couple module/onduleur **par défaut** donne un ratio
DC/AC de 0,64 (une seule chaîne de 11 modules), l'onduleur travaille donc à
faible charge. Choisir l'onduleur adapté à l'installation.

PVGIS est un autre **modèle**, alimenté par satellite : ce n'est pas une
validation contre une production mesurée.

---

## 5. Sources non reproduites

| Source | Raison |
|---|---|
| Kuniyoshi et al., 2018 | couches des parois non publiées, résultats surtout en figures |
| Ballarini et al., 2020 | surfaces vitrées par orientation et météo non publiées |
| Michalak, 2014 | modèle donné par ses R et C ; résultats en figures, données solaires absentes |
| Lauster et al., 2014 | cas VDI 6007 dont les valeurs sont dans le guide, non détenu |

---

## 6. Utilisation

```python
from Building.BuildingRC import BuildingRC, Fenetre
from Building.enveloppe import ParoiOrientee, MasseInterne
from HeatTransfer.CompositeWall import Object as CompositeWall
```

Montages complets et exécutables : `test/Building/validation_bestest.py` et
`test/Building/validation_vivian2017.py`. Chacun s'exécute seul et imprime son
bilan. Les tests sont dans `test_buildingrc_litterature.py` ; ceux qui
demandent la météo sont ignorés sans les fichiers (`ESM_METEO_EPW` ou
`bibliographie/meteo`, non versionnés).

## 7. Reste à faire

1. Froid à Vienne et Helsinki : voir § 4.3.
2. Masques géométriques (610, 630, 910, 930), consigne horaire (640, 940),
   ventilation variable (650, 950).
3. Étendre `besoin_chauffage` et `pas_de_temps` à l'enveloppe orientée.
4. Nœud PyqtSimulator 995 et scène d'exemple.
5. VDI 6007-1 et ASHRAE 140 en vigueur (les intervalles ci-dessus sont ceux du
   rapport BESTEST de 1995, non ceux de la norme actuelle).
