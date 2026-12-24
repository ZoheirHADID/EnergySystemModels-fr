.. _scene_4_bi_etage_inj_partielle_sous_refroidissement:

4 - Bi-etage inj. partielle - sous-refroidissement
==================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_4_bi_etage_inj_partielle_sous_refroidissement.svg
   :alt: Scène 4 - Bi-etage inj. partielle - sous-refroidissement
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Deux étages au R507A ; un piquage détendu à la pression intermédiaire sous-refroidit le liquide principal dans un échangeur, et sa vapeur rejoint l'aspiration HP.

**Nœuds employés** (20 nœuds, 21 liaisons) : Capteur ×9, Détendeur ×2, Compresseur ×2, Bouclage (recyclage), Condenseur, Diviseur, Évapocondenseur, Evaporateur, Mélangeur fluides, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Cycles frigorifiques > 4 - Bi-etage inj. partielle - sous-refroidissement**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** L'évaporateur absorbe **100,0 kW** de froid, les compresseurs absorbent 57,0 kW au total, le condenseur rejette 156,9 kW : **COP froid = 1,76**. Le bilan se ferme à 0,00 kW près (froid + travail − rejet). Le libellé de la scène annonce un COP de conception de 1,76. Les huit montages de ce dossier partagent la même puissance froide et, sauf la cascade, les mêmes températures (R507A, −35 / +40 °C) : comparer leurs COP, c'est comparer les montages.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage - Refoulement HP
     - Bouclage (recyclage)
     - Résidu relatif (-) = 5.49e-11 ; Itérations = 1 ; Statut = convergé
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 156.950 ; Tcond(°C) = 40.00
   * - Piquage sous-refroidisseur
     - Diviseur
     - Débit sortie 1 (kg/s) = 0.3544 ; Débit sortie 2 (kg/s) = 0.6939
   * - Detendeur sous-refroidisseur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -2.95
   * - Sous-refroidisseur
     - Évapocondenseur
     - Puissance (kW) = 37.223 ; T° sortie chaud (°C) = 2.05 ; T° sortie froid (°C) = -1.93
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
     - T° sortie (°C) = 9.87 ; Débit mélangé (kg/s) = 1.0482 ; Enthalpie sortie (kJ/kg) = 372.962
   * - Compresseur HP
     - Compresseur
     - Q_comp(kW) = 34.908 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 63.03
   * - Description
     - Libelle
     - Texte = Bi-etage injection partielle, sous-refroidissement R507A ; Point de conception : Q0 = 100.0 kW, W = 57.0 kW, COP = 1.76
   * - Sortie : Condenseur
     - Capteur
     - 38.0 °C ; 18.70 bar
   * - Sortie : Detendeur sous-refroidisseur
     - Capteur
     - -2.9 °C ; 5.68 bar
   * - Sortie : Sous-refroidisseur
     - Capteur
     - 2.1 °C ; 18.70 bar
   * - …
     - 
     - 6 autres nœuds non reproduits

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
