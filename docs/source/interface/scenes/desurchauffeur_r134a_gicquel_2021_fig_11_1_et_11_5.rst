.. _scene_desurchauffeur_r134a_gicquel_2021_fig_11_1_et_11_5:

Desurchauffeur R134a (Gicquel 2021 fig. 11.1 et 11.5)
=====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_desurchauffeur_r134a_gicquel_2021_fig_11_1_et_11_5.svg
   :alt: Scène Desurchauffeur R134a (Gicquel 2021 fig. 11.1 et 11.5)
   :align: center
   :width: 585px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R134a 12 bar, 73,7 °C (1 kg/s) et 55,36 °C (1,41 kg/s)

**Nœuds employés** (9 nœuds, 6 liaisons) : Source ×2, Désurchauffeur ×2, Capteur ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Desurchauffeur R134a (Gicquel 2021 fig. 11.1 et 11.5)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** température de saturation à 12 bar (°C) : **46,31** (publié : 46,33) ; chaleur de désurchauffe (kW), fig. 11.1 : 30,72 (publié : 30,97) ; chaleur de désurchauffe (kW), fig. 11.5 : 14,86 (publié : 15,16).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - R134a 12 bar, 73.7 °C (fig. 11.1)
     - Source
     - Temp. effective (°C) = 73.700 ; Pression effective (bar) = 12.000
   * - Désurchauffeur fig. 11.1
     - Désurchauffeur
     - Qdesu (kW) = 30.720 ; Tcond(°C) = 46.31
   * - R134a 12 bar, 55.36 °C (fig. 11.5)
     - Source
     - Temp. effective (°C) = 55.360 ; Pression effective (bar) = 12.000
   * - Désurchauffeur fig. 11.5
     - Désurchauffeur
     - Qdesu (kW) = 14.859 ; Tcond(°C) = 46.31
   * - Référence
     - Libelle
     - Texte = Gicquel, Energy Systems, 2e éd. (2021), ch. 11, Fig. 11.1 p. 288 et Fig. 11.5 p. 291 ; R134a à 12 bar ; état 3a publié : 46,33 °C, 422,21 kJ/kg. ; Publié : m dH = -31 kW (1 kg/s, 73,7 °C) et -15 kW (1,41 kg/s, 55,36 °C).
   * - Sortie : Désurchauffeur fig. 11.1
     - Capteur
     - 46.3 °C ; 12.00 bar
   * - Sortie : Désurchauffeur fig. 11.5
     - Capteur
     - 46.3 °C ; 12.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance : 30.7 kW ; Valeurs = 30.7 ; Source = Désurchauffeur
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance : 14.9 kW ; Valeurs = 14.9 ; Source = Désurchauffeur

Validation : ch. 11, Fig. 11.1 p. 288, Fig. 11.5 p. 291
-------------------------------------------------------

**Source.** R. Gicquel, *Energy Systems: A New Approach to Engineering Thermodynamics*, 2e (CRC Press), 2021 — ch. 11, Fig. 11.1 p. 288, Fig. 11.5 p. 291 (clé de registre ``gicquel_2021``).

**L'exemple publié.** R134a 12 bar, 73,7 °C (1 kg/s) et 55,36 °C (1,41 kg/s)

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - température de saturation à 12 bar (°C)
     - 46,33
     - **46,31**
     - **−0,04 %**
     - ± 0,0300
   * - chaleur de désurchauffe (kW), fig. 11.1
     - 30,97
     - **30,72**
     - **−0,81 %**
     - ± 1 %
   * - chaleur de désurchauffe (kW), fig. 11.5
     - 15,16
     - **14,86**
     - **−1,99 %**
     - ± 2,5 %

**Écart connu du modèle, déclaré.** Qdesurch -0,8 % et -2,0 % : enthalpies de vapeur surchauffée de Thermoptim 0,2 à 0,4 kJ/kg au-dessus de CoolProp à la même (P, T).

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
