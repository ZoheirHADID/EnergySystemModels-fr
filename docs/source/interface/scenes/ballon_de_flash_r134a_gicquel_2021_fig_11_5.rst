.. _scene_ballon_de_flash_r134a_gicquel_2021_fig_11_5:

Ballon de flash R134a (Gicquel 2021 fig. 11.5)
==============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_ballon_de_flash_r134a_gicquel_2021_fig_11_5.svg
   :alt: Scène Ballon de flash R134a (Gicquel 2021 fig. 11.5)
   :align: center
   :width: 647px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** liquide R134a 12 bar, 251,05 kJ/kg, détendu à 3,5 bar

**Nœuds employés** (6 nœuds, 4 liaisons) : Capteur ×2, Source_P_h, Ballon de flash / séparateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Ballon de flash R134a (Gicquel 2021 fig. 11.5)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** fraction vapeur produite : **0,2273** (publié : 0,2271) ; température de flash (°C) : 5,030 (publié : 5,040).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Ballon de flash 3,5 bar (fig. 11.5)
     - Ballon de flash / séparateur
     - T° saturation (°C) = 5.03 ; Fraction vapeur (-) = 0.2273 ; T° flash (°C) = 5.03
   * - Référence
     - Libelle
     - Texte = Gicquel, Energy Systems, 2e éd. (2021), ch. 11, Fig. 11.5 p. 291 (injection totale) ; Liquide R134a à 12 bar, 36,33 °C, 251,05 kJ/kg, 1,41 kg/s, détendu à 3,5 bar. ; Publié : x = 0,2271 ; 5,04 °C.
   * - Sortie : Ballon de flash 3,5 bar (fig. 11.5)
     - Capteur
     - 5.0 °C ; 3.50 bar
   * - Sortie : Ballon de flash 3,5 bar (fig. 11.5)
     - Capteur
     - 5.0 °C ; 3.50 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Chaleur latente : 62.4 kW ; Valeurs = 62.4 ; Source = Ballon de flash / séparateur

Validation : ch. 11, Fig. 11.5 p. 291
-------------------------------------

**Source.** R. Gicquel, *Energy Systems: A New Approach to Engineering Thermodynamics*, 2e (CRC Press), 2021 — ch. 11, Fig. 11.5 p. 291 (clé de registre ``gicquel_2021``).

**L'exemple publié.** liquide R134a 12 bar, 251,05 kJ/kg, détendu à 3,5 bar

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - fraction vapeur produite
     - 0,2271
     - **0,2273**
     - **+0,09 %**
     - ± 0,2 %
   * - température de flash (°C)
     - 5,040
     - **5,030**
     - **−0,20 %**
     - ± 0,0200

**Écart connu du modèle, déclaré.** Titre +9e-4 relatif, T -0,012 K : tables de Thermoptim contre CoolProp.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
