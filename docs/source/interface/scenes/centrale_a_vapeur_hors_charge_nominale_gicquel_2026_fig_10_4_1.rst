.. _scene_centrale_a_vapeur_hors_charge_nominale_gicquel_2026_fig_10_4_1:

Centrale a vapeur hors charge nominale (Gicquel 2026 fig. 10.4.1)
=================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_centrale_a_vapeur_hors_charge_nominale_gicquel_2026_fig_10_4_1.svg
   :alt: Scène Centrale a vapeur hors charge nominale (Gicquel 2026 fig. 10.4.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Advanced Modeling of Thermodynamic Energy Components and Systems (2026), fig. 10.4.1 et 10.4.5, p. PDF 363-367 : centrale à charbon de 660 MW, 165 bar et 565 °C, condenseur à 0,0698 bar refroidi par 18 000 kg/s d'eau de rivière à 18 °C. Publié : 659 311 kW utiles pour 1 691 493 kW, rendement 0,3898. Plus bas, hors charge nominale : la turbine à aubes déduit le débit de la loi de Stodola (constante calée sur 512,94 kg/s à 165 bar) ; pression du condenseur et rendement sont lus sur les courbes de la fig. 10.4.5, où la puissance et la chaleur sont lues à 3 % près.

**Nœuds employés** (35 nœuds, 40 liaisons) : Capteur ×13, Pompe ×3, Heater_Cooler ×3, Source ×3, Sortie ×3, Turbine à aubes ×2, Condenseur ×2, Afficheur multi-signaux ×2, Échangeur DTLM, Bouclage (recyclage), Turbine, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Centrale a vapeur hors charge nominale (Gicquel 2026 fig. 10.4.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe alimentaire
     - Pompe
     - Débit de fonctionnement (m³/h) = 1859.715 ; Puissance à l'arbre (kW) = 8490.194 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Pompe à 175 bar
     - Pompe
     - Débit de fonctionnement (m³/h) = 1978.614 ; Puissance à l'arbre (kW) = 9577.493 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Pompe à 90 bar
     - Pompe
     - Débit de fonctionnement (m³/h) = 1012.942 ; Puissance à l'arbre (kW) = 2525.939 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Condenseur
     - Capteur
     - 38.0 °C ; 0.07 bar
   * - Sortie : Condenseur
     - Capteur
     - 31.7 °C ; 1.00 bar
   * - Sortie : Pompe alimentaire
     - Capteur
     - 38.4 °C ; 165.00 bar
   * - Sortie : Chaudière
     - Capteur
     - 565.0 °C ; 165.00 bar
   * - Sortie : Turbine
     - Capteur
     - 38.9 °C ; 0.07 bar
   * - Sortie : Turbine à 175 bar
     - Capteur
     - 45.8 °C ; 0.10 bar
   * - Sortie : Condenseur à 175 bar
     - Capteur
     - 45.8 °C ; 0.10 bar
   * - Sortie : Pompe à 175 bar
     - Capteur
     - 46.4 °C ; 175.00 bar
   * - Sortie : Chaudière à 175 bar
     - Capteur
     - 565.0 °C ; 175.00 bar
   * - Sortie : Turbine à 90 bar
     - Capteur
     - 33.9 °C ; 0.05 bar
   * - Sortie : Condenseur à 90 bar
     - Capteur
     - 33.9 °C ; 0.05 bar
   * - …
     - 
     - 2 autres nœuds non reproduits

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_procedes.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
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
     - 175,5
     - 175,6
   * - Chaudière
     - Enthalpie (kJ/kg)
     - 3 473
     - 3 476
   * - Turbine
     - Enthalpie (kJ/kg)
     - 2 171
     - 2 172
   * - Turbine
     - Titre
     - 0,8335
     - 0,8343
   * - Condenseur, sortie 2
     - Débit (kg/s)
     - 18 000
     - 18 001
   * - Condenseur, sortie 1
     - Puissance (kW)
     - 1 032 182
     - 1 032 761
   * - Turbine à 175 bar
     - Puissance produite (kW)
     - 660 000
     - 656 153
   * - Chaudière à 175 bar
     - Qth(kW)
     - 1 770 000
     - 1 771 473
   * - Turbine à 90 bar
     - Puissance produite (kW)
     - 350 000
     - 346 877
   * - Chaudière à 90 bar
     - Qth(kW)
     - 960 000
     - 950 611
   * - Puissance utile
     - Bilan de la scène
     - 659 311
     - 660 039
   * - Puissance reçue
     - Bilan de la scène
     - 1 691 493
     - 1 692 800
   * - Rendement
     - Bilan de la scène
     - 0,3898
     - 0,3899

**13 grandeurs sur 13** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
