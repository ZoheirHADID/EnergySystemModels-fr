.. _scene_regulation_de_debit_par_pid:

Regulation de debit par PID
===========================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_regulation_de_debit_par_pid.svg
   :alt: Scène Regulation de debit par PID
   :align: center
   :width: 100%

   Export SVG de la scène livrée, par le chemin de l'action « Exporter la scène en
   SVG… » de l'IHM.

**Ce qu'elle montre.** Une boucle de régulation de débit : capteur de débit, régulateur PID, vanne de régulation motorisée, consigne en échelon.

**Nœuds employés** (9 nœuds, 9 liaisons) : Tuyau droit ×2, Source, Pompe, Vanne générique (Kv), Sortie, Capteur, PID, Échelon.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Regulation > Regulation de debit par PID**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le calcul stationnaire donne 5,15 m³/h sous 16,8 m de HMT et 5,1 m³/h dans la branche ; la vanne de régulation prend 140 kPa. Le PID n'agit qu'en simulation temporelle : la régulation (consigne en échelon, capteur → PID → vanne) est expliquée dans :doc:`../../013-simulation-temporelle/index`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe
     - Pompe
     - P refoulement (bar) = 3.6447 ; Puissance à l'arbre (kW) = 0.409 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Aller DN40
     - Tuyau droit
     - Vitesse (m/s) = 1.1376 ; Reynolds (-) = 45353 ; Perte de charge (Pa) = 12073.95
   * - Vanne de régulation (Kvs 25)
     - Vanne générique (Kv)
     - Perte de charge (Pa) = 140325.41 ; Pression sortie (bar) = 2.1207
   * - Retour DN40
     - Tuyau droit
     - Vitesse (m/s) = 1.1376 ; Reynolds (-) = 45353 ; Perte de charge (Pa) = 12073.95
   * - Débit branche
     - Capteur
     - 5.1 m³/h
   * - Consigne débit (m³/h)
     - Échelon
     - Valeur de sortie = 0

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
