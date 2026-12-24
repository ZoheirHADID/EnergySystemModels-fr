.. _scene_froid_echangeur_liquide_vapeur_r_717_meunier_2010_tab_4_6:

Froid - echangeur liquide-vapeur R-717 (Meunier 2010 tab. 4.6)
==============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_echangeur_liquide_vapeur_r_717_meunier_2010_tab_4_6.svg
   :alt: Scène Froid - echangeur liquide-vapeur R-717 (Meunier 2010 tab. 4.6)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-717, évaporation -10 °C, condensation 40 °C, compression isentropique, avec et sans échangeur liquide-vapeur idéal

**Nœuds employés** (13 nœuds, 13 liaisons) : Bouclage (recyclage) ×3, Compresseur ×2, Condenseur ×2, Détendeur ×2, Evaporateur ×2, Évapocondenseur, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - echangeur liquide-vapeur R-717 (Meunier 2010 tab. 4.6)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** COP sans échangeur interne : **4,282** (publié : 4,290) ; COP avec échangeur interne : 3,902 (publié : 3,900).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 247.516 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 112.35
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 1307.344 ; Tcond(°C) = 40.00
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -10.00
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 1059.828 ; Tevap(°C) = -10.00
   * - Bouclage (échangeur interne)
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Échangeur interne
     - Évapocondenseur
     - Puissance (kW) = 118.949 ; T° sortie chaud (°C) = 15.23 ; T° sortie froid (°C) = 40.00
   * - Compresseur (échangeur interne)
     - Compresseur
     - Q_comp(kW) = 302.081 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 180.63
   * - Condenseur (échangeur interne)
     - Condenseur
     - Q_cond (kW) = 1480.858 ; Tcond(°C) = 40.00
   * - Détendeur (échangeur interne)
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -10.00
   * - Évaporateur (échangeur interne)
     - Evaporateur
     - Q_evap (kW) = 1178.777 ; Tevap(°C) = -10.00
   * - Bouclage liquide (échangeur interne)
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Référence
     - Libelle
     - Texte = Meunier, Rivet et al., Froid industriel, 2e éd. (Dunod 2010), tableau 4.6 p. 138-140 ; R-717 : évaporation -10 °C, condensation 40 °C, compression adiabatique réversible. ; En haut sans échangeur interne (COP publié 4.29), en bas avec échangeur ; liquide-vapeur idéal, T1 = T3 = 40 °C (COP publié 3.90).

Validation : ch. 4, tableau 4.6 p. 138-140
------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 4, tableau 4.6 p. 138-140 (clé de registre ``meunier_2010``).

**L'exemple publié.** R-717, évaporation -10 °C, condensation 40 °C, compression isentropique, avec et sans échangeur liquide-vapeur idéal

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - COP sans échangeur interne
     - 4,290
     - **4,282**
     - **−0,19 %**
     - ± 0,0100
   * - COP avec échangeur interne
     - 3,900
     - **3,902**
     - **+0,06 %**
     - ± 0,0100

**Écart connu du modèle, déclaré.** Échangeur idéal rendu par un pincement de 0,001 K (nœud 964). CoolProp : COP 4,257 / 4,029 (R-134a), 3,902 / 4,282 (R-717) ; l'échangeur interne DÉGRADE le COP de l'ammoniac, comme le livre.

**Conclusion.** Relevé du 2026-12-24 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
