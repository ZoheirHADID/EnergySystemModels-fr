.. _scene_gaz_sonelgaz_t21_contre_t22_algerie_creg_2016:

Gaz Sonelgaz T21 contre T22 (Algerie, CREG 2016)
================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_gaz_sonelgaz_t21_contre_t22_algerie_creg_2016.svg
   :alt: Scène Gaz Sonelgaz T21 contre T22 (Algerie, CREG 2016)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Deux sites algériens au gaz en moyenne pression, chacun au mauvais tarif, avec le seuil entre T21 et T22.

**Nœuds employés** (5 nœuds, 2 liaisons) : Gaz Sonelgaz (Algérie) : T21 / T22 ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Gaz Sonelgaz T21 contre T22 (Algerie, CREG 2016)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le seuil est à **74 703 th/mois** pour le premier site : il gagnerait 109 420 DA/an en passant au T22. Le second, au-dessus de son seuil, gagnerait 79 761 DA/an en T21. Voir :doc:`../../010-achat-energie/etudes_tarifaires_sonelgaz`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - 40 000 th/mois, actuellement en T21
     - Gaz Sonelgaz (Algérie) : T21 / T22
     - Coût annuel en T21, TTC (DA) = 408408.58 ; Coût annuel en T22, TTC (DA) = 298988.08 ; Tarif le moins cher = T22
   * - 100 000 th/mois, actuellement en T22
     - Gaz Sonelgaz (Algérie) : T21 / T22
     - Coût annuel en T21, TTC (DA) = 586136.98 ; Coût annuel en T22, TTC (DA) = 665897.92 ; Tarif le moins cher = T21
   * - Référence
     - Libelle
     - Texte = Prix : CREG, brochure « haute tension A et moyenne pression » (2016), p. 10. Débit mis à disposition 1 000 th/h. ; Seuil posé à la main : (7 882,73 - 788,23 + 9,40 x 1 000) / (0,4263 - 0,2055) = 74 703 th/mois. ; En dessous le T22 est le moins cher, au-dessus le T21. Consommations d'essai.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Gain du changement de tarif : 109420 DA/an ; Coût annuel en T21, TTC : 408409 DA ; Coût annuel en T22, TTC : 298988 DA ; Seuil d'indifférence T21 / T22 : 74703 th/mois ; Consommation moyenne : 40000 th/mois ; Valeurs = 109420 ; 408409 ; 298988 ; 74703 ; 40000 ; Source = Gaz Sonelgaz (Algérie) : T21 / T22
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Gain du changement de tarif : 79761 DA/an ; Coût annuel en T22, TTC : 665898 DA ; Coût annuel en T21, TTC : 586137 DA ; Seuil d'indifférence T21 / T22 : 74703 th/mois ; Valeurs = 79761 ; 665898 ; 586137 ; 74703 ; Source = Gaz Sonelgaz (Algérie) : T21 / T22

Validation
----------

**Aucun exemple publié n'est rejoué dans cette scène.** Elle montre le
fonctionnement des nœuds qu'elle assemble ; ses valeurs ne sont confrontées à
aucun article ni à aucun exemple résolu. Les modèles qu'elle emploie peuvent
l'être séparément : voir l'encadré *Validation* de leur page. Une scène de
validation par un cas publié reste **à construire** pour cette configuration
(demande du 08/12/2026, suivie dans la feuille de route du guide).

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
