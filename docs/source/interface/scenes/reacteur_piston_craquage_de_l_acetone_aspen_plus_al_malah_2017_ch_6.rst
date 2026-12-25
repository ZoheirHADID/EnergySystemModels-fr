.. _scene_reacteur_piston_craquage_de_l_acetone_aspen_plus_al_malah_2017_ch_6:

Reacteur piston, craquage de l'acetone (Aspen Plus, Al-Malah 2017 ch. 6)
========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_reacteur_piston_craquage_de_l_acetone_aspen_plus_al_malah_2017_ch_6.svg
   :alt: Scène Reacteur piston, craquage de l'acetone (Aspen Plus, Al-Malah 2017 ch. 6)
   :align: center
   :width: 391px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 7 850 kg/h d'acétone, 1 035 K, 1,621 bar, tube 3 m x 1 m adiabatique

**Nœuds employés** (3 nœuds, 1 liaisons) : Réacteur piston (gaz), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Reacteur piston, craquage de l'acetone (Aspen Plus, Al-Malah 2017 ch. 6)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** conversion de l'acétone : **0,2237** (publié : 0,2064) ; température de sortie (°C) : 644,2 (publié : 641,2).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Craquage de l'acétone, tube 3 m x 1 m
     - Réacteur piston (gaz)
     - Conversion du 1er réactif (-) = 0.2237 ; T de sortie (°C) = 644.20 ; Débits de sortie (kmol/h) = acetone 104.924, ketene 30.237, methane 30.237
   * - Référence
     - Libelle
     - Texte = Al-Malah, Aspen Plus: Chemical Engineering Applications, Wiley 2017, ch. 6 p. 155-167 ; (Fogler ex. 8.5) : acétone -> cétène + méthane, ln k = 34,34 - 34 222/T, 7 850 kg/h, ; 1 035 K, 1,621 bar, adiabatique. Publié (Fig. 6.16) : 641,2 °C, X = 0,2064. ; Hf ATcT : X = 0,2237, 644,2 °C ; avec Hf(cétène) = -37,9 kJ/mol (champ Hf) Aspen est retrouvé.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Conversion du 1er réactif : 0.224 ; Valeurs = 0.224 ; Source = Réacteur piston (gaz)

Validation : ch. 6 p. 155-167, Fig. 6.16 (Fogler ex. 8.5)
---------------------------------------------------------

**Source.** K. I. M. Al-Malah, *Aspen Plus: Chemical Engineering Applications*, 1re (Wiley), 2017 — ch. 6 p. 155-167, Fig. 6.16 (Fogler ex. 8.5) (clé de registre ``al_malah_2017``).

**L'exemple publié.** 7 850 kg/h d'acétone, 1 035 K, 1,621 bar, tube 3 m x 1 m adiabatique

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - conversion de l'acétone
     - 0,2064
     - **0,2237**
     - **+8,41 %**
     - ± 9 %
   * - température de sortie (°C)
     - 641,2
     - **644,2**
     - **+0,47 %**
     - ± 3,200

**Écart connu du modèle, déclaré.** Conversion +8,4 % (0,2237), T +3,0 K : enthalpie de formation du cétène. ATcT -48,57 kJ/mol (TRC -44,6, CRC -47,5, Yaws -47,7) ; la base d'Aspen, non publiée, implique -37,9 : avec cette valeur (champ Hf du nœud), X et T d'Aspen sont retrouvés à 0,01 kmol/h et 0,6 K.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
