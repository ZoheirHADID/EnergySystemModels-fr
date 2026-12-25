.. _scene_liquefaction_simple:

Liquefaction simple
===================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_liquefaction_simple.svg
   :alt: Scène Liquefaction simple
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une liquéfaction de méthane plus réaliste : compression étagée avec refroidissement intermédiaire, pré-refroidissement, détente, séparateur liquide/vapeur, et un capteur après chaque organe.

**Nœuds employés** (23 nœuds, 27 liaisons) : Capteur ×11, Compresseur ×3, Heater_Cooler ×3, Sortie ×2, Source, Détendeur, Séparateur liq/vap, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Liquefaction simple**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Trois étages de compression (5, 25 puis 100 bar, rendement 0,7) séparés par des refroidisseurs à 6,85 °C, un pré-refroidissement à −65 °C, puis détente à 1 bar et séparation. Les compresseurs absorbent 1 122,3 kW au total ; le séparateur sort **0,206 kg/s de méthane liquide** sur 1 kg/s (20,6 %), soit 1,51 kWh par kg de liquide. Les capteurs de la scène affichent la température après chaque organe : on lit la montée à chaque compression et le retour à 6,85 °C à chaque refroidisseur, jusqu'à -161,6 °C après la détente.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Heater_Cooler
     - Capteur
     - 6.9 °C ; 25.00 bar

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
