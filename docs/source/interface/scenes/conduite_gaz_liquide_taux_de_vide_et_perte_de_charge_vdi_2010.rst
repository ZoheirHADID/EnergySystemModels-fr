.. _scene_conduite_gaz_liquide_taux_de_vide_et_perte_de_charge_vdi_2010:

Conduite gaz-liquide - taux de vide et perte de charge (VDI 2010)
=================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_conduite_gaz_liquide_taux_de_vide_et_perte_de_charge_vdi_2010.svg
   :alt: Scène Conduite gaz-liquide - taux de vide et perte de charge (VDI 2010)
   :align: center
   :width: 606px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- VDI Heat Atlas (2010). À gauche, L2.1 Example 1, p. 1121 : air et eau montants, d 20 mm. Publié : taux de vide 0,70 et 1 473 Pa sur 0,5 m. À droite, L2.2 Example 1, p. 1128 : R-12, 10 m. Publié : 60 800 Pa, taux de vide 0,59 ; écart de -3 % (corrélations de Chisholm et de Smith au lieu de celles du VDI).

**Nœuds employés** (9 nœuds, 6 liaisons) : Source_P_h ×2, Conduite gaz-liquide ×2, Sortie ×2, Capteur ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Conduite gaz-liquide - taux de vide et perte de charge (VDI 2010)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air et eau, taux de vide
     - Conduite gaz-liquide
     - Perte de charge totale (Pa) = 1755.6 ; Perte par frottement (Pa) = 291.88 ; Hauteur statique (Pa) = 1463.7
   * - Air
     - Sortie
     - Température (°C) = 20.0 °C ; Pression (bar) = 0.996 bar ; Débit (kg/h) = 3.600 kg/h
   * - Eau
     - Sortie
     - Température (°C) = 20.0 °C ; Pression (bar) = 0.996 bar ; Débit (kg/h) = 360.000 kg/h
   * - R-12, DN 150 vertical
     - Conduite gaz-liquide
     - Perte de charge totale (Pa) = 58945 ; Perte par frottement (Pa) = 1281.1 ; Hauteur statique (Pa) = 57664
   * - Référence
     - Libelle
     - Texte = VDI Heat Atlas (2010). À gauche, L2.1 Example 1, p. 1121 : air et eau montants, d 20 mm. Publié : taux de vide ; 0,70 et 1 473 Pa sur 0,5 m. À droite, L2.2 Example 1, p. 1128 : R-12, 10 m. Publié : 60 800 Pa, taux de vide ; 0,59 ; écart de -3 % (corrélations de Chisholm et de Smith au lieu de celles du VDI).
   * - Sortie : Air et eau, taux de vide
     - Capteur
     - 20.0 °C ; 1.00 bar
   * - Sortie : Air et eau, taux de vide
     - Capteur
     - 20.0 °C ; 1.00 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_utilites.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Air et eau, taux de vide
     - Taux de vide
     - 0,7000
     - 0,7018
   * - Air et eau, taux de vide
     - Hauteur statique (Pa)
     - 1 473
     - 1 464
   * - R-12, DN 150 vertical
     - Perte de charge totale (Pa)
     - 60 800
     - 58 945
   * - R-12, DN 150 vertical
     - Taux de vide
     - 0,5900
     - 0,6010

**4 grandeurs sur 4** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
