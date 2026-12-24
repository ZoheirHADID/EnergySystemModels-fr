.. _scene_cryogenie:

Cryogenie
=========

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cryogenie.svg
   :alt: Scène Cryogenie
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** La liquéfaction du méthane par le procédé de Linde le plus simple : compression à 100 bar, refroidissement à 210 K (−63 °C), détente de Joule-Thomson à 1 bar, séparation du liquide et de la vapeur (qui serait recyclée).

**Nœuds employés** (20 nœuds, 19 liaisons) : Capteur ×9, Compresseur ×3, Heater_Cooler ×3, Sortie ×2, Source, Détendeur, Ballon de flash.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Cryogenie**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Après compression à 100 bar (227,2 kW, rendement isentropique réglé à 1), refroidissement à −63 °C et détente de Joule-Thomson à 1 bar, le séparateur reçoit un mélange à 81,6 % de vapeur : **18,4 % du méthane est liquéfié** (661 kg/h à -161,6 °C). Rapporté au liquide produit, le compresseur dépense 0,34 kWh par kg de GNL — sans compter le froid externe du refroidisseur.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Methane 280K 1bar
     - Source
     - Temp. effective (°C) = 6.850 ; Pression effective (bar) = 1.000
   * - Compression 5 bar
     - Compresseur
     - Q_comp(kW) = 281.478 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 127.62
   * - Refroid. 280K (1)
     - Heater_Cooler
     - Qth(kW) = -285.861 ; Temp. sortie (°C) = 6.85 ; Débit (kg/h) = 3600.000
   * - Compression 25 bar
     - Compresseur
     - Q_comp(kW) = 279.569 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 129.49
   * - Refroid. 280K (2)
     - Heater_Cooler
     - Qth(kW) = -302.051 ; Temp. sortie (°C) = 6.85 ; Débit (kg/h) = 3600.000
   * - Compression 100 bar
     - Compresseur
     - Q_comp(kW) = 227.248 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 116.70
   * - Refroid. 210K
     - Heater_Cooler
     - Qth(kW) = -653.531 ; Temp. sortie (°C) = -63.15 ; Débit (kg/h) = 3600.000
   * - Detente JT 1 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -161.64
   * - Separateur 1 bar
     - Ballon de flash
     - Fraction vapeur (-) = 0.8163 ; T° flash (°C) = -161.64 ; Chaleur latente (kW) = 417.227
   * - Vapeur recyclee
     - Sortie
     - Température (°C) = -161.6 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 2938.681 kg/h
   * - Methane liquide
     - Sortie
     - Température (°C) = -161.6 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 661.319 kg/h
   * - Sortie : Compression 5 bar
     - Capteur
     - 127.6 °C ; 5.00 bar
   * - Sortie : Refroid. 280K (1)
     - Capteur
     - 6.9 °C ; 5.00 bar
   * - Sortie : Compression 25 bar
     - Capteur
     - 129.5 °C ; 25.00 bar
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
