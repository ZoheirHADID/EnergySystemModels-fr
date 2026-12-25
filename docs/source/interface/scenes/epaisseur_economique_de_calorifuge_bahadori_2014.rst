.. _scene_epaisseur_economique_de_calorifuge_bahadori_2014:

Epaisseur economique de calorifuge (Bahadori 2014)
==================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_epaisseur_economique_de_calorifuge_bahadori_2014.svg
   :alt: Scène Epaisseur economique de calorifuge (Bahadori 2014)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** tube de 219,1 mm à 500 °C dans 20 °C, isolant 0,09 W/(m.K), 40 000 h ; douze épaisseurs au devis, puis un prix au m³

**Nœuds employés** (5 nœuds, 2 liaisons) : Épaisseur économique de calorifuge ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Epaisseur economique de calorifuge (Bahadori 2014)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** épaisseur économique, devis (mm) : **210,0** (publié : 210,0) ; perte à 210 mm (W/m) : 247,1 (publié : 245,0) ; coût total à 210 mm (par mètre) : 601,0 (publié : 597,6). Sur les 5 grandeurs comparées ci-dessous, le plus grand écart est de 0,84 % (perte à 210 mm (W/m)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Prix du devis (tableau 1.16)
     - Épaisseur économique de calorifuge
     - Épaisseur économique (mm) = 210 ; Perte linéique à cette épaisseur (W/m) = 247.05 ; Coût de la chaleur perdue sur la durée (€/m) = 405.56
   * - Prix au m³ d'isolant (p. 60)
     - Épaisseur économique de calorifuge
     - Épaisseur économique (mm) = 192.38 ; Perte linéique à cette épaisseur (W/m) = 260.09 ; Coût de la chaleur perdue sur la durée (€/m) = 284.64
   * - Référence
     - Libelle
     - Texte = Bahadori, Thermal Insulation Handbook (2014), § 1.7 p. 54-64 : tube de 219,1 mm, ; 500 °C dans 20 °C, isolant 0,09 W/(m.K), 40 000 h de fonctionnement. ; Devis (tableau 1.16) : épaisseur économique 210 mm. Prix au m³ (p. 60) : 192,4 mm. ; Les deux exemples n'ont pas le même prix de la chaleur : 41,04 et 27,36 par MWh.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Coût total sur la durée (tabulation) : 600.9 €/m ; Coût de la chaleur perdue sur la durée : 405.6 €/m ; Perte linéique à cette épaisseur : 247.1 W/m ; Épaisseur économique : 210.0 mm ; Valeurs = 600.9 ; 405.6 ; 247.1 ; 210.0 ; Source = Épaisseur économique de calorifuge
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Épaisseur équivalente en surface plane (algébrique) : 306.1 mm ; Coût de la chaleur perdue sur la durée : 284.6 €/m ; Perte linéique à cette épaisseur : 260.1 W/m ; Épaisseur économique : 192.4 mm ; Valeurs = 306.1 ; 284.6 ; 260.1 ; 192.4 ; Source = Épaisseur économique de calorifuge

Validation : § 1.7, tableau 1.16 p. 55 et exemple p. 60
-------------------------------------------------------

**Source.** A. Bahadori, *Thermal Insulation Handbook for the Oil, Gas, and Petrochemical Industries*, Gulf Professional Publishing / Elsevier, 2014 — § 1.7, tableau 1.16 p. 55 et exemple p. 60 (clé de registre ``bahadori_insulation_2014``).

**L'exemple publié.** tube de 219,1 mm à 500 °C dans 20 °C, isolant 0,09 W/(m.K), 40 000 h ; douze épaisseurs au devis, puis un prix au m³

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - épaisseur économique, devis (mm)
     - 210,0
     - **210,0**
     - **+0,00 %**
     - ± 0,0100
   * - perte à 210 mm (W/m)
     - 245,0
     - **247,1**
     - **+0,84 %**
     - ± 1,2 %
   * - coût total à 210 mm (par mètre)
     - 597,6
     - **601,0**
     - **+0,56 %**
     - ± 1 %
   * - épaisseur en surface plane (mm)
     - 306,1
     - **306,1**
     - **+0,00 %**
     - ± 0,0600
   * - épaisseur sur le tube (mm)
     - 192,4
     - **192,4**
     - **−0,01 %**
     - ± 0,0600

**Écart connu du modèle, déclaré.** Pertes et coût total : moins de 1 % à 210 mm. L'éq. 1.36 imprimée annonce d'autres prix que ceux qui redonnent son résultat (0,76 centime/MJ et 465 par m³).

**Conclusion.** Relevé du 2026-12-25 : les **5 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
