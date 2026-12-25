.. _scene_cogeneration_par_moteur_a_gaz_gicquel_2021_fig_10_11:

Cogeneration par moteur a gaz (Gicquel 2021 fig. 10.11)
=======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cogeneration_par_moteur_a_gaz_gicquel_2021_fig_10_11.svg
   :alt: Scène Cogeneration par moteur a gaz (Gicquel 2021 fig. 10.11)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 10.11, p. PDF 316 (modèle Thermoptim) : cogénération par moteur à gaz, 0,61 kg/s d'air à 10 °C, 0,0229 kg/s de gaz naturel, rapport volumétrique 12, rendements 0,95. Le cycle est celui d'un système fermé : les nœuds donnent les états ; le travail est la variation d'énergie interne (publié à la compression : 219,72 kW), pas la puissance affichée, qui est celle d'un écoulement. La puissance reçue publiée (1 138 kW) compte la compression du gaz à 100 bar (24 kW). Les gaz brûlés repartent d'une source à la température et à la pression publiées (1 834,19 °C, 91,57 bar) : aucun nœud ne fait de combustion à volume constant. Publié : 426 kW mécaniques, 239 kW pris au moteur et 222 kW aux fumées, 6 kg/s d'eau de 70 à 88,32 °C. L'échangeur de fumées calcule le débit d'eau à partir des températures publiées.

**Nœuds employés** (28 nœuds, 29 liaisons) : Capteur ×9, Source ×4, Sortie ×4, Compresseur ×2, Turbine ×2, Heater_Cooler ×2, Afficheur multi-signaux ×2, Échangeur DTLM, Pompe, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Cogeneration par moteur a gaz (Gicquel 2021 fig. 10.11)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe
     - Pompe
     - Débit de fonctionnement (m³/h) = 22.091 ; Puissance à l'arbre (kW) = 0.920 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Compression
     - Capteur
     - 488.5 °C ; 32.28 bar
   * - Sortie : Compresseur de gaz naturel
     - Capteur
     - 394.2 °C ; 100.00 bar
   * - Sortie : Détente
     - Capteur
     - 826.8 °C ; 3.98 bar
   * - Sortie : Échappement
     - Capteur
     - 517.6 °C ; 1.00 bar
   * - Sortie : Fin de combustion
     - Capteur
     - 1834.2 °C ; 91.57 bar
   * - Sortie : Échangeur de fumées
     - Capteur
     - 210.6 °C ; 1.00 bar
   * - Sortie : Échangeur de fumées
     - Capteur
     - 88.3 °C ; 2.50 bar
   * - Sortie : Refroidissement du moteur
     - Capteur
     - 79.5 °C ; 2.50 bar
   * - Sortie : Pompe
     - Capteur
     - 70.0 °C ; 2.50 bar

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
   * - Travail de compression
     - Bilan de la scène
     - 219,7
     - 218,4
   * - Travail net
     - Bilan de la scène
     - 427,0
     - 435,0
   * - Compression
     - Température (°C)
     - 488,6
     - 488,5
   * - Compresseur de gaz naturel
     - Température (°C)
     - 394,1
     - 394,2
   * - Détente
     - Température (°C)
     - 826,9
     - 826,8
   * - Échappement
     - Température (°C)
     - 516,4
     - 517,6
   * - Pompe
     - Température (°C)
     - 70,01
     - 70,01
   * - Refroidissement du moteur
     - Température (°C)
     - 79,51
     - 79,51
   * - Échangeur de fumées, sortie 2
     - Débit (kg/s)
     - 6,000
     - 6,052
   * - Échangeur de fumées, sortie 1
     - Puissance (kW)
     - 222,0
     - 224,0

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
