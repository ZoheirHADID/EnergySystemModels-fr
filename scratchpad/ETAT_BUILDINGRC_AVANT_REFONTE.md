# Empreinte de Building.BuildingRC — état « avant refonte »

Relevée le **2026-11-29**, pour servir de point de comparaison quand la refonte
sera terminée. Objectif : au retour, savoir **ce qui a bougé**, sans relire
42 Ko de code à la main.

## Empreinte de l'API publique

| Élément | Présent |
|---|---|
| `BuildingRC` (dataclass, 12 champs) | oui |
| `ParoiMassive` (7 champs) | oui |
| `Sol` (3 champs) | oui |
| `Object` (API historique par attributs) | oui |
| `ZoneThermique` (alias de `BuildingRC`) | oui |
| `CP_AIR`, `RHO_AIR`, `THERMOSTAT` | oui |
| `masse_volumique_air(t_C)` | oui |

Méthodes de `BuildingRC` : `besoin_chauffage`, `initialiser`, `pas_de_temps`,
`pertes`, `temperature_soufflage_thermostat`, `constantes_de_temps_s`,
`conductance_enveloppe_legere_W_K`, `conductance_air_W_K`, `energie_stockee_J`.

## Valeurs de référence (testées le 2026-11-29)

```
Ex1 UA seul, 300 m3, -5 degC, UA 45, consigne 20   -> 1125.0 W
Ex2 paroi beton, 200 m2, e 0.2, l 1.7, rho 2300, cp 880
    -> besoin 17390.26464023807 W ; C_paroi 80960000.0 J/K
Ex3 Object, T_ext -2, debit 500, T_int 18, 60 x 60 s
    -> 18.18538828587805 -162763.9071177696 -171.27880431530977
```

Les trois anciens chemins d'import sont des **alias** vérifiés :
`AHU.Building.BuildingRC`, `ThermodynamicCycles.Building.volume` (VolumeBatiment),
`Building.zone` (ZoneThermique). Ce sont tous le même objet, pas des copies.

## Ce qu'il faudra revérifier après la refonte

1. Les trois chemins d'alias existent-ils encore ? (sinon, la page
   `buildingrc.rst` ment)
2. Les 12 champs de la dataclass ont-ils gardé leurs noms ?
3. `ParoiMassive` accepte-t-il toujours aucun matériau par défaut ?
4. Les valeurs Ex1 / Ex2 / Ex3 sont-elles inchangées au bit près ? **Si une
   diffère, c'est soit un bug, soit un changement de physique à documenter.**
5. Le défaut de soufflage reste-t-il `THERMOSTAT` ?
6. `masse_volumique_variable` reste-t-il `True` par défaut ?
7. La fusion avec `VolumeBatiment` tient-elle toujours (même moteur) ?
8. De nouveaux avertissements / sources (`cite(...)`) sont-ils apparus ?

## Pages à repasser

- `docs/source/003-batiment/buildingrc.rst` — la page principale
- `docs/source/003-batiment/index.rst` — le tableau des deux entrées
- `docs/source/003-batiment/volume_batiment.rst` — la façade
- `docs/source/usage/section-5-usages-finaux.rst` — import + table des modèles
- `docs/source/003-ahu_modules/composants_cta.rst` — la note de renvoi

## Script de vérification automatique

`scratchpad/empreinte_buildingrc.py` rejoue les valeurs de référence ci-dessus
et compare à celles attendues. Il affichera `OK` / `ECART` par ligne — c'est le
premier geste à faire au retour, avant toute édition.
