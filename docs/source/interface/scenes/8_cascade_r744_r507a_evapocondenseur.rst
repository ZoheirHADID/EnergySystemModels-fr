.. _scene_8_cascade_r744_r507a_evapocondenseur:

8 - Cascade R744-R507A - evapocondenseur
========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_8_cascade_r744_r507a_evapocondenseur.svg
   :alt: Scène 8 - Cascade R744-R507A - evapocondenseur
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une cascade : un étage au CO₂ (R744, −35 / −5 °C) dont le condenseur est l'évaporateur d'un étage au R507A (−10 / +40 °C), les deux reliés par un évapocondenseur.

**Nœuds employés** (19 nœuds, 22 liaisons) : Capteur ×8, Bouclage (recyclage) ×2, Compresseur ×2, Détendeur ×2, Évapocondenseur, Evaporateur, Condenseur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Cycles frigorifiques > 8 - Cascade R744-R507A - evapocondenseur**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** L'évaporateur absorbe **100,0 kW** de froid, les compresseurs absorbent 65,2 kW au total, le condenseur rejette 165,2 kW : **COP froid = 1,53**. Le bilan se ferme à 0,00 kW près (froid + travail − rejet). Le libellé de la scène annonce un COP de conception de 1,53. Les huit montages de ce dossier partagent la même puissance froide et, sauf la cascade, les mêmes températures (R507A, −35 / +40 °C) : comparer leurs COP, c'est comparer les montages.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage - Aspiration R744
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 1 ; Statut = convergé
   * - Compresseur R744
     - Compresseur
     - Q_comp(kW) = 21.220 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 44.90
   * - Evapocondenseur
     - Évapocondenseur
     - Puissance (kW) = 121.220 ; T° sortie chaud (°C) = -7.01 ; T° sortie froid (°C) = -4.99
   * - Detendeur BP
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -35.00
   * - Evaporateur
     - Evaporateur
     - Q_evap (kW) = 100.000 ; Tevap(°C) = -35.00
   * - Bouclage - Detente R507A
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 1 ; Statut = convergé
   * - Compresseur R507A
     - Compresseur
     - Q_comp(kW) = 43.933 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 57.61
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 165.153 ; Tcond(°C) = 40.00
   * - Detendeur R507A
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -10.01
   * - Description
     - Libelle
     - Texte = Cascade R744 (-35/-5 C) / R507A (-10/+40 C), evapocondenseur ; Point de conception : Q0 = 100.0 kW, W = 65.2 kW, COP = 1.53
   * - Sortie : Compresseur R744
     - Capteur
     - 44.9 °C ; 30.46 bar
   * - Sortie : Evapocondenseur
     - Capteur
     - -7.0 °C ; 30.46 bar
   * - Sortie : Evapocondenseur
     - Capteur
     - -5.0 °C ; 4.49 bar
   * - Sortie : Detendeur BP
     - Capteur
     - -35.0 °C ; 12.02 bar
   * - …
     - 
     - 5 autres nœuds non reproduits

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
