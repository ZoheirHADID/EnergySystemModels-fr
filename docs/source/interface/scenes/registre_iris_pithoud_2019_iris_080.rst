.. _scene_registre_iris_pithoud_2019_iris_080:

Registre iris (Pithoud 2019 IRIS 080)
=====================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_registre_iris_pithoud_2019_iris_080.svg
   :alt: Scène Registre iris (Pithoud 2019 IRIS 080)
   :align: center
   :width: 559px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** IRIS 080 position 1, Kt 9,1 ; 70 et 50 l/s

**Nœuds employés** (9 nœuds, 6 liaisons) : Source ×2, Registre iris ×2, Capteur ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Registre iris (Pithoud 2019 IRIS 080)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : « convergence non mesurée » (une passe unique ne prouve rien).

**Ce qu'on observe.** perte de charge à 70 l/s (Pa) : **59,17** (publié : 60,00) ; perte de charge à 50 l/s (Pa) : 30,19 (publié : 30,00).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air 20 °C, 70 l/s
     - Source
     - Temp. effective (°C) = 20.000 ; Pression effective (bar) = 1.013
   * - IRIS 080 position 1, 70 l/s
     - Registre iris
     - Débit (l/s) = 70.00 ; Vitesse (m/s) = 13.926 ; Perte de charge (Pa) = 59.17
   * - Air 20 °C, 50 l/s
     - Source
     - Temp. effective (°C) = 20.000 ; Pression effective (bar) = 1.013
   * - IRIS 080 position 1, 50 l/s
     - Registre iris
     - Débit (l/s) = 50.00 ; Vitesse (m/s) = 9.947 ; Perte de charge (Pa) = 30.19
   * - Référence
     - Libelle
     - Texte = Pithoud, Mécanique des fluides ch. 2 Distribution de l'air, BTS FED 2 (2019/20), p. 18 ; Registre IRIS 080 (STIK Industrie), position 1 : Kt = qv / √Δpt ≈ 70/√60 ≈ 50/√30 ≈ 9,1. ; Publié (abaque IRIS 80) : 70 l/s sous 60 Pa, 50 l/s sous 30 Pa.
   * - Sortie : IRIS 080 position 1, 70 l/s
     - Capteur
     - 20.0 °C ; 1.01 bar
   * - Sortie : IRIS 080 position 1, 50 l/s
     - Capteur
     - 20.0 °C ; 1.01 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Vitesse : 13.9 m/s ; Perte de charge : 59.2 Pa ; Valeurs = 13.9 ; 59.2 ; Source = Registre iris
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Vitesse : 9.95 m/s ; Perte de charge : 30.2 Pa ; Valeurs = 9.95 ; 30.2 ; Source = Registre iris

Validation : p. 18, abaque IRIS 80
----------------------------------

**Source.** M. Pithoud, *Mecanique des fluides - Ch.2 Distribution de l'air*, BTS FED 2, 2019/20, 2019 — p. 18, abaque IRIS 80 (clé de registre ``mfa_ch2``).

**L'exemple publié.** IRIS 080 position 1, Kt 9,1 ; 70 et 50 l/s

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - perte de charge à 70 l/s (Pa)
     - 60,00
     - **59,17**
     - **−1,38 %**
     - ± 2 %
   * - perte de charge à 50 l/s (Pa)
     - 30,00
     - **30,19**
     - **+0,63 %**
     - ± 2 %

**Écart connu du modèle, déclaré.** Kt = 9,1 (valeur arrondie du cours) : 59,17 Pa pour 60 (-1,4 %) et 30,19 Pa pour 30 (+0,6 %) ; écarts de lecture de l'abaque.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
