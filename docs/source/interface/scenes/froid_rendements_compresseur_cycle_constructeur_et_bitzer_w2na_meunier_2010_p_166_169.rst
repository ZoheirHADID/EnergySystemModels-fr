.. _scene_froid_rendements_compresseur_cycle_constructeur_et_bitzer_w2na_meunier_2010_p_166_169:

Froid - rendements compresseur, cycle constructeur et Bitzer W2NA (Meunier 2010 p. 166-169)
===========================================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_rendements_compresseur_cycle_constructeur_et_bitzer_w2na_meunier_2010_p_166_169.svg
   :alt: Scène Froid - rendements compresseur, cycle constructeur et Bitzer W2NA (Meunier 2010 p. 166-169)
   :align: center
   :width: 535px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-134a −10 / 40 °C (constructeur, aspiration 25 °C ; utilisateur, surchauffe 8 K) et NH3 0 / 50 °C (Bitzer W2NA, 28 m3/h, 6,50 kW arbre) : débits aspirés, rendements volumétrique et effectif

**Nœuds employés** (16 nœuds, 15 liaisons) : Bouclage (recyclage) ×3, Compresseur ×3, Condenseur ×3, Détendeur ×3, Evaporateur ×3, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - rendements compresseur, cycle constructeur et Bitzer W2NA (Meunier 2010 p. 166-169)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** constructeur : Δh0 (kJ/kg) : **166,2** (publié : 166,2) ; constructeur : débit aspiré (kg/s) : 0,0878 (publié : 0,0880) ; constructeur : v1 (dm3/kg) : 116,1 (publié : 116,1). Sur les 18 grandeurs comparées ci-dessous, le plus grand écart est de 0,79 % (W2NA : rendement volumétrique).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage - constructeur
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur - constructeur
     - Compresseur
     - Q_comp(kW) = 3.490 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 80.24
   * - Condenseur - constructeur
     - Condenseur
     - Q_cond (kW) = 18.080 ; Tcond(°C) = 40.00
   * - Détendeur - constructeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -10.00
   * - Évaporateur - constructeur
     - Evaporateur
     - Q_evap (kW) = 14.590 ; Tevap(°C) = -10.00
   * - Bouclage - utilisateur
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur - utilisateur
     - Compresseur
     - Q_comp(kW) = 3.586 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 53.89
   * - Condenseur - utilisateur
     - Condenseur
     - Q_cond (kW) = 18.145 ; Tcond(°C) = 40.00
   * - Détendeur - utilisateur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -10.00
   * - Évaporateur - utilisateur
     - Evaporateur
     - Q_evap (kW) = 14.558 ; Tevap(°C) = -10.00
   * - Bouclage - Bitzer W2NA
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur - Bitzer W2NA
     - Compresseur
     - Q_comp(kW) = 5.119 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 129.69
   * - Condenseur - Bitzer W2NA
     - Condenseur
     - Q_cond (kW) = 27.319 ; Tcond(°C) = 50.00
   * - Détendeur - Bitzer W2NA
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -0.00
   * - …
     - 
     - 2 autres nœuds non reproduits

Validation : ch. 6, § 6.2.1-6.2.2, tableaux 6.1-6.4 p. 166-169
--------------------------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 6, § 6.2.1-6.2.2, tableaux 6.1-6.4 p. 166-169 (clé de registre ``meunier_2010``).

**L'exemple publié.** R-134a −10 / 40 °C (constructeur, aspiration 25 °C ; utilisateur, surchauffe 8 K) et NH3 0 / 50 °C (Bitzer W2NA, 28 m3/h, 6,50 kW arbre) : débits aspirés, rendements volumétrique et effectif

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - constructeur : Δh0 (kJ/kg)
     - 166,2
     - **166,2**
     - **+0,03 %**
     - ± 0,2 %
   * - constructeur : débit aspiré (kg/s)
     - 0,0880
     - **0,0878**
     - **−0,27 %**
     - ± 0,0005
   * - constructeur : v1 (dm3/kg)
     - 116,1
     - **116,1**
     - **+0,00 %**
     - ± 0,1 %
   * - constructeur : débit volumique (dm3/s)
     - 10,20
     - **10,19**
     - **−0,10 %**
     - ± 0,0500
   * - constructeur : wis (kJ/kg)
     - 39,80
     - **39,77**
     - **−0,08 %**
     - ± 0,3 %
   * - constructeur : T2is (°C)
     - 80,20
     - **80,24**
     - **+0,06 %**
     - ± 0,1000
   * - utilisateur : Δh0 (kJ/kg)
     - 143,0
     - **143,1**
     - **+0,05 %**
     - ± 0,2 %
   * - utilisateur : débit aspiré (kg/s)
     - 0,1018
     - **0,1018**
     - **−0,04 %**
     - ± 0,0005
   * - utilisateur : v1 (dm3/kg)
     - 103,5
     - **103,5**
     - **+0,01 %**
     - ± 0,1 %
   * - utilisateur : débit volumique (dm3/s)
     - 10,50
     - **10,53**
     - **+0,32 %**
     - ± 0,0500
   * - W2NA : Δh0 (kJ/kg)
     - 1 052
     - **1 048**
     - **−0,46 %**
     - ± 0,6 %
   * - W2NA : débit aspiré (kg/s)
     - 0,0211
     - **0,0212**
     - **+0,48 %**
     - ± 0,6 %
   * - W2NA : v1 (dm3/kg)
     - 303,0
     - **303,3**
     - **+0,11 %**
     - ± 0,2 %
   * - W2NA : débit volumique (m3/h)
     - 23,00
     - **23,14**
     - **+0,61 %**
     - ± 0,2000
   * - W2NA : rendement volumétrique
     - 0,8200
     - **0,8264**
     - **+0,79 %**
     - ± 0,0100
   * - W2NA : wis (kJ/kg)
     - 241,6
     - **241,6**
     - **−0,02 %**
     - ± 0,1 %
   * - W2NA : T2is (°C)
     - 129,1
     - **129,7**
     - **+0,48 %**
     - ± 0,7000
   * - W2NA : rendement effectif
     - 0,7840
     - **0,7876**
     - **+0,46 %**
     - ± 0,0050

**Écart connu du modèle, déclaré.** NH3 : Δh0 1 047,6 kJ/kg pour 1 052,44 (−0,46 %, h du liquide à 50 °C du livre), d'où débit +0,5 %, ηv 0,826 pour 0,82 et ηeff 0,788 pour 0,784 ; T2is 129,69 °C pour 129,07 (REFPROP dans le livre). Non contrôlé : « 36,2 m3/h » p. 166, incohérent avec 10,2 dm3/s (= 36,7 m3/h).

**Conclusion.** Relevé du 2026-12-24 : les **18 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
