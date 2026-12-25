.. _scene_2_bi_etage_inj_partielle_desurchauffe_par_detendeur:

2 - Bi-etage inj. partielle - desurchauffe par detendeur
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_2_bi_etage_inj_partielle_desurchauffe_par_detendeur.svg
   :alt: Scène 2 - Bi-etage inj. partielle - desurchauffe par detendeur
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Deux étages de compression au R507A ; un piquage après le condenseur détend une part du liquide à la pression intermédiaire et l'injecte au refoulement BP pour le désurchauffer avant l'étage HP.

**Nœuds employés** (18 nœuds, 22 liaisons) : Capteur ×7, Détendeur ×2, Compresseur ×2, Bouclage (recyclage), Condenseur, Diviseur, Evaporateur, Mélangeur fluides, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Cycles frigorifiques > 2 - Bi-etage inj. partielle - desurchauffe par detendeur**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** L'évaporateur absorbe **100,0 kW** de froid, les compresseurs absorbent 74,3 kW au total, le condenseur rejette 174,3 kW : **COP froid = 1,35**. Le bilan se ferme à 0,00 kW près (froid + travail − rejet). Le libellé de la scène annonce un COP de conception de 1,35. Les huit montages de ce dossier partagent la même puissance froide et, sauf la cascade, les mêmes températures (R507A, −35 / +40 °C) : comparer leurs COP, c'est comparer les montages.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage - Refoulement HP
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 174.341 ; Tcond(°C) = 40.00
   * - Piquage injection
     - Diviseur
     - Débit sortie 1 (kg/s) = 0.1351 ; Débit sortie 2 (kg/s) = 1.1053
   * - Detendeur de desurchauffe
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -2.95
   * - Detendeur BP
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -35.00
   * - Evaporateur
     - Evaporateur
     - Q_evap (kW) = 100.000 ; Tevap(°C) = -35.00
   * - Compresseur BP
     - Compresseur
     - Q_comp(kW) = 35.112 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 15.96
   * - Mélangeur - injection de désurchauffe
     - Mélangeur fluides
     - T° sortie (°C) = 2.07 ; Débit mélangé (kg/s) = 1.2404 ; Enthalpie sortie (kJ/kg) = 365.460
   * - Compresseur HP
     - Compresseur
     - Q_comp(kW) = 39.230 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 55.49
   * - Description
     - Libelle
     - Texte = Bi-etage injection partielle, desurchauffe par detendeur R507A ; Point de conception : Q0 = 100.0 kW, W = 74.3 kW, COP = 1.35
   * - Sortie : Condenseur
     - Capteur
     - 38.0 °C ; 18.70 bar
   * - Sortie : Detendeur de desurchauffe
     - Capteur
     - -2.9 °C ; 5.68 bar
   * - Sortie : Detendeur BP
     - Capteur
     - -35.0 °C ; 1.73 bar
   * - Sortie : Evaporateur
     - Capteur
     - -30.0 °C ; 1.73 bar
   * - …
     - 
     - 4 autres nœuds non reproduits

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
