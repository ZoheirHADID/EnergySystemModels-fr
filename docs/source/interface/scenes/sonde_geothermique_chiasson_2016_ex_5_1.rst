.. _scene_sonde_geothermique_chiasson_2016_ex_5_1:

Sonde geothermique (Chiasson 2016 ex. 5.1)
==========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_sonde_geothermique_chiasson_2016_ex_5_1.svg
   :alt: Scène Sonde geothermique (Chiasson 2016 ex. 5.1)
   :align: center
   :width: 559px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** sonde 100 m, -5 000 W, 50 h, Tf = 1,21 °C

**Nœuds employés** (5 nœuds, 3 liaisons) : Source, Sonde géothermique, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Sonde geothermique (Chiasson 2016 ex. 5.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** longueur retrouvée (m) à la limite publiée de 1,21 °C : **100,1** (publié : 100,0).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Eau 5 °C, 0,3 kg/s
     - Source
     - Temp. effective (°C) = 5.000 ; Pression effective (bar) = 2.000
   * - Sonde de Chiasson Ex. 5.1
     - Sonde géothermique
     - Longueur (m) = 100.1 ; Charge linéique (W/m) = -50.0 ; Puissance échangée (kW) = -5.000
   * - Référence
     - Libelle
     - Texte = Chiasson, Geothermal Heat Pump and Heat Engine Systems (Wiley 2016), Ex. 5.1 p. 150-151 ; Sonde 100 m, 125 mm, k 2,0 W/m.K, α 0,8 mm²/s, Tg 15 °C, Rb 0,1 m.K/W, -5 000 W pendant 50 h. ; Publié : fluide moyen 1,21 °C -> en dimensionnement à cette limite, la longueur doit redonner 100 m.
   * - Sortie : Sonde de Chiasson Ex. 5.1
     - Capteur
     - 3.2 °C ; 2.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Longueur : 100.1 m ; Charge linéique : -50.0 W/m ; Valeurs = 100.1 ; -50.0 ; Source = Sonde géothermique

Validation : Ex. 5.1 p. 150-151
-------------------------------

**Source.** A. D. Chiasson, *Geothermal Heat Pump and Heat Engine Systems -- Theory and Practice*, Wiley-ASME Press, 2016 — Ex. 5.1 p. 150-151 (clé de registre ``chiasson_2016``).

**L'exemple publié.** sonde 100 m, -5 000 W, 50 h, Tf = 1,21 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - longueur retrouvée (m) à la limite publiée de 1,21 °C
     - 100,0
     - **100,1**
     - **+0,10 %**
     - ± 0,5 %

**Écart connu du modèle, déclaré.** ILS à E1 complète contre l'approximation logarithmique du livre : fluide 1,2006 °C pour 1,21 (-0,009 K), soit 100,07 m pour 100.

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
