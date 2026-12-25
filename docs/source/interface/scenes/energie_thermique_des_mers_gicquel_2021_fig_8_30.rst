.. _scene_energie_thermique_des_mers_gicquel_2021_fig_8_30:

Energie thermique des mers (Gicquel 2021 fig. 8.30)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_energie_thermique_des_mers_gicquel_2021_fig_8_30.svg
   :alt: Scène Energie thermique des mers (Gicquel 2021 fig. 8.30)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 8.30, p. 214 (modèle Thermoptim) : énergie thermique des mers, cycle fermé à ammoniac, 9 et 6,6 bar, eau de surface à 26 °C (27 000 kg/s) et eau profonde à 4,5 °C. Publié : 9 521 kW utiles pour 335 952 kW, rendement 0,02834, 274 kg/s d'ammoniac, 15 000 kg/s d'eau froide. Un seul échangeur remplace les trois du schéma ; les débits d'ammoniac et d'eau profonde sont calculés à partir des températures de sortie publiées. Rendement de la turbine (0,899) déduit, pompe isentropique.

**Nœuds employés** (17 nœuds, 19 liaisons) : Capteur ×6, Échangeur DTLM ×2, Source ×2, Sortie ×2, Bouclage (recyclage), Pompe, Turbine, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Energie thermique des mers (Gicquel 2021 fig. 8.30)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Ammoniac liquide
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 4 ; Statut = convergé
   * - Économiseur, évaporateur, surchauffeur
     - Échangeur DTLM
     - Puissance (kW) = -336447.110 ; Conductance UA (W/K) = 47364415.86 ; DTLM (K) = 7.10
   * - Condenseur
     - Échangeur DTLM
     - Puissance (kW) = -326918.349 ; Conductance UA (W/K) = 73307032.38 ; DTLM (K) = 4.46
   * - Eau de surface
     - Source
     - Temp. effective (°C) = 26.000 ; Pression effective (bar) = 1.000
   * - Eau profonde
     - Source
     - Temp. effective (°C) = 4.500 ; Pression effective (bar) = 1.000
   * - Pompe alimentaire
     - Pompe
     - Débit de fonctionnement (m³/h) = 1588.929 ; Puissance à l'arbre (kW) = 105.919 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Turbine
     - Turbine
     - Q_turb(kW) = 9634.681 ; Temp. isentrop. (°C) = 12.07
   * - Eau de surface rejetée
     - Sortie
     - Température (°C) = 23.0 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 97200000.000 kg/h
   * - Eau profonde rejetée
     - Sortie
     - Température (°C) = 9.7 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 54087638.713 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 8.30, p. 214 (modèle Thermoptim) : énergie ; thermique des mers, cycle fermé à ; ammoniac, 9 et 6,6 bar, eau de surface à ; 26 °C (27 000 kg/s) et eau profonde à 4,5 ; °C. Publié : 9 521 kW utiles pour 335 952 ; kW, rendement 0,02834, 274 kg/s ; d'ammoniac, 15 000 kg/s d'eau froide. Un ; seul échangeur remplace les trois du ; schéma ; les débits d'ammoniac et d'eau ; profonde sont calculés à partir des ; températures de sortie publiées. Rendement ; de la turbine (0,899) déduit, pompe ; isentropique.
   * - Sortie : Économiseur, évaporateur, surchauffeur
     - Capteur
     - 23.0 °C ; 1.00 bar
   * - Sortie : Économiseur, évaporateur, surchauffeur
     - Capteur
     - 21.7 °C ; 9.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 12.0 °C ; 6.60 bar
   * - Sortie : Condenseur
     - Capteur
     - 9.7 °C ; 1.00 bar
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
   * - Économiseur, évaporateur, surchauffeur, sortie 2
     - Débit (kg/s)
     - 274,0
     - 274,5
   * - Économiseur, évaporateur, surchauffeur, sortie 1
     - Puissance (kW)
     - 335 952
     - 336 447
   * - Turbine
     - Titre
     - 0,9779
     - 0,9778
   * - Turbine
     - Température (°C)
     - 12,07
     - 12,07
   * - Condenseur, sortie 1
     - Puissance (kW)
     - 326 431
     - 326 918
   * - Condenseur, sortie 2
     - Débit (kg/s)
     - 15 000
     - 15 024
   * - Puissance utile
     - Bilan de la scène
     - 9 521
     - 9 529
   * - Puissance reçue
     - Bilan de la scène
     - 335 952
     - 336 447
   * - Rendement
     - Bilan de la scène
     - 0,0283
     - 0,0283

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
