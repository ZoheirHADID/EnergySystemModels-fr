.. _scene_distributeur_servovalve_guillon_1991_ti_b_6071:

Distributeur servovalve (Guillon 1991 TI B 6071)
================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_distributeur_servovalve_guillon_1991_ti_b_6071.svg
   :alt: Scène Distributeur servovalve (Guillon 1991 TI B 6071)
   :align: center
   :width: 518px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** vérin 10 cm2, 900 daN, 150 / 10 bar, catalogue 300 cm3/s à 200 bar

**Nœuds employés** (5 nœuds, 3 liaisons) : Source ×2, Distributeur 4/3 B, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Distributeur servovalve (Guillon 1991 TI B 6071)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Δp disponible aux arêtes du tiroir (bar) : **50,00** (publié : 50,00) ; débit disponible (cm3/s) : 150,0 (publié : 150,0) ; vitesse du vérin (cm/s) : 15,00 (publié : 15,00).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Haute pression 150 bar
     - Source
     - Temp. effective (°C) = 40.000 ; Pression effective (bar) = 150.000
   * - Retour vérin 10 bar
     - Source
     - Temp. effective (°C) = 40.000 ; Pression effective (bar) = 10.000
   * - Servovalve 300 cm3/s à 200 bar
     - Distributeur 4/3 B
     - Δp disponible (bar) = 50.000 ; Débit disponible (cm³/s) = 150.00 ; Vitesse du vérin (cm/s) = 15.000
   * - Référence
     - Libelle
     - Texte = Guillon, Asservissements hydrauliques et électrohydrauliques, TI B 6 071 (1991), § 3.4 p. 20 ; Vérin 10 cm2 contre 900 daN, 150 / 10 bar ; servovalve de catalogue 300 cm3/s sans charge à 200 bar. ; Publié : 150 cm3/s nécessaires sous 50 bar -> 15 cm/s (Qn = 150 racine(200/50) = 300).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit disponible : 150.0 cm³/s ; Vitesse du vérin : 15.0 cm/s ; Δp disponible : 50.0 bar ; Valeurs = 150.0 ; 15.0 ; 50.0 ; Source = Distributeur 4/3 B

Validation : § 3.4 p. 20 (exemple de choix de servovalve)
---------------------------------------------------------

**Source.** M. Guillon, *Asservissements hydrauliques et électrohydrauliques*, Techniques de l'Ingénieur, traité Génie mécanique, B 6 071, 1991 — § 3.4 p. 20 (exemple de choix de servovalve) (clé de registre ``guillon_1991_b6071``).

**L'exemple publié.** vérin 10 cm2, 900 daN, 150 / 10 bar, catalogue 300 cm3/s à 200 bar

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - Δp disponible aux arêtes du tiroir (bar)
     - 50,00
     - **50,00**
     - **+0,00 %**
     - ± 1e-07 %
   * - débit disponible (cm3/s)
     - 150,0
     - **150,0**
     - **+0,00 %**
     - ± 1e-07 %
   * - vitesse du vérin (cm/s)
     - 15,00
     - **15,00**
     - **+0,00 %**
     - ± 1e-07 %

**Écart connu du modèle, déclaré.** Aucun : le calcul est celui du texte (loi Q ~ racine(dp), § 1.1.1 p. 3).

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
