.. _scene_linde_liquefaction_du_methane_gicquel_2021_fig_11_33:

Linde - liquefaction du methane (Gicquel 2021 fig. 11.33)
=========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_linde_liquefaction_du_methane_gicquel_2021_fig_11_33.svg
   :alt: Scène Linde - liquefaction du methane (Gicquel 2021 fig. 11.33)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 11.33, p. 310 (modèle Thermoptim) : méthane, 5, 25 et 100 bar, compressions isentropiques, 6,85 °C entre les étages, -63,15 °C avant le régénérateur, écart de 14,78 K au bout chaud. Publié : 2,55 kg/s comprimés pour 1 kg/s liquéfié, titre 0,608 après la vanne, 1 910 kW.

**Nœuds employés** (28 nœuds, 35 liaisons) : Capteur ×12, Compresseur ×3, Heater_Cooler ×3, Bouclage (recyclage) ×2, Source_P_h, Mélangeur fluides, Évapocondenseur, Détendeur, Ballon de flash / séparateur, Sortie, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Linde - liquefaction du methane (Gicquel 2021 fig. 11.33)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Mélangeur
     - Capteur
     - -44.1 °C ; 1.00 bar
   * - Sortie : Compresseur 1
     - Capteur
     - 62.6 °C ; 5.00 bar
   * - Sortie : Refroidisseur 1
     - Capteur
     - 6.9 °C ; 5.00 bar
   * - Sortie : Compresseur 2
     - Capteur
     - 129.5 °C ; 25.00 bar
   * - Sortie : Refroidisseur 2
     - Capteur
     - 6.8 °C ; 25.00 bar
   * - Sortie : Compresseur 3
     - Capteur
     - 116.7 °C ; 100.00 bar
   * - Sortie : Refroidisseur final
     - Capteur
     - -63.2 °C ; 100.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - -83.3 °C ; 100.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - -77.9 °C ; 1.00 bar
   * - Sortie : Vanne
     - Capteur
     - -161.6 °C ; 1.00 bar
   * - Sortie : Séparateur
     - Capteur
     - -161.6 °C ; 1.00 bar
   * - Sortie : Séparateur
     - Capteur
     - -161.6 °C ; 1.00 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_cryogenie.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Méthane liquide
     - Débit (kg/s)
     - 1,000
     - 1,000
   * - Compresseur 1
     - Débit (kg/s)
     - 2,550
     - 2,534
   * - Compresseur 1
     - Température (°C)
     - 62,75
     - 62,58
   * - Compresseur 2
     - Température (°C)
     - 129,5
     - 129,5
   * - Compresseur 3
     - Température (°C)
     - 115,7
     - 116,7
   * - Régénérateur
     - Température (°C)
     - −82,09
     - −83,28
   * - Vanne
     - Titre
     - 0,6078
     - 0,6054
   * - Vanne
     - Température (°C)
     - −161,7
     - −161,6
   * - Mélangeur d'appoint
     - Température (°C)
     - −44,30
     - −44,07

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
