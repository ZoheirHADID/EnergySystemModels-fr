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

### 4.1 Écart absolu médian à TRNSYS

| Bâtiment, grandeur | BuildingRC | 5R1C article | 7R2C article |
|---|---|---|---|
| pièce, besoin chauffage | 7,0 % | 8,1 % | 6,4 % |
| appartement, besoin chauffage | 4,4 % | 4,6 % | 4,1 % |
| pièce, pointe chauffage | 4,4 % | 6,3 % | 4,1 % |
| appartement, pointe chauffage | 5,2 % | 4,2 % | 2,0 % |
| pièce, pointe froid | 15,7 % | 20,0 % | 5,8 % |
| appartement, pointe froid | 16,0 % | 13,2 % | 2,2 % |
| pièce, besoin froid | **32,3 %** | 4,0 % | 3,5 % |
| appartement, besoin froid | **28,3 %** | 3,8 % | 1,5 % |

**La comparaison avec les colonnes 5R1C et 7R2C n'est pas à armes égales** :
les auteurs injectent dans ces deux modèles les gains solaires calculés par
TRNSYS ; `BuildingRC` calcule les siens.

### 4.2 Besoin de froid par ville (écart médian signé)

| Palerme | Venise | Vienne | Helsinki |
|---|---|---|---|
| −2,4 % | −5,2 % | **−50,1 %** | **−59,1 %** |

**Écart non résolu.** Un fait le contraint : pour la pièce H2 ouest à Vienne,
TRNSYS annonce 1 548 kWh de froid, plus que le solaire transmis par notre
calcul sur la même saison (environ 1 420 kWh), sans apport interne ni
ventilation. L'article ne publie pas ses gains solaires. Le même module solaire
est dans l'étendue des huit logiciels BESTEST (§ 2.4), sur un autre climat :
cela ne démontre pas l'origine de l'écart.

### 4.3 Hypothèses

Absentes de l'article et fixées avant le premier calcul : consignes 20 et
26 °C, albédo 0,2, échange radiatif intérieur 5 W/m²K, 9 % du solaire vers
l'air, apports 50 % radiatifs, angle `pvlib physical`. Aucune n'a été ajustée.
L'albédo agit fortement sur le froid (albédo nul : −53 %). La densité imprimée
de la fibre de bois du mur L2 contredit la masse surfacique annoncée ; son effet
est négligeable ici.

**Choix pris après le premier calcul** : les pointes excluent les 24 premières
heures de chaque saison. Les pointes brutes tombaient au premier pas, quand la
consigne idéale rattrape en une heure la dérive de l'intersaison (appartement à
Helsinki : +48 % brut, +1,5 % hors relance en chauffage).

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

1. Gains solaires horaires de TRNSYS (auprès des auteurs de Vivian) ou
   reconstitution du cas sous TRNSYS ou EnergyPlus, pour le froid à Vienne et
   Helsinki.
2. Masques géométriques (610, 630, 910, 930), consigne horaire (640, 940),
   ventilation variable (650, 950).
3. Étendre `besoin_chauffage` et `pas_de_temps` à l'enveloppe orientée.
4. Nœud PyqtSimulator 995 et scène d'exemple.
5. VDI 6007-1 et ASHRAE 140 en vigueur (les intervalles ci-dessus sont ceux du
   rapport BESTEST de 1995, non ceux de la norme actuelle).
