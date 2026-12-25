.. _scene_transfert_d_eau_entre_deux_bacs_aspen_plus_al_malah_2017_ch_8:

Transfert d'eau entre deux bacs (Aspen Plus, Al-Malah 2017 ch. 8)
=================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_transfert_d_eau_entre_deux_bacs_aspen_plus_al_malah_2017_ch_8.svg
   :alt: Scène Transfert d'eau entre deux bacs (Aspen Plus, Al-Malah 2017 ch. 8)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** eau 10 000 kg/h, 25 °C, 2 atm ; vanne Cv 103 ; 1 km de 2,5 in 40S ; pompe à 3 bar

**Nœuds employés** (9 nœuds, 9 liaisons) : Vanne générique (Kv) ×2, Source, Tuyau droit, Pompe, Sortie, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Transfert d'eau entre deux bacs (Aspen Plus, Al-Malah 2017 ch. 8)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** vitesse dans le tube (m/s) : **0,9019** (publié : 0,9019) ; Reynolds (propriétés STEAMNBS contre IAPWS-95) : 63 366 (publié : 63 331) ; perte de charge du tube 1 (Pa) : 149 698 (publié : 148 905). Sur les 9 grandeurs comparées ci-dessous, le plus grand écart est de 1,7 % (NPSH disponible (m)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - VALVE-1 (papillon, Cv 103 à 50 %)
     - Vanne générique (Kv)
     - Perte de charge (Pa) = 1264.43 ; Pression sortie (bar) = 2.0139 ; Débit (m³/h) = 10.029
   * - PIPE-1 (2,5 in 40S, L équivalente Aspen)
     - Tuyau droit
     - Vitesse (m/s) = 0.9019 ; Reynolds (-) = 63366 ; Perte de charge (Pa) = 149698.41
   * - VALVE-2 (bille, Kv déduit)
     - Vanne générique (Kv)
     - Perte de charge (Pa) = 2348.44 ; Pression sortie (bar) = 0.4934 ; Débit (m³/h) = 10.030
   * - PUMP
     - Pompe
     - P refoulement (bar) = 3.0000 ; HMT (m) = 25.63 ; Débit de fonctionnement (m³/h) = 10.029
   * - Référence
     - Libelle
     - Texte = Al-Malah 2017, Aspen Plus: Chemical Engineering Applications, ch. 8 p. 229-245 ; Aspen (STEAMNBS) : tube 1,48905 bar, Re 63 330,7 ; vanne 1 2,01382 bar, blocage 0,651329 ; ; pompe NPSH disp. 4,80222 m, HMT 25,5558 m, 1,65186 kW (rendement Aspen 0,421437 saisi).
   * - Sortie : PUMP
     - Capteur
     - 25.0 °C
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - PUMP, puissance à l'arbre : 1.66 kW ; VALVE-1 (papillon, Cv 103 à 50 %), débit max admissible : 104.6 m³/h ; PIPE-1 (2,5 in 40S, L équivalente Aspen), reynolds : 63366 ; PUMP, HMT : 25.6 m ; PUMP, NPSH disponible : 4.72 m ; PIPE-1 (2,5 in 40S, L équivalente Aspen), vitesse : 0.902 m/s ; PIPE-1 (2,5 in 40S, L équivalente Aspen), perte de charge : 149698 Pa ; VALVE-1 (papillon, Cv 103 à 50 %), perte de charge : 1264 Pa ; Valeurs = 1.66 ; 104.6 ; 63366 ; 25.6 ; 4.72 ; 0.902 ; 149698 ; 1264 ; Source = Pompe, Vanne générique (Kv), Tuyau droit

Validation : ch. 8, Fig. 8.13-8.17 p. 237-240
---------------------------------------------

**Source.** K. I. M. Al-Malah, *Aspen Plus: Chemical Engineering Applications*, 1re (Wiley), 2017 — ch. 8, Fig. 8.13-8.17 p. 237-240 (clé de registre ``al_malah_2017``).

**L'exemple publié.** eau 10 000 kg/h, 25 °C, 2 atm ; vanne Cv 103 ; 1 km de 2,5 in 40S ; pompe à 3 bar

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - vitesse dans le tube (m/s)
     - 0,9019
     - **0,9019**
     - **+0,00 %**
     - ± 0,1 %
   * - Reynolds (propriétés STEAMNBS contre IAPWS-95)
     - 63 331
     - **63 366**
     - **+0,06 %**
     - ± 0,2 %
   * - perte de charge du tube 1 (Pa)
     - 148 905
     - **149 698**
     - **+0,53 %**
     - ± 0,8 %
   * - pression aval de la vanne 1 (bar)
     - 2,014
     - **2,014**
     - **+0,00 %**
     - ± 0,0002
   * - perte de charge de la vanne 1 (Pa)
     - 1 268
     - **1 264**
     - **−0,31 %**
     - ± 0,6 %
   * - pression aval de blocage de la vanne 1 (bar), IEC 60534-2-1
     - 0,6513
     - **0,6513**
     - **+0,00 %**
     - ± 0,0002
   * - HMT (m)
     - 25,56
     - **25,63**
     - **+0,29 %**
     - ± 0,6 %
   * - NPSH disponible (m)
     - 4,802
     - **4,720**
     - **−1,71 %**
     - ± 0,1000
   * - puissance à l'arbre (kW), rendement d'Aspen saisi
     - 1,652
     - **1,657**
     - **+0,31 %**
     - ± 0,6 %

**Écart connu du modèle, déclaré.** Tube : ΔP +0,53 % (frottement de Colebrook contre celui d'Aspen, propriétés IAPWS-95 contre STEAMNBS) ; la longueur équivalente des raccords (25,11 m) est celle d'Aspen, imposée. Vanne 2 : Kv déduit du cas de base (non imprimé). Rendement de pompe : corrélation interne d'Aspen non publiée, valeur saisie. NPSH disponible −0,08 m, conséquence du ΔP du tube.

**Conclusion.** Relevé du 2026-12-25 : les **9 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
