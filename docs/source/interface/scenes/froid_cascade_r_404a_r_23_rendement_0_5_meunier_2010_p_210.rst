.. _scene_froid_cascade_r_404a_r_23_rendement_0_5_meunier_2010_p_210:

Froid - cascade R-404A R-23 rendement 0,5 (Meunier 2010 p. 210)
===============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_cascade_r_404a_r_23_rendement_0_5_meunier_2010_p_210.svg
   :alt: Scène Froid - cascade R-404A R-23 rendement 0,5 (Meunier 2010 p. 210)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** cascade R-404A (+30 / -40 °C) / R-23 (-35 / -90 °C), pincement 5 K, surchauffe 10 K, sous-refroidissement 5 K, rendement 0.5

**Nœuds employés** (21 nœuds, 24 liaisons) : Capteur ×8, Bouclage (recyclage) ×2, Compresseur ×2, Condenseur ×2, Détendeur ×2, Evaporateur ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - cascade R-404A R-23 rendement 0,5 (Meunier 2010 p. 210)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** COP étage bas (R-23) : **1,260** (publié : 1,260) ; COP étage haut (R-404A) : 1,131 (publié : 1,130) ; COP de la cascade : 0,4202 (publié : 0,4200).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Compresseur BT (R-23)
     - Capteur
     - 127.6 °C ; 8.47 bar
   * - Sortie : Condenseur BT (R-23)
     - Capteur
     - -40.0 °C ; 8.47 bar
   * - Sortie : Détendeur BT (R-23)
     - Capteur
     - -90.0 °C ; 0.62 bar
   * - Sortie : Évaporateur BT (R-23)
     - Capteur
     - -80.0 °C ; 0.62 bar
   * - Sortie : Compresseur HT (R-404A)
     - Capteur
     - 97.1 °C ; 14.28 bar
   * - Sortie : Condenseur HT (R-404A)
     - Capteur
     - 25.0 °C ; 14.28 bar
   * - Sortie : Détendeur HT (R-404A)
     - Capteur
     - -40.4 °C ; 1.31 bar
   * - Sortie : Évaporateur HT (R-404A)
     - Capteur
     - -30.0 °C ; 1.31 bar

Validation : ch. 7, cascade fig. 7.45-7.47 p. 208-210
-----------------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 7, cascade fig. 7.45-7.47 p. 208-210 (clé de registre ``meunier_2010``).

**L'exemple publié.** cascade R-404A (+30 / -40 °C) / R-23 (-35 / -90 °C), pincement 5 K, surchauffe 10 K, sous-refroidissement 5 K, rendement 0.5

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - COP étage bas (R-23)
     - 1,260
     - **1,260**
     - **+0,02 %**
     - ± 0,0100
   * - COP étage haut (R-404A)
     - 1,130
     - **1,131**
     - **+0,07 %**
     - ± 0,0100
   * - COP de la cascade
     - 0,4200
     - **0,4202**
     - **+0,06 %**
     - ± 0,0100

**Écart connu du modèle, déclaré.** Débit de l'étage haut calculé par le bilan du condenseur-évaporateur, pas par un nœud d'échange (surchauffe HT plus chaude que la condensation BT). CoolProp : 2,520 / 2,262 / 0,986 (η = 1), 1,260 / 1,131 / 0,420 (η = 0,5). Taux de compression HT 10,91 pour 10,65 publié (R-404A, glissement non précisé par le livre), non contrôlé.

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
