# Plan d'action : rapprocher BuildingRC d'une simulation thermique dynamique

**Date** : 2026-11-29. **Référence de validation : EnergyPlus 26.2.0**, dans un
conteneur Docker réservé aux tests (`test/Building/energyplus/`). Document
compagnon de `VALIDATION_BUILDINGRC.md`.

## 1. Point de départ mesuré

Pièce de Vivian et al. (2017) : une façade, 2 orientations, 4 enveloppes,
4 climats, soit 32 cas. Mêmes parois, consignes et fichiers météo des deux
côtés. Les valeurs inférieures à 200 W ou kWh dans l'article sont écartées des
écarts relatifs.

| Grandeur, écart absolu médian | BuildingRC / EnergyPlus | EnergyPlus / TRNSYS publié |
|---|---|---|
| besoin de chauffage | **4,5 %** | 9,2 % |
| pointe de chauffage | **5,3 %** | 7,6 % |
| besoin de froid | **13,3 %** | 36,7 % |
| pointe de froid | **22,1 %** | 22,6 % |

| Besoin de froid, écart médian signé | Palerme | Venise | Vienne | Helsinki |
|---|---|---|---|---|
| BuildingRC / EnergyPlus | +14,4 % | +15,6 % | +12,0 % | +13,4 % |
| EnergyPlus / TRNSYS publié | −9,7 % | −15,3 % | −54,3 % | −59,7 % |

**Arbitrage Vienne et Helsinki** : EnergyPlus s'écarte fortement des valeurs
TRNSYS publiées et reste proche de BuildingRC. Cela confirme le contrôle par
ratios. Ce sont les **valeurs publiées** qui sont en cause ; rien n'est démontré
contre le logiciel TRNSYS, et la cause reste inconnue.

**Portée de la référence** : EnergyPlus apporte un moteur indépendant (soleil,
ciel, vitrage, conduction, échanges intérieurs). Le montage, lui, a été écrit
pour cette comparaison et partage les hypothèses absentes de l'article
(consignes, albédo, absorptance intérieure). La température intérieure moyenne
en saison de froid concorde à 0,03 K près, médiane par enveloppe.

**Critères fixés avant le premier calcul EnergyPlus** (rayonnement en façade à
5 %, écarts médians à 15 %) : 20 tests passent, **3 ne sont pas tenus** et
restent marqués `xfail` : rayonnement à Palerme (−5,7 %), pointe de froid
(22 %), besoin de froid à Venise (+15,6 %).

## 2. Diagnostic

### 2.1 Soleil sur les façades (comparaison heure par heure)

- Avec la position solaire **30 min** après l'horodatage de `pvlib`, le
  rayonnement **direct** de `SolarSystem` suit celui d'EnergyPlus à moins de
  1 % sur les quatre villes, au sud et à l'ouest.
- Avec **0 min** (défaut de la librairie), le total d'été à l'ouest est
  inférieur de 10 à 18 %.
- Avec **60 min** (choix que j'avais fait pour Palerme et Venise d'après la
  fermeture des colonnes du fichier), le direct à l'ouest est supérieur de
  19 %. Au regard de la référence retenue, **ce choix est à abandonner**.
- Le **diffus** Hay-Davies reste inférieur de 3 à 14 % à celui d'EnergyPlus au
  décalage de 30 min. Avec le ciel de Perez et 30 min, le rayonnement total en
  façade concorde à **0,4 %** au pire.

### 2.2 À soleil égal, BuildingRC refroidit trop

Essais **exploratoires, faits après lecture des résultats EnergyPlus**. Ils
orientent le travail ; ils ne valident rien.

| Essai | Soleil, pire écart | Besoin de froid | Pointe de froid |
|---|---|---|---|
| état actuel | −5,7 % | +13,3 % | +22,1 % |
| A : 30 min | −7,5 % | +11,6 % | +17,2 % |
| B : A + Perez | **−0,4 %** | +17,6 % | +24,3 % |
| C : A + aucun solaire direct dans l'air | −7,5 % | +5,0 % | +6,5 % |
| D : B + aucun solaire direct dans l'air | **−0,4 %** | **+15,1 %** | **+14,9 %** |

⚠️ **C est trompeur** : ses bons chiffres viennent en partie de 7,5 % de soleil
en moins. **D est la comparaison honnête** : il reste environ +15 %, à
attribuer au modèle de bâtiment. Chauffage en D : 4,1 % (besoin) et 5,3 %
(pointe).

