.. _scene_separateur_r134a_gicquel_2021_fig_11_5:

Separateur R134a (Gicquel 2021 fig. 11.5)
=========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_separateur_r134a_gicquel_2021_fig_11_5.svg
   :alt: Scène Separateur R134a (Gicquel 2021 fig. 11.5)
   :align: center
   :width: 619px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R134a 3,5 bar, 320,75 kJ/kg, 2,41 kg/s

**Nœuds employés** (5 nœuds, 3 liaisons) : Capteur ×2, Source_P_h, Séparateur liq/vap, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Separateur R134a (Gicquel 2021 fig. 11.5)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** titre vapeur d'entrée : **0,5853** (publié : 0,5854) ; température de saturation (°C) : 5,030 (publié : 5,040).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Séparateur 3,5 bar (fig. 11.5)
     - Séparateur liq/vap
     - Titre vapeur entrée (-) = 0.5853 ; T° saturation (°C) = 5.03
   * - Référence
     - Libelle
     - Texte = Gicquel, Energy Systems, 2e éd. (2021), ch. 11, Fig. 11.5 p. 291 (injection totale) ; Séparateur R134a à 3,5 bar, entrée 2,41 kg/s à 320,75 kJ/kg. ; Publié : x = 0,5854 ; 5,04 °C ; vapeur 401,41 kJ/kg ; liquide 206,87 kJ/kg.
   * - Sortie : Séparateur 3,5 bar (fig. 11.5)
     - Capteur
     - 5.0 °C ; 3.50 bar
   * - Sortie : Séparateur 3,5 bar (fig. 11.5)
     - Capteur
     - 5.0 °C ; 3.50 bar

Validation : ch. 11, Fig. 11.5 p. 291
-------------------------------------

**Source.** R. Gicquel, *Energy Systems: A New Approach to Engineering Thermodynamics*, 2e (CRC Press), 2021 — ch. 11, Fig. 11.5 p. 291 (clé de registre ``gicquel_2021``).

**L'exemple publié.** R134a 3,5 bar, 320,75 kJ/kg, 2,41 kg/s

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - titre vapeur d'entrée
     - 0,5854
     - **0,5853**
     - **−0,02 %**
     - ± 0,05 %
   * - température de saturation (°C)
     - 5,040
     - **5,030**
     - **−0,20 %**
     - ± 0,0200

**Écart connu du modèle, déclaré.** Titre -2,5e-4 relatif, T sat -0,012 K : tables de Thermoptim contre CoolProp.

**Conclusion.** Relevé du 2026-12-24 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
