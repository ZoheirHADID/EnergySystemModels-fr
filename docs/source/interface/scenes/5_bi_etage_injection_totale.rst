.. _scene_5_bi_etage_injection_totale:

5 - Bi-etage injection totale
=============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_5_bi_etage_injection_totale.svg
   :alt: Scène 5 - Bi-etage injection totale
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Deux étages au R507A avec bouteille intermédiaire : tout le liquide est détendu dans la bouteille (ballon de flash), qui désurchauffe par barbotage le refoulement BP ; deux nœuds *Bouclage* ferment les boucles.

**Nœuds employés** (20 nœuds, 20 liaisons) : Capteur ×9, Bouclage (recyclage) ×2, Détendeur ×2, Compresseur ×2, Condenseur, Mélangeur fluides, Ballon de flash, Evaporateur, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Cycles frigorifiques > 5 - Bi-etage injection totale**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** L'évaporateur absorbe **100,0 kW** de froid, les compresseurs absorbent 56,5 kW au total, le condenseur rejette 156,5 kW : **COP froid = 1,77**. Le bilan se ferme à 0,00 kW près (froid + travail − rejet). Le libellé de la scène annonce un COP de conception de 1,77. Les huit montages de ce dossier partagent la même puissance froide et, sauf la cascade, les mêmes températures (R507A, −35 / +40 °C) : comparer leurs COP, c'est comparer les montages.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage - Refoulement HP
     - Bouclage (recyclage)
     - Résidu relatif (-) = 3.27e-12 ; Itérations = 1 ; Statut = convergé
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 156.493 ; Tcond(°C) = 40.00
   * - Detendeur HP
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -2.95
   * - Bouclage - Aspiration BP
     - Bouclage (recyclage)
     - Résidu relatif (-) = 3.27e-12 ; Itérations = 1 ; Statut = convergé
   * - Compresseur BP
     - Compresseur
     - Q_comp(kW) = 21.027 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 15.96
   * - Mélangeur - barbotage BP
     - Mélangeur fluides
     - T° sortie (°C) = -2.94 ; Débit mélangé (kg/s) = 1.8249 ; Enthalpie sortie (kJ/kg) = 300.874
   * - Bouteille intermediaire
     - Ballon de flash
     - Fraction vapeur (-) = 0.6373 ; T° flash (°C) = -2.95 ; Chaleur latente (kW) = 191.508
   * - Compresseur HP
     - Compresseur
     - Q_comp(kW) = 35.466 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 50.76
   * - Detendeur BP
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -35.00
   * - Evaporateur
     - Evaporateur
     - Q_evap (kW) = 100.000 ; Tevap(°C) = -35.00
   * - Description
     - Libelle
     - Texte = Bi-etage injection totale R507A ; Point de conception : Q0 = 100.0 kW, W = 56.5 kW, COP = 1.77
   * - Sortie : Condenseur
     - Capteur
     - 38.0 °C ; 18.70 bar
   * - Sortie : Detendeur HP
     - Capteur
     - -2.9 °C ; 5.68 bar
   * - Sortie : Compresseur BP
     - Capteur
     - 16.0 °C ; 5.68 bar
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
