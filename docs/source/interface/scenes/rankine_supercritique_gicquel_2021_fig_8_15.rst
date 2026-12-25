.. _scene_rankine_supercritique_gicquel_2021_fig_8_15:

Rankine supercritique (Gicquel 2021 fig. 8.15)
==============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_rankine_supercritique_gicquel_2021_fig_8_15.svg
   :alt: Scène Rankine supercritique (Gicquel 2021 fig. 8.15)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 8.15, p. 203 (modèle Thermoptim) : cycle supercritique à 415 bar et 704 °C, resurchauffes à 704 °C sous 76 et 6,5 bar, condenseur à 0,023 bar. Publié : 2 383 kW utiles pour 5 000 kW, rendement 0,4766. Rendement isentropique 0,85 donné par l'édition de 2011 (p. 551) ; 0,855 et 0,852 déduits du schéma pour les deux premières turbines.

**Nœuds employés** (19 nœuds, 24 liaisons) : Capteur ×8, Heater_Cooler ×3, Turbine ×3, Bouclage (recyclage), Pompe, Condenseur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Rankine supercritique (Gicquel 2021 fig. 8.15)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - Débit de fonctionnement (m³/h) = 3.606 ; Puissance à l'arbre (kW) = 41.195 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Chaudière à passage direct
     - Heater_Cooler
     - Qth(kW) = 3557.783 ; Temp. sortie (°C) = 704.00 ; Débit (kg/h) = 3600.000
   * - Turbine HP
     - Turbine
     - Q_turb(kW) = 478.068 ; Temp. isentrop. (°C) = 391.09
   * - Première resurchauffe
     - Heater_Cooler
     - Qth(kW) = 690.514 ; Temp. sortie (°C) = 704.00 ; Débit (kg/h) = 3600.000
   * - Turbine MP
     - Turbine
     - Q_turb(kW) = 718.746 ; Temp. isentrop. (°C) = 295.15
   * - Seconde resurchauffe
     - Heater_Cooler
     - Qth(kW) = 759.823 ; Temp. sortie (°C) = 704.00 ; Débit (kg/h) = 3600.000
   * - Turbine BP
     - Turbine
     - Q_turb(kW) = 1235.083 ; Temp. isentrop. (°C) = 19.73
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 2617.417 ; Tcond(°C) = 19.73
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 8.15, p. 203 (modèle Thermoptim) : cycle ; supercritique à 415 bar et 704 °C, ; resurchauffes à 704 °C sous 76 et 6,5 bar, ; condenseur à 0,023 bar. Publié : 2 383 kW ; utiles pour 5 000 kW, rendement 0,4766. ; Rendement isentropique 0,85 donné par ; l'édition de 2011 (p. 551) ; 0,855 et ; 0,852 déduits du schéma pour les deux ; premières turbines.
   * - Sortie : Pompe alimentaire
     - Capteur
     - 20.4 °C ; 415.00 bar
   * - Sortie : Chaudière à passage direct
     - Capteur
     - 704.0 °C ; 415.00 bar
   * - Sortie : Turbine HP
     - Capteur
     - 420.9 °C ; 76.00 bar
   * - Sortie : Première resurchauffe
     - Capteur
     - 704.0 °C ; 76.00 bar
   * - …
     - 
     - 5 autres nœuds non reproduits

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
     - 124,0
     - 124,0
   * - Pompe alimentaire
     - Température (°C)
     - 20,44
     - 20,42
   * - Chaudière à passage direct
     - Enthalpie (kJ/kg)
     - 3 677
     - 3 682
   * - Turbine HP
     - Température (°C)
     - 420,1
     - 420,9
   * - Première resurchauffe
     - Enthalpie (kJ/kg)
     - 3 891
     - 3 894
   * - Turbine MP
     - Température (°C)
     - 354,9
     - 354,9
   * - Seconde resurchauffe
     - Enthalpie (kJ/kg)
     - 3 934
     - 3 935
   * - Turbine BP
     - Température (°C)
     - 105,9
     - 106,2
   * - Turbine BP
     - Enthalpie (kJ/kg)
     - 2 700
     - 2 700
   * - Puissance utile
     - Bilan de la scène
     - 2 383
     - 2 391
   * - Puissance reçue
     - Bilan de la scène
     - 5 000
     - 5 008
   * - Rendement
     - Bilan de la scène
     - 0,4766
     - 0,4774

**12 grandeurs sur 12** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
