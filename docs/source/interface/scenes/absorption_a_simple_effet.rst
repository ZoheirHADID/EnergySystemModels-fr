.. _scene_absorption_a_simple_effet:

Absorption a simple effet
=========================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_absorption_a_simple_effet.svg
   :alt: Scène Absorption a simple effet
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une machine frigorifique à absorption LiBr-H₂O simple effet, assemblée organe par organe : absorbeur, pompe de solution, échangeur de solution, générateur, détendeur de solution ; condenseur, détendeur de réfrigérant, évaporateur.

**Nœuds employés** (21 nœuds, 28 liaisons) : Capteur ×10, Bouclage solution ×2, Absorbeur, Pompe de solution, Échangeur de solution (SHE), Générateur (désorbeur), Détendeur de solution, Condenseur, Détendeur, Evaporateur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Absorption a simple effet**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Les deux boucles fermées convergent (nœuds *Bouclage solution*, 4 itérations). L'évaporateur produit **17,60 kW** de froid à 4,96 °C pour 22,84 kW apportés au générateur : **COP = 0,77**. L'absorbeur rejette 21,65 kW, le condenseur 18,80 kW ; la pompe de solution ne demande que 0,26 W. Bilan de la machine : -0,002 kW (apports − rejets). La solution riche contient 44,32 % d'eau, la pauvre 35,28 %. Le modèle en Python : :doc:`../../002-thermodynamic_cycles/froid_absorption`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Absorbeur
     - Capteur
     - 35.0 °C ; 0.01 bar
   * - Sortie : Pompe solution
     - Capteur
     - 35.0 °C ; 0.06 bar
   * - Sortie : Échangeur de solution
     - Capteur
     - 63.9 °C ; 0.06 bar
   * - Sortie : Échangeur de solution
     - Capteur
     - 51.5 °C ; 0.06 bar
   * - Sortie : Générateur
     - Capteur
     - 90.0 °C ; 0.06 bar
   * - Sortie : Générateur
     - Capteur
     - 90.6 °C ; 0.06 bar
   * - Sortie : Détendeur solution (V2)
     - Capteur
     - 51.5 °C ; 0.01 bar
   * - Sortie : Condenseur
     - Capteur
     - 35.0 °C ; 0.06 bar
   * - Sortie : Détendeur réfrigérant (V1)
     - Capteur
     - 5.0 °C ; 0.01 bar
   * - Sortie : Évaporateur
     - Capteur
     - 5.0 °C ; 0.01 bar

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
