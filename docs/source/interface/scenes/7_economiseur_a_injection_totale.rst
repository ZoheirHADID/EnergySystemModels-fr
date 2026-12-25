.. _scene_7_economiseur_a_injection_totale:

7 - Economiseur a injection totale
==================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_7_economiseur_a_injection_totale.svg
   :alt: Scène 7 - Economiseur a injection totale
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le compresseur à vis à port économiseur, cette fois avec une bouteille flash : le liquide y est détendu à la pression intermédiaire, la vapeur de flash entre au port économiseur.

**Nœuds employés** (20 nœuds, 24 liaisons) : Capteur ×9, Détendeur ×2, Compresseur ×2, Bouclage (recyclage), Condenseur, Ballon de flash / séparateur, Evaporateur, Mélangeur fluides, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Cycles frigorifiques > 7 - Economiseur a injection totale**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** L'évaporateur absorbe **100,0 kW** de froid, les compresseurs absorbent 55,7 kW au total, le condenseur rejette 155,7 kW : **COP froid = 1,80**. Le bilan se ferme à -0,00 kW près (froid + travail − rejet). Le libellé de la scène annonce un COP de conception de 1,80. Les huit montages de ce dossier partagent la même puissance froide et, sauf la cascade, les mêmes températures (R507A, −35 / +40 °C) : comparer leurs COP, c'est comparer les montages.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage - Refoulement HP
     - Bouclage (recyclage)
     - Résidu relatif (-) = 7.39e-11 ; Itérations = 1 ; Statut = convergé
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 155.707 ; Tcond(°C) = 40.00
   * - Detendeur HP
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -2.95
   * - Bouteille flash economiseur
     - Ballon de flash / séparateur
     - T° saturation (°C) = -2.95 ; Fraction vapeur (-) = 0.3680 ; T° flash (°C) = -2.95
   * - Detendeur BP
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -35.00
   * - Evaporateur
     - Evaporateur
     - Q_evap (kW) = 100.000 ; Tevap(°C) = -35.00
   * - Vis - troncon aspiration
     - Compresseur
     - Q_comp(kW) = 21.027 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 15.96
   * - Mélangeur - port économiseur
     - Mélangeur fluides
     - T° sortie (°C) = 8.95 ; Débit mélangé (kg/s) = 1.0474 ; Enthalpie sortie (kJ/kg) = 372.087
   * - Vis - troncon refoulement
     - Compresseur
     - Q_comp(kW) = 34.679 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 62.14
   * - Description
     - Libelle
     - Texte = Economiseur a injection totale (bouteille flash) R507A ; Point de conception : Q0 = 100.0 kW, W = 55.7 kW, COP = 1.80
   * - Sortie : Condenseur
     - Capteur
     - 38.0 °C ; 18.70 bar
   * - Sortie : Detendeur HP
     - Capteur
     - -2.9 °C ; 5.68 bar
   * - Sortie : Bouteille flash economiseur
     - Capteur
     - -2.9 °C ; 5.68 bar
   * - Sortie : Bouteille flash economiseur
     - Capteur
     - -3.0 °C ; 5.68 bar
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
