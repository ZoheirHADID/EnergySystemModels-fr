.. _scene_co2_supercritique_a_ejecteur_gicquel_2021_fig_11_25:

CO2 supercritique a ejecteur (Gicquel 2021 fig. 11.25)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_co2_supercritique_a_ejecteur_gicquel_2021_fig_11_25.svg
   :alt: Scène CO2 supercritique a ejecteur (Gicquel 2021 fig. 11.25)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 11.25, p. 304-305 (modèle Thermoptim) : CO2, 1 kg/s à 100 bar et 40 °C, évaporation à 39,65 bar, surchauffe 5 K. Publié : 46,91 bar à la sortie de l'éjecteur, 93 kW de froid pour 36 kW, COP 2,606. Éjecteur : rendements 0,9 (tuyère) et 0,8 (diffuseur), sans frottement, lus sur l'écran de l'édition 2011 (fig. 7.9.8, autre cas). Déduits : compresseur 0,80, 89,85 % de la vapeur au compresseur. Ici 109 kW et COP 3,10 : à 100 bar et 40 °C, près du point critique, l'équation de référence du CO2 donne une enthalpie plus basse de 15 kJ/kg ; ces 15 kW retirés, il reste 94 kW et un COP de 2,67.

**Nœuds employés** (19 nœuds, 24 liaisons) : Capteur ×8, Bouclage (recyclage), Séparateur liq/vap, Diviseur, Compresseur, Heater_Cooler, Éjecteur, Mélangeur fluides, Détendeur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > CO2 supercritique a ejecteur (Gicquel 2021 fig. 11.25)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie de l'éjecteur
     - Bouclage (recyclage)
     - Résidu relatif (-) = 1.75e-06 ; Itérations = 1 ; Statut = convergé
   * - Séparateur
     - Séparateur liq/vap
     - Titre vapeur entrée (-) = 0.6847 ; T° saturation (°C) = 10.98
   * - Répartiteur
     - Diviseur
     - Débit sortie 1 (kg/s) = 1.0000 ; Débit sortie 2 (kg/s) = 0.1130
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 35.065 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 72.89
   * - Refroidisseur de gaz
     - Heater_Cooler
     - Qth(kW) = -143.835 ; Temp. sortie (°C) = 40.00 ; Débit (kg/h) = 3600.013
   * - Éjecteur
     - Éjecteur
     - Taux d'entraînement (-) = 0.625 ; Taux de compression (-) = 1.163 ; Pression de mélange (bar) = 39.6500
   * - Mélangeur
     - Mélangeur fluides
     - T° sortie (°C) = 10.98 ; Débit mélangé (kg/s) = 0.6254 ; Enthalpie sortie (kJ/kg) = 263.356
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = 4.96
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 108.770 ; Tevap(°C) = 4.96
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 11.25, p. 304-305 (modèle Thermoptim) : ; CO2, 1 kg/s à 100 bar et 40 °C, ; évaporation à 39,65 bar, surchauffe 5 K. ; Publié : 46,91 bar à la sortie de ; l'éjecteur, 93 kW de froid pour 36 kW, COP ; 2,606. Éjecteur : rendements 0,9 (tuyère) ; et 0,8 (diffuseur), sans frottement, lus ; sur l'écran de l'édition 2011 (fig. 7.9.8, ; autre cas). Déduits : compresseur 0,80, ; 89,85 % de la vapeur au compresseur. Ici ; 109 kW et COP 3,10 : à 100 bar et 40 °C, ; près du point critique, l'équation de ; référence du CO2 donne une enthalpie plus ; basse de 15 kJ/kg ; ces 15 kW retirés, il ; reste 94 kW et un COP de 2,67.
   * - Sortie : Séparateur
     - Capteur
     - 11.0 °C ; 46.12 bar
   * - Sortie : Séparateur
     - Capteur
     - 11.0 °C ; 46.12 bar
   * - Sortie : Compresseur
     - Capteur
     - 72.9 °C ; 100.00 bar
   * - Sortie : Refroidisseur de gaz
     - Capteur
     - 40.0 °C ; 100.00 bar
   * - …
     - 
     - 5 autres nœuds non reproduits

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_froid.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Éjecteur
     - Pression (bar)
     - 46,91
     - 46,12
   * - Éjecteur
     - Température (°C)
     - 11,70
     - 10,98
   * - Éjecteur
     - Débit (kg/s)
     - 1,550
     - 1,625
   * - Éjecteur
     - Titre
     - 0,7181
     - 0,6847
   * - Évaporateur
     - Débit (kg/s)
     - 0,5500
     - 0,6254
   * - Évaporateur
     - Température (°C)
     - 10,00
     - 9,956
   * - Détendeur
     - Titre
     - 0,2707
     - 0,2369
   * - Compresseur
     - Débit (kg/s)
     - 1,000
     - 1,000
   * - Compresseur
     - Température (°C)
     - 76,34
     - 72,89
   * - Compresseur
     - Q_comp(kW)
     - 35,58
     - 35,06

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
