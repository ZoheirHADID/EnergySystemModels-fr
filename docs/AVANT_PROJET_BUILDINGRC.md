# BuildingRC en avant-projet : usage, précision mesurée, limites

**Date** : 2026-11-30. **Référence** : EnergyPlus 26.2.0 (conteneur Docker
réservé aux tests).

> **Tests** : les 7 611 tests ont été exécutés, en lots successifs (un
> processus par dossier de `test/`) faute de mémoire : 7 549 réussis, 61
> ignorés, 1 échec sans rapport (`test_les_pdf_sous_copyright_restent_une_decision_de_publication`,
> 0 PDF suivi à la racine au lieu de 5). Les 273 tests de `test/Building`,
> EnergyPlus compris, passent sans aucun test ignoré.

## 1. Ce qui a changé (en option, anciens résultats inchangés au bit près)

| Lot | Changement | Source |
|---|---|---|
| 1 | soleil à +30 min et ciel de Perez, **à déclarer** dans `calculer_ensoleillement` | comparaison horaire avec EnergyPlus |
| 2 | `Building.vitrage` : transmission directe et courbe angulaire à partir de U et g ; `Fenetre.transmission_solaire` | Engineering Reference 26.2, § 7.7.4 |
| 3 | `absorptance_solaire_interieure` : direct au plancher, rien directement dans l'air, retour par les vitrages | même référence, § 5.4.8 et 5.4.9 |

Seul changement non optionnel : `calculer_ensoleillement` n'a plus de défaut
pour la position solaire ni pour le modèle de ciel (fonction ajoutée le même
jour). Non-régression vérifiée au bit près sur 106 sorties après les lots 2 et
3, options désactivées.

## 2. Précision mesurée

Écart absolu **médian** à EnergyPlus. La pièce a servi à la mise au point ; les
deux jeux de contrôle, non.

| Grandeur | Pièce (32 cas, mise au point) | Appartement (64 cas, contrôle) | Dernier étage (32 cas, contrôle) | Cible |
|---|---|---|---|---|
| besoin de chauffage | 5,7 % | 4,0 % | 1,4 % | 5 % |
| pointe de chauffage | 5,7 % | 3,4 % | 1,3 % | 5 % |
| besoin de froid | 5,3 % | 4,8 % | 2,2 % | 10 % |
| pointe de froid | 1,5 % | 1,0 % | 0,5 % | 10 % |

* Les cibles, écrites au plan avant les corrections, sont tenues sur les deux
  jeux de contrôle. Sur la pièce, le chauffage dépasse 5 % (il était à 4,5 et
  5,3 % avant) ; les critères initiaux à 15 % y sont tous tenus.
* Réserve sur l'appartement : ses résultats agrégés avaient été consultés avant
  les corrections, et l'ancien montage y tenait déjà les quatre cibles (4,3 ;
  3,7 ; 5,0 ; 9,8 %), vraisemblablement par compensation d'erreurs.
* Dernier étage : écarts maximaux de 3,8 % (besoin de chauffage), 6,7 %
  (pointe de chauffage), 5,4 % (besoin de froid), 3,1 % (pointe de froid) ;
  rayonnement à 1,4 % au pire sur cinq orientations ; erreur quadratique de la
  température d'été sans chauffage ni froid : 0,16 K en médiane.
* Appartement, pire cas : 21,7 % (besoin de chauffage), 19,4 % (besoin de
  froid), 5,5 % (pointe de froid).
* BESTEST avec la nouvelle physique : 16 / 16 besoins et pointes dans
  l'intervalle des huit programmes ; sensibilités 11 / 12 ; évolution libre
  4 / 6 (comme le montage précédent).

