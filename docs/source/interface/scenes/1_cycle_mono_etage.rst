.. _scene_1_cycle_mono_etage:

1 - Cycle mono-etage
====================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_1_cycle_mono_etage.svg
   :alt: Scène 1 - Cycle mono-etage
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le cycle frigorifique de référence du dossier : un étage de compression au R507A, évaporation à −35 °C, condensation à +40 °C, 100 kW de froid ; la boucle est fermée par un nœud *Bouclage* à l'aspiration.

**Nœuds employés** (11 nœuds, 12 liaisons) : Capteur ×4, Bouclage (recyclage), Compresseur, Condenseur, Détendeur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Cycles frigorifiques > 1 - Cycle mono-etage**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** L'évaporateur absorbe **100,0 kW** de froid, les compresseurs absorbent 71,4 kW au total, le condenseur rejette 171,4 kW : **COP froid = 1,40**. Le bilan se ferme à 0,00 kW près (froid + travail − rejet). Le libellé de la scène annonce un COP de conception de 1,40. Les huit montages de ce dossier partagent la même puissance froide et, sauf la cascade, les mêmes températures (R507A, −35 / +40 °C) : comparer leurs COP, c'est comparer les montages.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage - Aspiration
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 1 ; Statut = convergé
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 71.403 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 67.55
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 171.403 ; Tcond(°C) = 40.00
   * - Detendeur BP
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -35.00
   * - Evaporateur
     - Evaporateur
     - Q_evap (kW) = 100.000 ; Tevap(°C) = -35.00
   * - Description
     - Libelle
     - Texte = Cycle mono-etage R507A (-35 / +40 C) ; Point de conception : Q0 = 100.0 kW, W = 71.4 kW, COP = 1.40
   * - Sortie : Compresseur
     - Capteur
     - 67.6 °C ; 18.70 bar
   * - Sortie : Condenseur
     - Capteur
     - 38.0 °C ; 18.70 bar
   * - Sortie : Detendeur BP
     - Capteur
     - -35.0 °C ; 1.73 bar
   * - Sortie : Evaporateur
     - Capteur
     - -30.0 °C ; 1.73 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP froid : 1.40 ; Compresseur : 71.4 kW ; Condenseur : 171.4 kW ; Valeurs = 1.40 ; 71.4 ; 171.4 ; Source = Compresseur, Condenseur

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
