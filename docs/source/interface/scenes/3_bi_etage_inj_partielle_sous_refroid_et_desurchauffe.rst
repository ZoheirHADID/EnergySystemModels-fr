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

**Nœuds employés** (14 nœuds, 16 liaisons) : Détendeur ×3, Diviseur ×2, Compresseur ×2, Mélangeur fluides ×2, Bouclage (recyclage), Condenseur, Évapocondenseur, Evaporateur, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Cycles frigorifiques > 3 - Bi-etage inj. partielle - sous-refroid. et desurchauffe**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** L'évaporateur absorbe **100,0 kW** de froid, les compresseurs absorbent 57,8 kW au total, le condenseur rejette 157,8 kW : **COP froid = 1,73**. Le bilan se ferme à 0,00 kW près (froid + travail − rejet). Le libellé de la scène annonce un COP de conception de 1,73. Les huit montages de ce dossier partagent la même puissance froide et, sauf la cascade, les mêmes températures (R507A, −35 / +40 °C) : comparer leurs COP, c'est comparer les montages.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage - Refoulement HP
     - Bouclage (recyclage)
     - Résidu relatif (-) = 3.93e-11 ; Itérations = 1 ; Statut = convergé
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 157.806 ; Tcond(°C) = 40.00
   * - Piquage desurchauffe
     - Diviseur
     - Débit sortie 1 (kg/s) = 0.1372 ; Débit sortie 2 (kg/s) = 1.0356
   * - Detendeur de desurchauffe
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -2.95
   * - Piquage sous-refroidisseur
     - Diviseur
     - Débit sortie 1 (kg/s) = 0.3417 ; Débit sortie 2 (kg/s) = 0.6939
   * - Detendeur sous-refroidisseur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -2.95
   * - Sous-refroidisseur
     - Évapocondenseur
     - Puissance (kW) = 37.223 ; T° sortie chaud (°C) = 2.05 ; T° sortie froid (°C) = 2.07
   * - Detendeur BP
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -35.00
   * - Evaporateur
     - Evaporateur
     - Q_evap (kW) = 100.000 ; Tevap(°C) = -35.00
   * - Compresseur BP
     - Compresseur
     - Q_comp(kW) = 22.042 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 15.96
   * - Mélangeur - aspiration HP
     - Mélangeur fluides
     - T° sortie (°C) = 11.35 ; Débit mélangé (kg/s) = 1.0356 ; Enthalpie sortie (kJ/kg) = 374.383
   * - Compresseur HP
     - Compresseur
     - Q_comp(kW) = 35.764 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 50.76
   * - Mélangeur - injection de désurchauffe
     - Mélangeur fluides
     - T° sortie (°C) = -2.93 ; Débit mélangé (kg/s) = 1.1728 ; Enthalpie sortie (kJ/kg) = 360.598
   * - Description
     - Libelle
     - Texte = Bi-etage injection partielle, sous-refroidissement + desurchauffe R507A ; Point de conception : Q0 = 100.0 kW, W = 57.8 kW, COP = 1.73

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