**Portée** : ces chiffres valent à **hypothèses identiques** (coefficients
d'échange constants, vitrage « U et g », absorptance intérieure). Le vitrage et
la répartition du soleil reprennent les équations d'EnergyPlus : l'accord sur
ces deux points est attendu. Aucune comparaison à des mesures.

## 3. Limite principale : la convection extérieure

Contre un EnergyPlus laissant ses algorithmes de convection **par défaut**
(dernier étage, 32 cas), BuildingRC à 20 W/m²K :

| | Écart absolu médian | Écart signé médian | Maximum |
|---|---|---|---|
| besoin de chauffage | 10,4 % | +10,4 % | 45 % |
| pointe de chauffage | 6,5 % | +6,5 % | 19 % |
| **besoin de froid** | **28,8 %** | **−28,8 %** | 82 % |
| pointe de froid | 7,9 % | −7,9 % | 32 % |
| température d'été libre (erreur quadratique) | 2,0 K | | 3,0 K |

* La convection **intérieure** par défaut joue peu (écarts médians sous 5 %).
* La convection **extérieure** explique l'essentiel : EnergyPlus la fait
  dépendre du vent (hors pluie, moyennes de 3 à 7 W/m²K) et la porte à
  **1 000 W/m²K quand le fichier météo signale de la pluie**, avec la paroi à la
  température humide (Engineering Reference, p. 98) : environ 600 heures à
  Vienne et Helsinki, aucune à Palerme.
* Un second calcul BuildingRC à 5 W/m²K donne, contre ce même EnergyPlus,
  −4,1 % sur le besoin de froid et +1,1 % sur sa pointe (médianes signées),
  mais +14,2 % sur le besoin de chauffage.
* **Encadrement 20 / 5 W/m²K** : pointe de froid à moins de 10 % de
  l'intervalle dans 100 % des cas, besoin de froid 75 %, pointe de chauffage
  74 %, besoin de chauffage 52 %. Ce n'est **pas** un intervalle de confiance.

## 4. Autres limites

Une zone ; bilan sensible ; pas de masque, de débord ni de protection solaire ;
consignes et ventilation constantes ; température d'air (pas opérative) ;
vitrages des zones interpolées de la figure 7.18 refusés ; plancher sur sol
(température imposée) non comparé à EnergyPlus (seulement présent dans
BESTEST).

## 5. Utilisation

Exemple exécuté (Vienne, EPW IWEC) :

```python
from Building import avant_projet as AP

mur = ('15|0.9|1800|910 ; 120|0.04|30|1300 ; '
       '200|0.56|1300|1050 ; 15|0.7|1700|1010')
batiment = AP.Batiment(
    volume_m3=280.8,
    murs_m2={'N': 22.0, 'S': 17.6}, fenetres_m2={'N': 5.0, 'S': 9.4},
    couches_mur=mur, u_fenetre_W_m2K=2.83, g_fenetre=0.755,
    fraction_cadre=0.15,
    toiture_m2=93.6, couches_toiture=mur,
    plancher_m2=93.6, type_plancher='sur_local',
    couches_plancher='20|0.7|1700|1010 ; 220|0.74|1800|920 ; '
                     '40|0.047|75|840 ; 60|1.4|2200|1050 ; '
                     '15|1.2|2300|1000',
    t_sous_plancher_C=None,
    cloisons_m2=95.0,
    couches_cloisons='15|0.7|1700|1010 ; 80|0.36|1200|840 ; 15|0.7|1700|1010',
    mitoyens_m2=62.4,
    couches_mitoyens='15|0.7|1700|1010 ; 80|0.36|1200|840 ; 15|0.7|1700|1010',
    absorptance_ext=0.6, emissivite_ext=0.9, h_conv_ext_W_m2K=20.0,
    h_conv_int_mur_W_m2K=2.7, h_conv_int_horizontal_W_m2K=1.7,
    h_rad_int_W_m2K=5.0, absorptance_solaire_int=0.6, albedo_sol=0.2,
    debit_renouv_m3h=140.4, apports_internes_W=359.0,
    fraction_radiative_apports=0.5,
    t_consigne_chaud_C=20.0, t_consigne_froid_C=26.0)
donnees, site = AP.lire_meteo_epw('AUT_Vienna.Schwechat.110360_IWEC.epw')
reference, bornes = AP.simuler_encadrement(batiment, donnees, site, 5.0)
```

Résultats (thermostats actifs toute l'année) :

| | Référence (20 W/m²K) | Encadrement 20 / 5 |
|---|---|---|
| besoin de chauffage | 5 936 kWh | 5 936 à 6 186 kWh |
| besoin de froid | 871 kWh | 871 à 1 022 kWh |
| puissance max de chauffage | 3 276 W | 3 276 à 3 336 W |
| puissance max de froid | 2 099 W | 2 099 à 2 157 W |

Compositions : `épaisseur_mm|λ|ρ|cp ; …`, de l'extérieur vers l'intérieur ;
`ρ = 0` pour une couche sans masse.

**Interface graphique** : nœud « Volume de bâtiment » (995), mode « Avant-projet
orienté (météo EPW) ».

## 6. Tests

| Fichier | Contenu |
|---|---|
| `test/Building/test_buildingrc_avant_projet.py` | équations du vitrage, conservation de l'énergie solaire, jeux de contrôle |
| `test/Building/test_buildingrc_avant_projet_module.py` | le module redonne le montage jugé contre EnergyPlus |
| `test/Building/test_vivian2017_energyplus.py` | critères initiaux sur la pièce |
| `test/PyqtSimulator/test_volume_avant_projet.py` | nœud 995, dont réouverture d'une scène |

Dans le test du dernier étage, les bornes horaires (5 % de la pointe) et de
température libre (0,5 K) sont des bornes de non-régression posées **après**
mesure, non des cibles.
