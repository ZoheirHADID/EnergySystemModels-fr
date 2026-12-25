.. _scene_rankine_a_resurchauffe_gicquel_2021_fig_8_8:

Rankine a resurchauffe (Gicquel 2021 fig. 8.8)
==============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_rankine_a_resurchauffe_gicquel_2021_fig_8_8.svg
   :alt: Scène Rankine a resurchauffe (Gicquel 2021 fig. 8.8)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 8.8, p. 198 (modèle Thermoptim) : cycle de Rankine à resurchauffe, 165 bar et 560 °C, resurchauffe à 10 bar et 560 °C, condenseur à 0,023 bar, 1 kg/s. Publié : 1 720 kW utiles pour 4 116 kW reçus, rendement 0,4179, titre 0,9759 en fin de détente. Rendements isentropiques des turbines (0,84 et 0,876) déduits des enthalpies du schéma.

**Nœuds employés** (17 nœuds, 22 liaisons) : Capteur ×7, Heater_Cooler ×2, Turbine ×2, Bouclage (recyclage), Pompe, Evaporateur, Condenseur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Rankine a resurchauffe (Gicquel 2021 fig. 8.8)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Condensats
     - Bouclage (recyclage)
     - Résidu relatif (-) = 4.18e-08 ; Itérations = 1 ; Statut = convergé
   * - Pompe alimentaire
     - Pompe
     - Débit de fonctionnement (m³/h) = 3.606 ; Puissance à l'arbre (kW) = 16.466 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Économiseur et évaporateur
     - Evaporateur
     - Q_evap (kW) = 2465.380 ; Tevap(°C) = 349.85
   * - Surchauffeur
     - Heater_Cooler
     - Qth(kW) = 897.425 ; Temp. sortie (°C) = 560.00 ; Débit (kg/h) = 3600.000
   * - Turbine HP
     - Turbine
     - Q_turb(kW) = 608.713 ; Temp. isentrop. (°C) = 179.88
   * - Resurchauffeur
     - Heater_Cooler
     - Qth(kW) = 756.779 ; Temp. sortie (°C) = 560.00 ; Débit (kg/h) = 3600.000
   * - Turbine BP
     - Turbine
     - Q_turb(kW) = 1131.177 ; Temp. isentrop. (°C) = 19.73
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 2396.160 ; Tcond(°C) = 19.73
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 8.8, p. 198 (modèle Thermoptim) : cycle de ; Rankine à resurchauffe, 165 bar et 560 °C, ; resurchauffe à 10 bar et 560 °C, ; condenseur à 0,023 bar, 1 kg/s. Publié : 1 ; 720 kW utiles pour 4 116 kW reçus, ; rendement 0,4179, titre 0,9759 en fin de ; détente. Rendements isentropiques des ; turbines (0,84 et 0,876) déduits des ; enthalpies du schéma.
   * - Sortie : Pompe alimentaire
     - Capteur
     - 20.0 °C ; 165.00 bar
   * - Sortie : Économiseur et évaporateur
     - Capteur
     - 349.9 °C ; 165.00 bar
   * - Sortie : Surchauffeur
     - Capteur
     - 560.0 °C ; 165.00 bar
   * - Sortie : Turbine HP
     - Capteur
     - 210.5 °C ; 10.00 bar
   * - Sortie : Resurchauffeur
     - Capteur
     - 560.0 °C ; 10.00 bar
   * - …
     - 
     - 3 autres nœuds non reproduits

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_moteurs.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Pompe alimentaire
     - Enthalpie (kJ/kg)
     - 99,30
     - 99,24
   * - Économiseur et évaporateur
     - Enthalpie (kJ/kg)
     - 2 569
     - 2 565
   * - Économiseur et évaporateur
     - Température (°C)
     - 349,8
     - 349,9
   * - Surchauffeur
     - Enthalpie (kJ/kg)
     - 3 460
     - 3 462
   * - Turbine HP
     - Température (°C)
     - 211,0
     - 210,5
   * - Turbine HP
     - Enthalpie (kJ/kg)
     - 2 853
     - 2 853
   * - Resurchauffeur
     - Enthalpie (kJ/kg)
     - 3 609
     - 3 610
   * - Turbine BP
     - Enthalpie (kJ/kg)
     - 2 479
     - 2 479
   * - Turbine BP
     - Titre
     - 0,9759
     - 0,9764
   * - Condenseur
     - Enthalpie (kJ/kg)
     - 82,84
     - 82,77
   * - Puissance utile
     - Bilan de la scène
     - 1 720
     - 1 723
   * - Puissance reçue
     - Bilan de la scène
     - 4 116
     - 4 120
   * - Rendement
     - Bilan de la scène
     - 0,4179
     - 0,4183

**13 grandeurs sur 13** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