### 2.3 Sensibilité, une hypothèse à la fois (état actuel)

| Hypothèse | Effet sur l'écart de froid (besoin / pointe) |
|---|---|
| part du solaire envoyée directement dans l'air : 0 / 9 (actuel) / 30 / 100 % | 12 / 13 / 20 / 37 % et 10 / **22** / 53 / 149 % |
| sans échange radiatif intérieur | 24 % / 36 % : à conserver |
| sans modificateur d'angle | 28 % / 29 % : à conserver |
| sans ciel froid | 25 % / 25 % : à conserver |
| discrétisation 3R2C au lieu des couches | presque aucun effet sur ces cas |

Avec la part dans l'air, la pointe de froid est la grandeur la plus sensible.

### 2.4 Gain par le vitrage : piste restante, non démontrée

Saison de froid, rapporté à `g × surface × rayonnement incident` :

| Vitrage | BuildingRC, gain injecté | EnergyPlus, **transmis** seul | EnergyPlus, absorbé dans le verre (rapporté au rayonnement) |
|---|---|---|---|
| simple (H1, L1) | 0,944 | 0,860 | 0,161 |
| double (H2, L2) | 0,944 | 0,782 | 0,178 |

BuildingRC injecte tout le facteur solaire comme du rayonnement transmis.
EnergyPlus en sépare une partie absorbée par le verre, dont seule une fraction
revient dans la pièce. **Je n'ai pas mesuré cette fraction** : je ne peux donc
pas encore dire quelle part des +15 % vient de là.

## 3. Plan d'action

Règles communes : une modification à la fois ; nouveauté **en option** avec
sorties existantes identiques au bit près ; classes existantes réutilisées
(`SolarSystem`, `Fenetre`, `CompositeWall`, `ReseauRC`) ; toute valeur physique
citée ; BESTEST reste à 16 / 16 ; suite complète avant commit.

### Lot 0 : réserver un jeu de contrôle (à faire en premier)

Modéliser dans EnergyPlus l'**appartement** de Vivian : 64 cas, avec
ventilation, apports internes et deux façades. Générer ses résultats et **ne
pas les utiliser pour développer**. Les corrections se mettent au point sur la
pièce, puis se jugent sur l'appartement. Sans cela, on règle le modèle sur ses
propres cas de test.

*Fait quand* : 64 cas sans erreur grave, résultats figés, écart initial noté.

### Lot 1 : même soleil qu'EnergyPlus

- `BuildingRC.calculer_ensoleillement` : pour une météo EPW lue par `pvlib`,
  position solaire à +30 min et ciel de Perez, de manière explicite.
- Ajouter une comparaison horaire par façade, avec nord, est et horizontale.
- Revoir `validation_vivian2017.decalage_min`.
- Choix à acter : le défaut de la librairie est 0 min. Je propose de ne pas
  changer `SolarSystem` (non-régression PV) et de rendre le décalage et le ciel
  **obligatoires** pour `BuildingRC`.

*Fait quand* : rayonnement saisonnier à 2 % par façade sur les quatre villes ;
BESTEST 16 / 16. *Attention* : ce lot seul **augmente** l'écart de froid
(essai B). C'est attendu : il retire une compensation.

### Lot 2 : vitrage

- Dans `Fenetre`, séparer le **rayonnement transmis** (vers les surfaces) de
  l'**absorption dans le verre** (vers le nœud vitre existant).
- Source à citer pour le découpage du facteur solaire et pour l'effet de
  l'angle : documentation technique d'EnergyPlus sur le vitrage simplifié, ou
  ISO 15099. **À me fournir ou à valider avant de coder.**
- Contrôle direct : gain transmis et absorbé, heure par heure, contre
  EnergyPlus.

*Fait quand* : transmis saisonnier à 5 % d'EnergyPlus. Le gain sur le besoin de
froid est à mesurer.

### Lot 3 : distribution intérieure du solaire

- Rendre la répartition par surface physique : aucune part imposée dans l'air
  par défaut pour le rayonnement transmis ; faisceau direct surtout vers le
  plancher (`part_solaire` existe déjà).
- Contrôle : flux solaire absorbé par face intérieure contre EnergyPlus.
- Effet exploratoire de la seule part dans l'air, à soleil égal (B vers D) :
  pointe de froid de 24 à 15 %, besoin de 18 à 15 %.
- Le cas BESTEST impose ses propres fractions : il ne doit pas changer.

