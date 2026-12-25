.. _scene_machine_frigorifique:

Machine frigorifique
====================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_machine_frigorifique.svg
   :alt: Scène Machine frigorifique
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le cycle frigorifique à compression de vapeur de base, au R134a : compression de 1 à 12 bar, condenseur (sous-refroidissement 10 K), détendeur à 1 bar, évaporateur (surchauffe 5 K).

**Nœuds employés** (11 nœuds, 12 liaisons) : Capteur ×4, Source, Compresseur, Condenseur, Détendeur, Evaporateur, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Machine frigorifique**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Pour 1 kg/s de R134a, l'évaporateur absorbe 135,7 kW à -26,4 °C, le compresseur consomme 66,7 kW et le condenseur rejette 202,4 kW à 46,3 °C. **COP froid = 2,03**. C'est la scène dont le guide publie l'export (:doc:`../../002-thermodynamic_cycles/chiller`).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - R134a vap BP
     - Source
     - Temp. effective (°C) = -21.360 ; Pression effective (bar) = 1.000
   * - Compresseur 12 bar
     - Compresseur
     - Q_comp(kW) = 66.700 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 74.17
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 202.361 ; Tcond(°C) = 46.31
   * - Detendeur 1 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -26.36
   * - Evaporateur
     - Evaporateur
     - Q_evap (kW) = 135.660 ; Tevap(°C) = -26.36
   * - Sortie
     - Sortie
     - Température (°C) = -21.4 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 3600.000 kg/h
   * - Sortie : Compresseur 12 bar
     - Capteur
     - 74.2 °C ; 12.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 36.3 °C ; 12.00 bar
   * - Sortie : Detendeur 1 bar
     - Capteur
     - -26.4 °C ; 1.00 bar
   * - Sortie : Evaporateur
     - Capteur
     - -21.4 °C ; 1.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP froid : 2.03 ; Compresseur 12 bar : 66.7 kW ; Evaporateur : 135.7 kW ; Condenseur : 202.4 kW ; Valeurs = 2.03 ; 66.7 ; 135.7 ; 202.4 ; Source = Compresseur, Evaporateur, Condenseur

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
