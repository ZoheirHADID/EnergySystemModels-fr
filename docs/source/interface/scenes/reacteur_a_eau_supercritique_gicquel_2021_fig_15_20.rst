.. _scene_reacteur_a_eau_supercritique_gicquel_2021_fig_15_20:

Reacteur a eau supercritique (Gicquel 2021 fig. 15.20)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_reacteur_a_eau_supercritique_gicquel_2021_fig_15_20.svg
   :alt: Scène Reacteur a eau supercritique (Gicquel 2021 fig. 15.20)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 15.20, p. 414 (modèle Thermoptim) : réacteur à eau supercritique à double resurchauffe, 800 kg/s à 280 bar et 550 °C, resurchauffes à 550 °C sous 65 et 5 bar, condenseur à 0,023 bar. Publié : 1 546 MW utiles pour 3 515 MW, rendement 0,4398. Rendements isentropiques des turbines (0,804, 0,849 et 0,884) déduits du schéma, pompe isentropique.

**Nœuds employés** (19 nœuds, 24 liaisons) : Capteur ×8, Heater_Cooler ×3, Turbine ×3, Bouclage (recyclage), Pompe, Condenseur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Reacteur a eau supercritique (Gicquel 2021 fig. 15.20)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - Débit de fonctionnement (m³/h) = 2885.142 ; Puissance à l'arbre (kW) = 22298.909 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Chauffage à passage direct
     - Heater_Cooler
     - Qth(kW) = 2554527.073 ; Temp. sortie (°C) = 550.00 ; Débit (kg/h) = 2880000.000
   * - Turbine HP
     - Turbine
     - Q_turb(kW) = 248335.481 ; Temp. isentrop. (°C) = 314.64
   * - Première resurchauffe
     - Heater_Cooler
     - Qth(kW) = 434467.264 ; Temp. sortie (°C) = 550.00 ; Débit (kg/h) = 2880000.000
   * - Turbine MP
     - Turbine
     - Q_turb(kW) = 484941.465 ; Temp. isentrop. (°C) = 184.58
   * - Seconde resurchauffe
     - Heater_Cooler
     - Qth(kW) = 529912.412 ; Temp. sortie (°C) = 550.00 ; Débit (kg/h) = 2880000.000
   * - Turbine BP
     - Turbine
     - Q_turb(kW) = 839257.263 ; Temp. isentrop. (°C) = 19.73
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 1968671.446 ; Tcond(°C) = 19.73
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 15.20, p. 414 (modèle Thermoptim) : ; réacteur à eau supercritique à double ; resurchauffe, 800 kg/s à 280 bar et 550 ; °C, resurchauffes à 550 °C sous 65 et 5 ; bar, condenseur à 0,023 bar. Publié : 1 ; 546 MW utiles pour 3 515 MW, rendement ; 0,4398. Rendements isentropiques des ; turbines (0,804, 0,849 et 0,884) déduits ; du schéma, pompe isentropique.
   * - Sortie : Pompe alimentaire
     - Capteur
     - 20.2 °C ; 280.00 bar
   * - Sortie : Chauffage à passage direct
     - Capteur
     - 550.0 °C ; 280.00 bar
   * - Sortie : Turbine HP
     - Capteur
     - 337.7 °C ; 65.00 bar
   * - Sortie : Première resurchauffe
     - Capteur
     - 550.0 °C ; 65.00 bar
   * - …
     - 
     - 5 autres nœuds non reproduits

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_avances.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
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
     - 110,7
     - 110,6
   * - Chauffage à passage direct
     - Enthalpie (kJ/kg)
     - 3 301
     - 3 304
   * - Turbine HP
     - Enthalpie (kJ/kg)
     - 2 994
     - 2 993
   * - Turbine HP
     - Température (°C)
     - 337,3
     - 337,7
   * - Première resurchauffe
     - Enthalpie (kJ/kg)
     - 3 534
     - 3 536
   * - Turbine MP
     - Enthalpie (kJ/kg)
     - 2 930
     - 2 930
   * - Turbine MP
     - Température (°C)
     - 235,2
     - 235,2
   * - Seconde resurchauffe
     - Enthalpie (kJ/kg)
     - 3 592
     - 3 593
   * - Turbine BP
     - Enthalpie (kJ/kg)
     - 2 544
     - 2 544
   * - Turbine BP
     - Température (°C)
     - 23,08
     - 23,24
   * - Puissance utile
     - Bilan de la scène
     - 1 546 000
     - 1 550 235
   * - Puissance reçue
     - Bilan de la scène
     - 3 515 000
     - 3 518 907
   * - Rendement
     - Bilan de la scène
     - 0,4398
     - 0,4405

**13 grandeurs sur 13** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
