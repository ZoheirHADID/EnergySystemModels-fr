.. _scene_vannes_2_voies_debit_variable:

Vannes 2 voies - debit variable
===============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_vannes_2_voies_debit_variable.svg
   :alt: Scène Vannes 2 voies - debit variable
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un réseau à débit variable : trois terminaux régulés par vanne 2 voies, chacun avec sa vanne d'équilibrage.

**Nœuds employés** (26 nœuds, 31 liaisons) : Tuyau droit ×6, Capteur ×6, Vanne générique (Kv) ×3, Vanne TA ×3, Té divergent ×2, Té convergent ×2, Source, Pompe, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Regulation > Vannes 2 voies - debit variable**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Trois terminaux à vanne 2 voies ouvertes différemment : 13,5, 4,2 et 1,5 m³/h. La pompe réseau fournit la somme : 19,22 m³/h sous 28,3 m de HMT. En fermant une vanne (double-clic, onglet *Configuration*), on voit le débit total baisser et la pression monter.

**Pourquoi le débit total chute.** Chaque vanne 2 voies est une résistance variable : en se fermant, elle diminue son Kv effectif, le débit de son terminal baisse, et comme rien ne le dérive ailleurs, le débit total de la pompe baisse aussi. La pompe remonte alors sur sa courbe : sa HMT augmente et les terminaux restés ouverts reçoivent un peu plus de pression, donc un peu plus de débit. C'est le principe du réseau à **débit variable**, celui qui permet de réduire la vitesse de la pompe quand la demande baisse.

**Paramètres à changer.** Dans chaque *Vanne générique (Kv)* : l'« Ouverture (%) », le « Coefficient Kv max » et la « Courbe d'ouverture » (logarithmique ou linéaire) ; un régulateur peut piloter l'ouverture par la socket de signal (le champ se grise alors). Dans les *Vannes TA* : la position de réglage, qui fixe la part de pression de chaque terminal (:doc:`../../004-hydraulic/TA_valve`). Dans la *Pompe* : sa courbe ou sa fréquence (:doc:`../../002-thermodynamic_cycles/pompe`).

**Pièges.** Une vanne réglée à 0 % n'est pas étanche dans le modèle (le Kv vaut 0,1 % du Kvs). La loi d'ouverture par défaut n'a pas de source : pour juger l'autorité d'une vanne, chargez la caractéristique du constructeur. Le ζ exporté en mode « historique » est faux dès qu'on change le Kv max ; la perte de charge, elle, est juste. Détails et signaux publiés (``Q_m3_h``, ``delta_P``, ``ouverture`` en fraction) : :doc:`../../004-hydraulic/vanne_generique`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe réseau
     - Pompe
     - P refoulement (bar) = 4.7712 ; Puissance à l'arbre (kW) = 2.069 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Q terminal 1
     - Capteur
     - 13.5 m³/h
   * - Q terminal 2
     - Capteur
     - 4.2 m³/h
   * - Q terminal 3
     - Capteur
     - 1.5 m³/h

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
