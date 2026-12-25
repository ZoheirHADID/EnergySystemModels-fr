.. _scene_reducteur_de_pression_et_buses:

Reducteur de pression et buses
==============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_reducteur_de_pression_et_buses.svg
   :alt: Scène Reducteur de pression et buses
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un réseau à 6 bar ramené à 3,5 bar par un réducteur de pression aval, qui alimente deux buses : l'une libre, l'autre derrière un limiteur de débit.

**Nœuds employés** (13 nœuds, 17 liaisons) : Tuyau droit ×3, Capteur ×3, Émetteur (buse, sprinkler, fuite) ×2, Source, Réducteur de pression aval (PRV), Té divergent, Limiteur de débit (FCV), Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Regulation > Reducteur de pression et buses**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le réducteur ramène le réseau à **3,50 bar** (régime : régule (consigne tenue)) et laisse passer 9,07 m³/h. La buse A, libre, débite 6,07 m³/h sous 2,61 bar ; la buse B est tenue par le limiteur à 3,00 m³/h, qui absorbe 2,06 bar. Un émetteur (buse, sprinkler, fuite) débite selon la pression qu'il reçoit : Q = K·√P.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Tuyau DN50 - 30 m
     - Tuyau droit
     - Vitesse (m/s) = 1.2829 ; Reynolds (-) = 63951 ; Perte de charge (Pa) = 11427.64
   * - Réducteur de pression 3,5 bar
     - Réducteur de pression aval (PRV)
     - Perte de charge absorbée (Pa) = 238572.36 ; P sortie (bar) = 3.5000 ; Débit (m³/h) = 9.0681
   * - P aval réducteur
     - Capteur
     - 3.5 bar
   * - Collecteur
     - Té divergent
     - Débit sortie straight (kg/s) = 1.6829
   * - Antenne A DN25
     - Tuyau droit
     - Vitesse (m/s) = 3.4338 ; Reynolds (-) = 85588 ; Perte de charge (Pa) = 88920.80
   * - Buse A (K 80)
     - Émetteur (buse, sprinkler, fuite)
     - Débit rejeté (m³/h) = 6.0681 ; Pression à la buse (bar) = 2.6114
   * - Antenne B DN25
     - Tuyau droit
     - Vitesse (m/s) = 1.6977 ; Reynolds (-) = 42314 ; Perte de charge (Pa) = 23197.07
   * - Limiteur 3 m³/h
     - Limiteur de débit (FCV)
     - Perte de charge absorbée (Pa) = 205725.78 ; P sortie (bar) = 1.2023 ; Débit (m³/h) = 3.0000
   * - Buse B (K 115)
     - Émetteur (buse, sprinkler, fuite)
     - Débit rejeté (m³/h) = 3.0000 ; Pression à la buse (bar) = 1.2023
   * - Q buse A
     - Capteur
     - 6.1 m³/h
   * - Q buse B
     - Capteur
     - 3.0 m³/h
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Réducteur de pression 3,5 bar, débit : 9.07 m³/h ; Buse A (K 80), débit rejeté : 6.07 m³/h ; Collecteur, débit sortie directe : 1.68 kg/s ; Antenne A DN25, reynolds : 85588 ; Tuyau DN50 - 30 m, reynolds : 63951 ; Antenne B DN25, reynolds : 42314 ; Antenne A DN25, vitesse : 3.43 m/s ; Antenne B DN25, vitesse : 1.70 m/s ; Valeurs = 9.07 ; 6.07 ; 1.68 ; 85588 ; 63951 ; 42314 ; 3.43 ; 1.70 ; Source = Réducteur de pression aval (PRV), Émetteur (buse, sprinkler, fuite), Té divergent, Tuyau droit, Tuyau droit, Tuyau droit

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
