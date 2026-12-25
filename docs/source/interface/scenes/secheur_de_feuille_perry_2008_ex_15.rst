.. _scene_secheur_de_feuille_perry_2008_ex_15:

Secheur de feuille (Perry 2008 ex. 15)
======================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_secheur_de_feuille_perry_2008_ex_15.svg
   :alt: Scène Secheur de feuille (Perry 2008 ex. 15)
   :align: center
   :width: 630px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 100 kg/h de 20 à 1 % d'eau, air à 170 °C

**Nœuds employés** (5 nœuds, 3 liaisons) : Air Supply, Séchoir convectif, Libelle, Capteur air humide, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Secheur de feuille (Perry 2008 ex. 15)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** eau évaporée (kg/s) : **0,0053** (publié : 0,0053) ; air sortant (°C) : 106,5 (publié : 106,0).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air neuf 20 °C, 10 g/kg
     - Air Supply
     - Teneur en eau (g/kg as) = 9.9570 ; Enthalpie (kJ/kg as) = 45.3930 ; Débit d'air sec (kg/s) = 0.27493
   * - Sécheur de feuille
     - Séchoir convectif
     - Eau évaporée (kg/s) = 0.0053311 ; Débit de produit séché (kg/s) = 0.022447 ; Débit d'air sec dans le séchoir (kg/s) = 0.27493
   * - Référence
     - Libelle
     - Texte = Perry et Green, 8e éd. (2008), § 12, ex. 15 p. 12-26 à 12-28 : 100 kg/h de 20 à 1 % d'eau, ; air à 170 °C. Publié : 19,2 kg/h évaporés, air sortant à 106 °C.
   * - Sortie : Sécheur de feuille
     - Capteur air humide
     - 106.5 °C ; 4 % HR
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance du réchauffeur : 42.3 kW ; Débit volumique à l'entrée du séchoir : 0.351 m³/s ; Débit d'air sec dans le séchoir : 0.275 kg/s ; Débit de produit séché : 0.022 kg/s ; Eau évaporée : 0.0053 kg/s ; Valeurs = 42.3 ; 0.351 ; 0.275 ; 0.022 ; 0.0053 ; Source = Séchoir convectif

Validation : § 12, ex. 15 p. 12-26 à 12-28
------------------------------------------

**Source.** D. W. Green, R. H. Perry, *Perry's Chemical Engineers' Handbook*, 8e, McGraw-Hill, 2008 — § 12, ex. 15 p. 12-26 à 12-28 (clé de registre ``perry_2008``).

**L'exemple publié.** 100 kg/h de 20 à 1 % d'eau, air à 170 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - eau évaporée (kg/s)
     - 0,0053
     - **0,0053**
     - **−0,04 %**
     - ± 0,0000
   * - air sortant (°C)
     - 106,0
     - **106,5**
     - **+0,44 %**
     - ± 0,6000

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
