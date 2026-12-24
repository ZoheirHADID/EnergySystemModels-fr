.. _scene_machine_frigorifique_bi_etagee:

Machine frigorifique bi-etagee
==============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_machine_frigorifique_bi_etagee.svg
   :alt: Scène Machine frigorifique bi-etagee
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une machine frigorifique R134a à deux étages de compression avec bouteille intermédiaire à injection (3,5 bar) : l'étage BP aspire à 1 bar, l'étage HP refoule à 12 bar ; la boucle HP est ouverte par une source de coupure.

**Nœuds employés** (12 nœuds, 11 liaisons) : Compresseur ×2, Détendeur ×2, Sortie ×2, Source, Mélangeur fluides, Ballon de flash, Condenseur, Evaporateur, Source_P_h.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Machine frigorifique bi-etagee**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** 1 kg/s de R134a vaporisé à -26,4 °C absorbe **179,8 kW de froid**. L'étage BP comprime la vapeur de 1 à 3,5 bar (32,6 kW) ; dans la bouteille à 3,5 bar, le liquide détendu de l'étage HP la refroidit et s'y vaporise en partie : le séparateur envoie 58,5 % du débit, en vapeur, à l'étage HP (1,412 kg/s comprimés à 12 bar, 45,2 kW) et le reste, liquide, à l'évaporateur. **COP froid = 2,31.** La boucle HP est **ouverte** à l'entrée de la bouteille : la source « Injection HP (coupure de boucle) » y porte le débit et l'enthalpie que le nœud de contrôle « Retour detente HP » relit en sortie de détente (1,4119 kg/s relus pour 1,4119 kg/s injectés). Le moteur historique ne sait pas résoudre une boucle fermée : les valeurs de coupure ont été convergées par substitution le 28/09/2026 ; **si vous modifiez la scène, recopiez dans la source les valeurs du nœud de contrôle et relancez jusqu'à ce qu'elles coïncident.**

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - R134a vap BP
     - Source
     - Temp. effective (°C) = -21.000 ; Pression effective (bar) = 1.000
   * - Compresseur BP
     - Compresseur
     - Q_comp(kW) = 32.572 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 24.73
   * - Mélangeur - injection bouteille flash
     - Mélangeur fluides
     - T° sortie (°C) = 5.03 ; Débit mélangé (kg/s) = 2.4119 ; Enthalpie sortie (kJ/kg) = 320.777
   * - Separateur 3.5 bar
     - Ballon de flash
     - Fraction vapeur (-) = 0.5854 ; T° flash (°C) = 5.03 ; Chaleur latente (kW) = 274.926
   * - Compresseur HP
     - Compresseur
     - Q_comp(kW) = 45.159 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 56.17
   * - Condenseur 12 bar
     - Condenseur
     - Q_cond (kW) = 257.795 ; Tcond(°C) = 46.31
   * - Detente HP -> 3.5 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = 5.03
   * - Detente BP -> 1 bar
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -26.36
   * - Evaporateur
     - Evaporateur
     - Q_evap (kW) = 179.777 ; Tevap(°C) = -26.36
   * - Retour detente HP (controle de coupure)
     - Sortie
     - Température (°C) = 5.0 °C ; Pression (bar) = 3.500 bar ; Débit (kg/h) = 5082.904 kg/h
   * - Sortie evaporateur
     - Sortie
     - Température (°C) = -21.4 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 3600.000 kg/h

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
