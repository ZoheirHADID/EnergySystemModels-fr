.. _scene_3_bi_etage_inj_partielle_sous_refroid_et_desurchauffe:

3 - Bi-etage inj. partielle - sous-refroid. et desurchauffe
===========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_3_bi_etage_inj_partielle_sous_refroid_et_desurchauffe.svg
   :alt: Scène 3 - Bi-etage inj. partielle - sous-refroid. et desurchauffe
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Deux étages au R507A avec deux piquages : l'un sous-refroidit le liquide dans un échangeur avant le détendeur BP, l'autre désurchauffe le refoulement BP par injection.

**Nœuds employés** (26 nœuds, 34 liaisons) : Capteur ×11, Détendeur ×3, Diviseur ×2, Compresseur ×2, Mélangeur fluides ×2, Bouclage (recyclage), Condenseur, Évapocondenseur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Cycles frigorifiques > 3 - Bi-etage inj. partielle - sous-refroid. et desurchauffe**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** L'évaporateur absorbe **100,0 kW** de froid, les compresseurs absorbent 57,8 kW au total, le condenseur rejette 157,8 kW : **COP froid = 1,73**. Le bilan se ferme à 0,00 kW près (froid + travail − rejet). Le libellé de la scène annonce un COP de conception de 1,73. Les huit montages de ce dossier partagent la même puissance froide et, sauf la cascade, les mêmes températures (R507A, −35 / +40 °C) : comparer leurs COP, c'est comparer les montages.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Condenseur
     - Capteur
     - 38.0 °C ; 18.70 bar
   * - Sortie : Detendeur de desurchauffe
     - Capteur
     - -2.9 °C ; 5.68 bar
   * - Sortie : Detendeur sous-refroidisseur
     - Capteur
     - -2.9 °C ; 5.68 bar
   * - Sortie : Sous-refroidisseur
     - Capteur
     - 2.1 °C ; 18.70 bar
   * - Sortie : Sous-refroidisseur
     - Capteur
     - 2.1 °C ; 5.68 bar
   * - Sortie : Detendeur BP
     - Capteur
     - -35.0 °C ; 1.73 bar
   * - Sortie : Evaporateur
     - Capteur
     - -30.0 °C ; 1.73 bar
   * - Sortie : Compresseur BP
     - Capteur
     - 16.0 °C ; 5.68 bar
   * - Sortie : Mélangeur
     - Capteur
     - 11.4 °C ; 5.68 bar
   * - Sortie : Compresseur HP
     - Capteur
     - 50.8 °C ; 18.70 bar
   * - Sortie : Mélangeur
     - Capteur
     - -2.9 °C ; 5.68 bar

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