*Fait quand* : flux par face cohérents et gain confirmé sur l'appartement.

### Lot 4 : échanges aux surfaces

Seulement si l'écart dépasse encore la cible : comparer les températures de
surface heure par heure, puis traiter dans cet ordre l'échange radiatif
intérieur (coefficient fixe de 5 W/m²K aujourd'hui), l'échange extérieur
(linéarisé) et la convection dépendant du vent.

### Lot 5 : juger sur les séries horaires

Un besoin annuel juste peut cacher des erreurs qui se compensent. Ajouter aux
tests : erreur quadratique horaire et biais sur la puissance et la température,
semaine de pointe, et **évolution libre** (sans chauffage ni froid), qui isole
la dynamique du bâtiment.

### Lot 6 : fonctions d'une STD encore absentes

| Ordre | Fonction | Cas de validation |
|---|---|---|
| 1 | masques géométriques et débords | BESTEST 610, 630, 910, 930 + EnergyPlus |
| 2 | consignes horaires, réduit de nuit | BESTEST 640, 940 |
| 3 | ventilation variable, surventilation nocturne | BESTEST 650, 950 |
| 4 | température opérative et confort d'été | EnergyPlus, évolution libre |
| 5 | `besoin_chauffage` et `pas_de_temps` pour l'enveloppe orientée | cohérence interne |
| 6 | multizone | EnergyPlus à deux zones |
| 7 | humidité et besoins latents | à cadrer |
| 8 | nœud PyqtSimulator 995, scène et documentation | scène rouverte, exemple exécuté |

## 4. Cibles proposées

À acter **avant** de modifier le modèle, et à juger sur le jeu réservé du lot 0.
Ce sont des objectifs du projet, pas un seuil normatif.

| Grandeur | Cible (écart absolu médian à EnergyPlus) | Pièce, aujourd'hui |
|---|---|---|
| rayonnement saisonnier par façade (pire cas) | ≤ 2 % | 5,7 % |
| besoin et pointe de chauffage | ≤ 5 % | 4,5 et 5,3 % |
| besoin de froid | ≤ 10 % | 13,3 % |
| pointe de froid | ≤ 10 % | 22,1 % |
| besoin de froid par ville (écart signé) | ± 10 % | +12 à +16 % |
| BESTEST | 16 / 16 | 16 / 16 |

Les cibles se tiennent **avec le soleil du lot 1** : un résultat obtenu avec
moins de soleil ne compte pas. Une cible manquée se documente ; elle ne se
déplace pas.

## 5. Ordre et jalons

1. Lot 0 : jeu réservé.
2. Lot 1 : soleil.
3. Lot 3 puis lot 2 : la distribution est prête à coder ; le vitrage attend sa
   source.
4. Point de décision sur le jeu réservé : cibles tenues, passer au lot 6 ;
   sinon, lots 4 et 5.

## 6. État au 2026-11-30

Code : `EnergySystemModels`, commit `7593a69e`. Mesures, limites et usage :
`AVANT_PROJET_BUILDINGRC.md`. Les sections 1 à 5 restent telles qu'écrites
avant les corrections.

| Lot | État |
|---|---|
| 0, jeu réservé | fait : appartement, 64 cas. Réserve : ses résultats agrégés ont été consultés avant les corrections. Second jeu de contrôle : dernier étage avec toiture, 32 cas |
| 1, soleil | fait : +30 min et Perez, à déclarer ; rayonnement à 1,4 % au pire sur cinq orientations (dernier étage) |
| 2, vitrage | codé d'après l'Engineering Reference EnergyPlus 26.2, § 7.7.4. Le contrôle horaire du gain transmis et absorbé n'est pas établi ici |
| 3, distribution intérieure | codé, § 5.4.8 et 5.4.9 de la même référence. La comparaison du flux face par face n'est pas établie ici |
| 4, échanges aux surfaces | non fait. La convection extérieure par défaut d'EnergyPlus est la limite principale (besoin de froid à −29 % en médiane) |
| 5, séries horaires | partiel : dernier étage, puissance horaire et évolution libre d'été |
| 6, fonctions de STD | nœud 995 : mode avant-projet fait, sans scène d'exemple ni page Sphinx ; le reste n'est pas fait |

**Cibles** : tenues en écart médian sur les deux jeux de contrôle, à hypothèses
identiques. Sur la pièce, le chauffage est à 5,7 % pour une cible de 5 %.
BESTEST : 16 / 16.
