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

**Nœuds employés** (21 nœuds, 26 liaisons) : Capteur ×9, Compresseur ×3, Heater_Cooler ×3, Sortie ×2, Source, Détendeur, Ballon de flash / séparateur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Cryogenie**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Après compression à 100 bar (227,2 kW, rendement isentropique réglé à 1), refroidissement à −63 °C et détente de Joule-Thomson à 1 bar, le séparateur reçoit un mélange à 81,6 % de vapeur : **18,4 % du méthane est liquéfié** (661 kg/h à -161,6 °C). Rapporté au liquide produit, le compresseur dépense 0,34 kWh par kg de GNL — sans compter le froid externe du refroidisseur.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Compression 5 bar
     - Capteur
     - 127.6 °C ; 5.00 bar
   * - Sortie : Refroid. 280K (1)
     - Capteur
     - 6.9 °C ; 5.00 bar
   * - Sortie : Compression 25 bar
     - Capteur
     - 129.5 °C ; 25.00 bar
   * - Sortie : Refroid. 280K (2)
     - Capteur
     - 6.8 °C ; 25.00 bar
   * - Sortie : Compression 100 bar
     - Capteur
     - 116.7 °C ; 100.00 bar
   * - Sortie : Refroid. 210K
     - Capteur
     - -63.2 °C ; 100.00 bar
   * - Sortie : Detente JT 1 bar
     - Capteur
     - -161.6 °C ; 1.00 bar
   * - Sortie : Separateur 1 bar
     - Capteur
     - -161.6 °C ; 1.00 bar
   * - Sortie : Separateur 1 bar
     - Capteur
     - -161.6 °C ; 1.00 bar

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
