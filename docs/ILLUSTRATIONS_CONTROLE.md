# Contrôle de boucle : chaque page qui documente une classe a une illustration

**Créé le 2026-11-30.** Demande de Zoheir : « la boucle doit vérifier que toutes
les classes du guide ont une illustration ».

## Le contrôle

`scratchpad/verifier_illustrations.py` — à lancer avant chaque itération de doc.

```bash
python scratchpad/verifier_illustrations.py            # rapport
python scratchpad/verifier_illustrations.py --strict   # échec si une page manque
```

Il fait trois choses :

1. **inventorie les classes** de `EnergySystemModels/src` par analyse AST
   (aucun import, donc aucun effet de bord) ;
2. **relève les pages** `.rst` qui citent une classe en `` ``...`` `` ;
3. **exige une directive `figure::` ou `image::`** sur chaque page.

### Ce qu'il ne compte pas, et pourquoi

Un port (`FluidPort`, `AirPort`, `HeatPort`) ou une exception (`...Error`,
`...Warning`) n'est pas un **modèle d'équipement** : exiger une figure pour eux
n'aurait pas de sens, un port se décrit par un schéma de connexion. Les pages
d'index, de navigation et de référence (`index.rst`, `api.rst`,
`nomenclature.rst`, `quickstart.rst`…) sont exclues : elles listent, elles ne
documentent pas.

## État au 2026-11-30

**23 pages sur 53** documentent une classe sans illustration.

| Page | Classe(s) |
|---|---|
| `001-heat_transfer/reseau_thermique` | `ConductionLayer`, `Convection`, `CylindricalLayer` |
| `002-thermodynamic_cycles/ballon_stratifie` | `Tank` |
| `002-thermodynamic_cycles/combustion_moteurs` | `NG_Heating_Value` |
| `002-thermodynamic_cycles/distillation` | `Deethanizer`, `PengRobinsonEOS` |
| `002-thermodynamic_cycles/exergie` | `ControlRegion`, `Environment`, `PlantExergyAnalysis` |
| `002-thermodynamic_cycles/froid_absorption` | `LiBrH2OPair`, `NH3H2OPair`, `NH3LiNO3Pair` |
| `002-thermodynamic_cycles/melangeur_flash_stockage` | `PengRobinsonEOS`, `Tank` |
| `002-thermodynamic_cycles/ng_boiler_efficiency` | `NG_Boiler_Efficiency` |
| `002-thermodynamic_cycles/ng_heating_value` | `NG_Heating_Value` |
| `002-thermodynamic_cycles/outils_diagrammes` | `COP_Analysis`, `EER_Analysis`, `Efficiency_Analysis` |
| `002-thermodynamic_cycles/raccords_fittings` | `Source` (cité en passant) |
| `003-batiment/volume_batiment` | `ConductionLayer`, `Convection`, `Resistance` |
| `005-aeraulic/ventilateur` | `FanPower` |
| `008-meteo/meteociel` | `MeteoCielAucuneDonnee` |
| `010-achat-energie/appoint_electrique_spot` | `TimeSeriesTable` |
| `010-achat-energie/contrat_electricite` | `TurpeCalculator` |
| `010-achat-energie/guide_audit_facture` | `ATR_calculation`, `Sonalgaz_Elec`, `Sonalgaz_Gaz` |
| `013-simulation-temporelle/simulation_temporelle` | `HydraulicNetwork` |
| `interface/noeuds` | `HeatingCoilNUT`, `Source`, `Tank` |
| `usage/section-1-achat-facturation` | `ATR_calculation`, `Sonalgaz_Elec` |
| `usage/section-2-donnees-production` | `SolarSystem` |
| `usage/section-3-transformation` | `Source` |
| `usage/section-5-usages-finaux` | `BuildingRC`, `ParoiMassive` |

### Priorité de traitement

Toutes ne se valent pas. Par ordre d'utilité pour le lecteur :

1. **équipements sans figure** — `FanPower` (ventilateur), `NG_Boiler_Efficiency`,
   `NG_Heating_Value`, `Tank` (ballon), `Deethanizer`, `LiBrH2OPair`… : ce sont
   des objets physiques, une figure aide vraiment ;
2. **les pages `usage/`** — elles renvoient vers des classes déjà illustrées
   ailleurs : le manque est moins grave, mais la page reste nue ;
3. **`Source` cité en passant** (`raccords_fittings`, `section-3`) — la mention
   est accessoire, une illustration n'apporterait rien.

Une itération de boucle = **une page illustrée**, avec rendu PNG relu avant
publication (règle apprise : deux débordements de texte ont été trouvés ainsi).
