.. _scene_absorption_libr_h2o_simple_effet_100_kw_meunier_2010_tab_9_2:

Absorption LiBr-H2O simple effet 100 kW (Meunier 2010 tab. 9.2)
===============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_absorption_libr_h2o_simple_effet_100_kw_meunier_2010_tab_9_2.svg
   :alt: Scène Absorption LiBr-H2O simple effet 100 kW (Meunier 2010 tab. 9.2)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** LiBr-H2O, évaporateur 5 °C, condenseur 30 °C, régénération 75 °C, absorption 30 °C, échangeur de solution 0,65, 100 kW de froid

**Nœuds employés** (11 nœuds, 12 liaisons) : Bouclage solution ×2, Absorbeur, Pompe de solution, Échangeur de solution (SHE), Générateur (désorbeur), Détendeur de solution, Condenseur, Détendeur, Evaporateur, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Absorption LiBr-H2O simple effet 100 kW (Meunier 2010 tab. 9.2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** fraction d'eau, solution diluée (5) : **0,4711** (publié : 0,4707) ; fraction d'eau, solution concentrée (7) : 0,3909 (publié : 0,3881) ; puissance frigorifique (kW) : 99,98 (publié : 100,0). Sur les 6 grandeurs comparées ci-dessous, le plus grand écart est de 2,7 % (débit de solution diluée m6 (kg/s) : t = 7,59 pour 7,4).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Absorbeur
     - Absorbeur
     - Fraction réfrigérant riche (-) = 0.4711 ; Débit solution riche (kg/s) = 0.31829 ; Chaleur absorbeur (kW) = 120.452
   * - Bouclage solution
     - Bouclage solution
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 1 ; Statut = convergé
   * - Bouclage solution pauvre
     - Bouclage solution
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 1 ; Statut = convergé
   * - Pompe solution
     - Pompe de solution
     - Puissance (kW, majorant) = 0.00108 ; Échauffement (K) = 0.0016
   * - Échangeur de solution
     - Échangeur de solution (SHE)
     - T° riche préchauffée (°C) = 52.71 ; T° pauvre refroidie (°C) = 45.76 ; Chaleur échangée (kW) = 15.184
   * - Générateur
     - Générateur (désorbeur)
     - Fraction réfrigérant pauvre (-) = 0.3909 ; Débit réfrigérant (kg/s) = 0.04193 ; Chaleur générateur (kW) = 125.983
   * - Détendeur solution
     - Détendeur de solution
     - T° sortie (°C) = 45.76 ; Écart à l'équilibre aval (K) = 0.47 -- flash NON modélisé
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 105.512 ; Tcond(°C) = 30.00
   * - Détendeur réfrigérant
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = 5.00
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 99.979 ; Tevap(°C) = 5.00
   * - Référence
     - Libelle
     - Texte = Meunier, Rivet et al., Froid industriel, 2e éd. (Dunod 2010), § 9.1 p. 251-252, tableau 9.2 : ; LiBr-H2O simple effet, évaporateur 5 °C, condenseur 30 °C, régénération 75 °C, absorption 30 °C, ; échangeur de solution 0,65, 100 kW. Publié : x 52,93 / 61,19 %, t = 7,4, 0,0419 kg/s de vapeur, ; 0,31 / 0,269 kg/s de solution, Q régénérateur 125,9 kW. Couple : ASHRAE (référence eau à 0 °C).

Validation : ch. 9, § 9.1, tableau 9.2 p. 251-252
-------------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 9, § 9.1, tableau 9.2 p. 251-252 (clé de registre ``meunier_2010``).

**L'exemple publié.** LiBr-H2O, évaporateur 5 °C, condenseur 30 °C, régénération 75 °C, absorption 30 °C, échangeur de solution 0,65, 100 kW de froid

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - fraction d'eau, solution diluée (5)
     - 0,4707
     - **0,4711**
     - **+0,08 %**
     - ± 0,0010
   * - fraction d'eau, solution concentrée (7)
     - 0,3881
     - **0,3909**
     - **+0,72 %**
     - ± 0,0035
   * - puissance frigorifique (kW)
     - 100,0
     - **99,98**
     - **−0,02 %**
     - ± 0,2 %
   * - débit de solution diluée m6 (kg/s) : t = 7,59 pour 7,4
     - 0,3100
     - **0,3183**
     - **+2,67 %**
     - ± 3 %
   * - Q régénérateur (kW)
     - 125,9
     - **126,0**
     - **+0,07 %**
     - ± 1 %
   * - COP
     - 0,7943
     - **0,7936**
     - **−0,09 %**
     - ± 0,0100

**Écart connu du modèle, déclaré.** Équilibre ASHRAE (ch. 30) contre le logiciel du livre : x7 60,91 % pour 61,19 (-0,28 point), h5 65,6 pour 66,35 kJ/kg, h7 185,5 pour 188,6.

**Conclusion.** Relevé du 2026-12-23 : les **6 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
