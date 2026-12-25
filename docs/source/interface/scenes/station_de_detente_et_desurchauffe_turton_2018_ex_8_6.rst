.. _scene_station_de_detente_et_desurchauffe_turton_2018_ex_8_6:

Station de detente et desurchauffe (Turton 2018 ex. 8.6)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_station_de_detente_et_desurchauffe_turton_2018_ex_8_6.svg
   :alt: Scène Station de detente et desurchauffe (Turton 2018 ex. 8.6)
   :align: center
   :width: 589px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Vapeur 44,3 barg / 400 °C désurchauffée à 41 barg saturé par de l'eau à 115 °C.

**Nœuds employés** (6 nœuds, 4 liaisons) : Source ×2, Station de détente vapeur, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Station de detente et desurchauffe (Turton 2018 ex. 8.6)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** eau injectée (kg/s pour 1000 kg/h) : **0,0486** (publié : 0,0486).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Vapeur HP 44,3 barg, 400 °C
     - Source
     - Temp. effective (°C) = 400.000 ; Pression effective (bar) = 45.313
   * - Eau alimentaire 115 °C
     - Source
     - Temp. effective (°C) = 115.000 ; Pression effective (bar) = 42.013
   * - Station HP 41 barg
     - Station de détente vapeur
     - Eau injectée (kg/s) = 0.0486 ; T après détente (°C) = 397.55 ; T de sortie (°C) = 253.33
   * - Référence
     - Libelle
     - Texte = Turton et al. 2018, ch. 8, Example 8.6 p. 230, Fig. E8.6 : 1000 kg de vapeur à 44,3 barg, ; 400 °C, désurchauffée à saturation (41 barg) par de l'eau à 115 °C. ; Publié : 1174,8 kg de vapeur saturée, soit 174,8 kg d'eau injectée.
   * - Sortie : Station HP 41 barg
     - Capteur
     - 253.3 °C ; 42.01 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Eau injectée : 0.049 kg/s ; Valeurs = 0.049 ; Source = Station de détente vapeur

Validation : ch. 8, Example 8.6, p. 230, Fig. E8.6
--------------------------------------------------

**Source.** R. Turton, J. A. Shaeiwitz, D. Bhattacharyya, W. B. Whiting, *Analysis, Synthesis, and Design of Chemical Processes*, 5e (Prentice Hall / Pearson), ISBN 978-0-13-417740-3, 2018 — ch. 8, Example 8.6, p. 230, Fig. E8.6 (clé de registre ``turton_2018``).

**L'exemple publié.** Vapeur 44,3 barg / 400 °C désurchauffée à 41 barg saturé par de l'eau à 115 °C.

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - eau injectée (kg/s pour 1000 kg/h)
     - 0,0486
     - **0,0486**
     - **+0,09 %**
     - ± 0,2 %

**Écart connu du modèle, déclaré.** Cible posée 0,05 K au-dessus de T_sat : CoolProp refuse (P, T) sur la courbe de saturation ; effet < 1e-4 sur le débit d'eau.

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
