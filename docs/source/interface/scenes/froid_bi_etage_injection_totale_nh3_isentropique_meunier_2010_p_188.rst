.. _scene_froid_bi_etage_injection_totale_nh3_isentropique_meunier_2010_p_188:

Froid - bi-etage injection totale NH3 isentropique (Meunier 2010 p. 188)
========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_bi_etage_injection_totale_nh3_isentropique_meunier_2010_p_188.svg
   :alt: Scène Froid - bi-etage injection totale NH3 isentropique (Meunier 2010 p. 188)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** bi-étagé à injection totale R-717, -30 / +30 °C, pression intermédiaire 4,1 bar, rendement 1 par étage

**Nœuds employés** (20 nœuds, 20 liaisons) : Capteur ×9, Bouclage (recyclage) ×2, Détendeur ×2, Compresseur ×2, Condenseur, Mélangeur fluides, Ballon de flash, Evaporateur, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - bi-etage injection totale NH3 isentropique (Meunier 2010 p. 188)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** COP du bi-étagé : **3,549** (publié : 3,550) ; taux de compression BP : 3,435 (publié : 3,430) ; taux de compression HP : 2,845 (publié : 2,850). Sur les 4 grandeurs comparées ci-dessous, le plus grand écart est de 0,17 % (taux de compression HP).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage - Refoulement HP
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 1 ; Statut = convergé
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 1575.267 ; Tcond(°C) = 30.00
   * - Détendeur HP
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -1.22
   * - Bouclage - Aspiration BP
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 1 ; Statut = convergé
   * - Compresseur BP
     - Compresseur
     - Q_comp(kW) = 164.568 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 50.69
   * - Mélangeur - barbotage BP
     - Mélangeur fluides
     - T° sortie (°C) = -1.22 ; Débit mélangé (kg/s) = 2.2455 ; Enthalpie sortie (kJ/kg) = 1042.283
   * - Bouteille intermédiaire
     - Ballon de flash
     - Fraction vapeur (-) = 0.5547 ; T° flash (°C) = -1.22 ; Chaleur latente (kW) = 1576.865
   * - Compresseur HP
     - Compresseur
     - Q_comp(kW) = 181.746 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 71.90
   * - Détendeur BP
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -30.00
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 1228.953 ; Tevap(°C) = -30.00
   * - Référence
     - Libelle
     - Texte = Meunier, Rivet et al., Froid industriel, 2e éd. (Dunod 2010), § 7.1.2, fig. 7.4-7.7 p. 186-189 ; Bi-étagé à injection totale, R-717, -30 / +30 °C, pression intermédiaire 4,1 bar, ; vapeur et liquide saturés, rendement 1 par étage. Publié : COP 3.55 ; ; taux 3,43 / 2,85 ; refoulement isentropique HP 72 °C.
   * - Sortie : Condenseur
     - Capteur
     - 30.0 °C ; 11.67 bar
   * - Sortie : Détendeur HP
     - Capteur
     - -1.2 °C ; 4.10 bar
   * - Sortie : Compresseur BP
     - Capteur
     - 50.7 °C ; 4.10 bar
   * - …
     - 
     - 6 autres nœuds non reproduits

Validation : ch. 7, § 7.1.2, exemple p. 188-189
-----------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 7, § 7.1.2, exemple p. 188-189 (clé de registre ``meunier_2010``).

**L'exemple publié.** bi-étagé à injection totale R-717, -30 / +30 °C, pression intermédiaire 4,1 bar, rendement 1 par étage

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - COP du bi-étagé
     - 3,550
     - **3,549**
     - **−0,04 %**
     - ± 0,0100
   * - taux de compression BP
     - 3,430
     - **3,435**
     - **+0,13 %**
     - ± 0,0100
   * - taux de compression HP
     - 2,850
     - **2,845**
     - **−0,17 %**
     - ± 0,0100
   * - refoulement isentropique HP (°C)
     - 72,00
     - **71,90**
     - **−0,14 %**
     - ± 0,5000

**Écart connu du modèle, déclaré.** CoolProp : COP 3,549 (η = 1) et 2,908 (η = 0,83, désurchauffe du refoulement BP réel dans la bouteille, comme la formule du livre) ; T refoulement HP 71,90 °C. Les COP isentropiques par étage du livre (BP 7,67, HP 7,47) sont inversés : CoolProp donne BP 7,47 et HP 7,67 ; non contrôlés.

**Conclusion.** Relevé du 2026-12-24 : les **4 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
