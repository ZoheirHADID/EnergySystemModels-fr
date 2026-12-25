.. _scene_froid_six_fluides_r_134a_10_kw_meunier_2010_tab_7_1:

Froid - six fluides R-134a 10 kW (Meunier 2010 tab. 7.1)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_six_fluides_r_134a_10_kw_meunier_2010_tab_7_1.svg
   :alt: Scène Froid - six fluides R-134a 10 kW (Meunier 2010 tab. 7.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-134a, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

**Nœuds employés** (31 nœuds, 34 liaisons) : Capteur ×12, Bouclage (recyclage) ×3, Compresseur ×3, Condenseur ×3, Détendeur ×3, Evaporateur ×3, Afficheur multi-signaux ×3, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - six fluides R-134a 10 kW (Meunier 2010 tab. 7.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** R-134a à 3 bar : Δh0 (kJ/kg) : **168,9** (publié : 168,9) ; R-134a à 3 bar : v1 (dm3/kg) : 69,45 (publié : 69,45) ; R-134a à 3 bar : débit aspiré (m3/h) : 14,80 (publié : 14,80). Sur les 14 grandeurs comparées ci-dessous, le plus grand écart est de 0,13 % (R-134a à 1,6 bar : taux de compression).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Compresseur 3 bar
     - Capteur
     - 38.4 °C ; 7.70 bar
   * - Sortie : Condenseur 3 bar
     - Capteur
     - 25.0 °C ; 7.70 bar
   * - Sortie : Détendeur 3 bar
     - Capteur
     - 0.7 °C ; 3.00 bar
   * - Sortie : Évaporateur 3 bar
     - Capteur
     - 5.7 °C ; 3.00 bar
   * - Sortie : Compresseur 1,6 bar
     - Capteur
     - 41.6 °C ; 7.70 bar
   * - Sortie : Condenseur 1,6 bar
     - Capteur
     - 25.0 °C ; 7.70 bar
   * - Sortie : Détendeur 1,6 bar
     - Capteur
     - -15.6 °C ; 1.60 bar
   * - Sortie : Évaporateur 1,6 bar
     - Capteur
     - -10.6 °C ; 1.60 bar
   * - Sortie : Compresseur 1 bar
     - Capteur
     - 44.7 °C ; 7.70 bar
   * - Sortie : Condenseur 1 bar
     - Capteur
     - 25.0 °C ; 7.70 bar
   * - Sortie : Détendeur 1 bar
     - Capteur
     - -26.4 °C ; 1.00 bar
   * - Sortie : Évaporateur 1 bar
     - Capteur
     - -21.4 °C ; 1.00 bar

Validation : ch. 7, tableau 7.1 p. 183-184
------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 7, tableau 7.1 p. 183-184 (clé de registre ``meunier_2010``).

**L'exemple publié.** R-134a, cycle parfait 10 kW, condensation 30 °C, évaporation 3 / 1,6 / 1 bar, surchauffe et sous-refroidissement 5 K

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - R-134a à 3 bar : Δh0 (kJ/kg)
     - 168,9
     - **168,9**
     - **+0,02 %**
     - ± 0,05 %
   * - R-134a à 3 bar : v1 (dm3/kg)
     - 69,45
     - **69,45**
     - **+0,00 %**
     - ± 0,1 %
   * - R-134a à 3 bar : débit aspiré (m3/h)
     - 14,80
     - **14,80**
     - **+0,01 %**
     - ± 0,5 %
   * - R-134a à 3 bar : T2is (°C)
     - 38,40
     - **38,36**
     - **−0,10 %**
     - ± 0,1000
   * - R-134a à 3 bar : taux de compression
     - 2,570
     - **2,567**
     - **−0,10 %**
     - ± 0,0200
   * - R-134a à 1,6 bar : Δh0 (kJ/kg)
     - 158,9
     - **158,9**
     - **−0,02 %**
     - ± 0,05 %
   * - R-134a à 1,6 bar : v1 (dm3/kg)
     - 126,5
     - **126,5**
     - **+0,00 %**
     - ± 0,1 %
   * - R-134a à 1,6 bar : débit aspiré (m3/h)
     - 28,70
     - **28,66**
     - **−0,13 %**
     - ± 0,5 %
   * - R-134a à 1,6 bar : T2is (°C)
     - 41,60
     - **41,60**
     - **+0,01 %**
     - ± 0,1000
   * - R-134a à 1,6 bar : taux de compression
     - 4,820
     - **4,814**
     - **−0,13 %**
     - ± 0,0200
   * - R-134a à 1 bar : v1 (dm3/kg)
     - 197,2
     - **197,2**
     - **−0,02 %**
     - ± 0,1 %
   * - R-134a à 1 bar : débit aspiré (m3/h)
     - 46,70
     - **46,69**
     - **−0,02 %**
     - ± 0,5 %
   * - R-134a à 1 bar : T2is (°C)
     - 44,70
     - **44,67**
     - **−0,07 %**
     - ± 0,1000
   * - R-134a à 1 bar : taux de compression
     - 7,710
     - **7,702**
     - **−0,10 %**
     - ± 0,0200

**Écart connu du modèle, déclaré.** Coquilles du livre, non contrôlées : la colonne des débits (65,36 g/s à 3 bar) ne vaut pas 10 kW / Δh0 (59,2 g/s), alors que les débits volumiques publiés le valent ; Δh0 à 1 bar 158,0 publié pour 152,0 recalculé (le débit aspiré 46,7 m3/h publié correspond à 152,0).

**Conclusion.** Relevé du 2026-12-25 : les **14 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
