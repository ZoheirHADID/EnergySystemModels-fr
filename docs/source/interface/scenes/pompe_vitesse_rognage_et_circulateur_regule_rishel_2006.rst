.. _scene_pompe_vitesse_rognage_et_circulateur_regule_rishel_2006:

Pompe - vitesse, rognage et circulateur regule (Rishel 2006)
============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pompe_vitesse_rognage_et_circulateur_regule_rishel_2006.svg
   :alt: Scène Pompe - vitesse, rognage et circulateur regule (Rishel 2006)
   :align: center
   :width: 578px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 800 gpm à 85 ft ; circulateur à 900 gpm

**Nœuds employés** (8 nœuds, 5 liaisons) : Adaptation de pompe (vitesse ou rognage) ×2, Afficheur multi-signaux ×2, Source_P_h, Circulateur à pression régulée, Libelle, Capteur.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Pompe - vitesse, rognage et circulateur regule (Rishel 2006)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** vitesse (tr/min) : **1 598** (publié : 1 593) ; roue (m) : 0,2293 (publié : 0,2286) ; hauteur (m) : 9,363 (publié : 9,357). Sur les 4 grandeurs comparées ci-dessous, le plus grand écart est de 1,1 % (puissance (W)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Vitesse réduite (p. 603)
     - Adaptation de pompe (vitesse ou rognage)
     - Débit sans réglage (m3/h) = 207.13 ; HMT sans réglage (m) = 31.506 ; Débit du point homologue (m3/h) = 201.27
   * - Roue rognée (p. 603)
     - Adaptation de pompe (vitesse ou rognage)
     - Débit sans réglage (m3/h) = 207.13 ; HMT sans réglage (m) = 31.506 ; Débit du point homologue (m3/h) = 201.27
   * - Circulateur régulé (table 10.1)
     - Circulateur à pression régulée
     - Débit massique (kg/s) = 56.73 ; Débit volumique (m3/h) = 204.39 ; HMT (m) = 9.3627
   * - Référence
     - Libelle
     - Texte = Rishel, Durkin et Kincaid, HVAC Pump Handbook (2006), p. 602-604 : 800 gpm à 85 ft avec une pompe ; de 1770 tr/min, roue 10 in. Publié : 1593 tr/min, ou roue de 9,0 in (similitude seule). ; Table 10.1 p. 285, 900 gpm par pompe. Publié : 30,7 ft, 1001 tr/min, 8,2 hp.
   * - Sortie : Circulateur régulé (table 10.1)
     - Capteur
     - 15.0 °C ; 3.92 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Vitesse réduite (p. 603), puissance hydraulique : 12.8 kW ; Vitesse réduite (p. 603), débit sans réglage : 207.1 m³/h ; Vitesse réduite (p. 603), débit du point homologue : 201.3 m³/h ; Vitesse réduite (p. 603), vitesse retenue : 1598 tr/min ; Roue rognée (p. 603), diamètre de roue retenu : 0.229 m ; Valeurs = 12.8 ; 207.1 ; 201.3 ; 1598 ; 0.229 ; Source = Adaptation de pompe (vitesse ou rognage), Adaptation de pompe (vitesse ou rognage)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement hydraulique : 86.1 % ; Puissance à l'arbre : 6050 W ; Puissance hydraulique : 5209 W ; Débit volumique : 204.4 m³/h ; Débit massique : 56.7 kg/s ; HMT : 9.36 m ; Valeurs = 86.1 ; 6050 ; 5209 ; 204.4 ; 56.7 ; 9.36 ; Source = Circulateur à pression régulée

Validation : p. 602-604 et table 10.1 p. 285
--------------------------------------------

**Source.** J. B. Rishel, T. H. Durkin, B. L. Kincaid, *HVAC Pump Handbook*, McGraw-Hill, 2006 — p. 602-604 et table 10.1 p. 285 (clé de registre ``rishel_2006``).

**L'exemple publié.** 800 gpm à 85 ft ; circulateur à 900 gpm

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - vitesse (tr/min)
     - 1 593
     - **1 598**
     - **+0,31 %**
     - ± 0,4 %
   * - roue (m)
     - 0,2286
     - **0,2293**
     - **+0,31 %**
     - ± 0,0010
   * - hauteur (m)
     - 9,357
     - **9,363**
     - **+0,06 %**
     - ± 0,0200
   * - puissance (W)
     - 6 115
     - **6 050**
     - **−1,06 %**
     - ± 3 %

**Conclusion.** Relevé du 2026-12-25 : les **4 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
