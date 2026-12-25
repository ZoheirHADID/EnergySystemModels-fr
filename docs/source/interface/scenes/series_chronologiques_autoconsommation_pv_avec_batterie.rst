.. _scene_series_chronologiques_autoconsommation_pv_avec_batterie:

Series chronologiques - autoconsommation PV avec batterie
=========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_series_chronologiques_autoconsommation_pv_avec_batterie.svg
   :alt: Scène Series chronologiques - autoconsommation PV avec batterie
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un site équipé de panneaux photovoltaïques (6 kW de pointe), d'un onduleur de rendement 0,96 et d'une batterie de 10 kWh, sur deux jours au pas horaire. Le site consomme 1,5 kW, et 3,5 kW de 18 h à 22 h. Les deux courbes sont synthétiques.

**Nœuds employés** (7 nœuds, 9 liaisons) : Séries chronologiques, Générateur PV, Onduleur, Charges du site, Nœud électrique, Stockage électrique, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Series chronologiques - autoconsommation PV avec batterie**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** **Simuler** ne calcule que la première heure, de nuit. Double-cliquez sur le nœud *Séries chronologiques*, puis **Simuler la scène sur toute la série**. Le menu « Simulation temporelle… » ne convient pas : il ne traite que les réseaux hydrauliques et répond « type de composant non traduit ». Déroulé du 10/12/2026, second jour : l'onduleur fournit 43,8 kWh et le site en consomme 46,0. 16,5 kWh sont consommés directement ; la batterie reçoit 9,0 kWh et en rend 8,1 (rendement aller-retour de 0,90, celui saisi). Le réseau fournit 21,5 kWh et reçoit 18,3 kWh. La batterie est pleine dès midi et vide à 21 h : c'est sa capacité qui limite l'autoconsommation.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Series chronologiques
     - Séries chronologiques
     - Pas de temps = 48 ; Instant courant (s) = 0 ; Indice courant = 0
   * - Generateur PV
     - Générateur PV
     - Puissance débitée (kVA) = 0.000 ; Tension de chaîne (V) = 440.00 ; Courant d'une chaîne (A) = 0.00
   * - Onduleur
     - Onduleur
     - Puissance reçue (kVA) = 0.000 ; Puissance fournie (kVA) = 0.000 ; Pertes (kW) = 0.000
   * - Charges du site
     - Charges du site
     - Puissance apparente absorbée (kVA) = 1.500 ; Origine de la charge = champ
   * - Noeud electrique
     - Nœud électrique
     - Puissance entrante (kVA) = 0.000 ; Puissance appelée à l'aval (kVA) = 1.500 ; Bilan (kVA, + excédent) = -1.500
   * - Batterie
     - Stockage électrique
     - Puissance au nœud (kVA, + décharge) = 0.949 ; État de charge (-) = 0.1000 ; Énergie stockée (kWh) = 1.000
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Noeud electrique, bilan actif : -1.50 kW ; Generateur PV, tension de chaîne : 440.0 V ; Onduleur, tension continue : 440.0 V ; Generateur PV, modules du champ : 22.0 ; Noeud electrique, bilan : -1.50 kVA ; Valeurs = -1.50 ; 440.0 ; 440.0 ; 22.0 ; -1.50 ; Source = Nœud électrique, Générateur PV, Onduleur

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
