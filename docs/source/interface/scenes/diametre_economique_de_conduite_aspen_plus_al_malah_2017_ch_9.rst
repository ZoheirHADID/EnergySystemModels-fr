.. _scene_diametre_economique_de_conduite_aspen_plus_al_malah_2017_ch_9:

Diametre economique de conduite (Aspen Plus, Al-Malah 2017 ch. 9)
=================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_diametre_economique_de_conduite_aspen_plus_al_malah_2017_ch_9.svg
   :alt: Scène Diametre economique de conduite (Aspen Plus, Al-Malah 2017 ch. 9)
   :align: center
   :width: 405px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** eau 36 000 kg/h, 25 °C, 2 000 m, coefficients 2015, convention de l'éq. 9.4

**Nœuds employés** (3 nœuds, 1 liaisons) : Diamètre économique de conduite, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Diametre economique de conduite (Aspen Plus, Al-Malah 2017 ch. 9)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** diamètre optimal (mm) : **285,0** (publié : 283,4) ; coût annuel total ($/an) : 92 744 (publié : 92 729).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Conduite d'eau 2 000 m, 36 000 kg/h
     - Diamètre économique de conduite
     - Diamètre intérieur optimal (mm) = 285.02 ; Vitesse à l'optimum (m/s) = 0.157 ; Coût annuel total ($/an) = 92744
   * - Référence
     - Libelle
     - Texte = Al-Malah, Aspen Plus: Chemical Engineering Applications, Wiley 2017, ch. 9 p. 251-260 : ; modèle de Genić et al. (éq. 9.1-9.5), eau 36 000 kg/h à 25 °C, 2 000 m d'acier au carbone. ; Publié (Fig. 9.15-9.16, optimiseur Complex) : D = 283,4 mm, 92 729 $/an. ; L'éq. 9.4 imprimée omet la conversion W → kW (énergie ×1000) : en unités ; cohérentes (choix par défaut du nœud), l'optimum est 102 mm (1,23 m/s).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Coût annuel total : 92744 $/an ; Dont investissement : 72435 $/an ; Dont énergie de pompage : 20309 $/an ; Diamètre intérieur optimal : 285.0 mm ; Vitesse à l'optimum : 0.157 m/s ; Valeurs = 92744 ; 72435 ; 20309 ; 285.0 ; 0.157 ; Source = Diamètre économique de conduite

Validation : ch. 9, éq. 9.1-9.5 p. 251-252, Fig. 9.15-9.16 p. 260
-----------------------------------------------------------------

**Source.** K. I. M. Al-Malah, *Aspen Plus: Chemical Engineering Applications*, 1re (Wiley), 2017 — ch. 9, éq. 9.1-9.5 p. 251-252, Fig. 9.15-9.16 p. 260 (clé de registre ``al_malah_2017``).

**L'exemple publié.** eau 36 000 kg/h, 25 °C, 2 000 m, coefficients 2015, convention de l'éq. 9.4

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - diamètre optimal (mm)
     - 283,4
     - **285,0**
     - **+0,57 %**
     - ± 0,6 %
   * - coût annuel total ($/an)
     - 92 729
     - **92 744**
     - **+0,02 %**
     - ± 0,02 %

**Écart connu du modèle, déclaré.** D +0,57 % (285,02 mm) : vallée plate (12 $/an entre les deux diamètres), arrêt de l'optimiseur Complex d'Aspen. L'éq. 9.4 du livre, reprise par le Fortran d'Aspen, omet W -> kW : le nœud la reproduit sur choix, et calcule par défaut en unités cohérentes (102 mm).

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
