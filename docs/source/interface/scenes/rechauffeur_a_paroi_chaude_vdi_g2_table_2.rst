.. _scene_rechauffeur_a_paroi_chaude_vdi_g2_table_2:

Rechauffeur a paroi chaude (VDI G2 Table 2)
===========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_rechauffeur_a_paroi_chaude_vdi_g2_table_2.svg
   :alt: Scène Rechauffeur a paroi chaude (VDI G2 Table 2)
   :align: center
   :width: 573px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** décane 0,05 kg/s, paroi 100 °C, alpha 46,9 W/m2.K, l = 18,8 m

**Nœuds employés** (5 nœuds, 3 liaisons) : Source_P_h, Échangeur mono-canal, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Rechauffeur a paroi chaude (VDI G2 Table 2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance (kW) : **4,341** (publié : 4,338) ; température de sortie (°C) : 39,92 (publié : 39,90).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Paroi à 100 °C, l = 18,8 m (G2)
     - Échangeur mono-canal
     - Puissance échangée (kW) = 4.341 ; T° sortie (°C) = 39.92
   * - Référence
     - Libelle
     - Texte = VDI Heat Atlas (2010), G2 § 7, Table 2 p. 706, cas (a), 3e itération ; Décane 0,05 kg/s de 0 °C, paroi intérieure à 100 °C, d = 20 mm, l = 18,8 m. ; U = alpha = 46,9 W/m2.K, A = pi d l = 1,1812 m2. ; Publié : Q = 4 337,8 W, T sortie 39,9 °C.
   * - Sortie : Paroi à 100 °C, l = 18,8 m (G2)
     - Capteur
     - 39.9 °C ; 1.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance échangée : 4.34 kW ; Valeurs = 4.34 ; Source = Échangeur mono-canal

Validation : G2 § 7, Table 2 p. 706
-----------------------------------

**Source.** VDI-GVC (ed.), *VDI Heat Atlas*, 2e ed. anglaise, Springer, Berlin Heidelberg, 2010 — G2 § 7, Table 2 p. 706 (clé de registre ``vdi_heat_atlas_2010``).

**L'exemple publié.** décane 0,05 kg/s, paroi 100 °C, alpha 46,9 W/m2.K, l = 18,8 m

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance (kW)
     - 4,338
     - **4,341**
     - **+0,07 %**
     - ± 0,2 %
   * - température de sortie (°C)
     - 39,90
     - **39,92**
     - **+0,05 %**
     - ± 0,0500

**Écart connu du modèle, déclaré.** Q +0,07 % : cp du décane de CoolProp contre 2 173 J/kg.K de l'ouvrage.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
