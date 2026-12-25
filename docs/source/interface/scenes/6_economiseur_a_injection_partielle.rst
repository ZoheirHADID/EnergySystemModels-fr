.. _scene_6_economiseur_a_injection_partielle:

6 - Economiseur a injection partielle
=====================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_6_economiseur_a_injection_partielle.svg
   :alt: Scène 6 - Economiseur a injection partielle
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un compresseur à vis à port économiseur, représenté par deux tronçons de compression ; un piquage détendu sous-refroidit le liquide dans un échangeur et sa vapeur entre au port économiseur.

**Nœuds employés** (21 nœuds, 26 liaisons) : Capteur ×9, Détendeur ×2, Compresseur ×2, Bouclage (recyclage), Condenseur, Diviseur, Évapocondenseur, Evaporateur, Mélangeur fluides, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Cycles frigorifiques > 6 - Economiseur a injection partielle**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** L'évaporateur absorbe **100,0 kW** de froid, les compresseurs absorbent 56,8 kW au total, le condenseur rejette 156,8 kW : **COP froid = 1,76**. Le bilan se ferme à 0,00 kW près (froid + travail − rejet). Le libellé de la scène annonce un COP de conception de 1,76. Les huit montages de ce dossier partagent la même puissance froide et, sauf la cascade, les mêmes températures (R507A, −35 / +40 °C) : comparer leurs COP, c'est comparer les montages.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Condenseur
     - Capteur
     - 38.0 °C ; 18.70 bar
   * - Sortie : Detendeur economiseur
     - Capteur
     - -2.9 °C ; 5.68 bar
   * - Sortie : Echangeur economiseur
     - Capteur
     - 2.1 °C ; 18.70 bar
   * - Sortie : Echangeur economiseur
     - Capteur
     - 2.1 °C ; 5.68 bar
   * - Sortie : Detendeur BP
     - Capteur
     - -35.0 °C ; 1.73 bar
   * - Sortie : Evaporateur
     - Capteur
     - -30.0 °C ; 1.73 bar
   * - Sortie : Vis - troncon aspiration
     - Capteur
     - 16.0 °C ; 5.68 bar
   * - Sortie : Mélangeur
     - Capteur
     - 11.4 °C ; 5.68 bar
   * - Sortie : Vis - troncon refoulement
     - Capteur
     - 64.5 °C ; 18.70 bar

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
