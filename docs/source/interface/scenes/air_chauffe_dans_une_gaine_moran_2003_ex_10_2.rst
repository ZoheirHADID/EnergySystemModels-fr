.. _scene_air_chauffe_dans_une_gaine_moran_2003_ex_10_2:

Air chauffe dans une gaine (Moran 2003 ex. 10.2)
================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_air_chauffe_dans_une_gaine_moran_2003_ex_10_2.svg
   :alt: Scène Air chauffe dans une gaine (Moran 2003 ex. 10.2)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 150 m3/min d'air à 10 °C, 80 % HR, 1 bar, chauffés à 30 °C

**Nœuds employés** (6 nœuds, 4 liaisons) : Air Supply, Heating Coil, AirOutput, Libelle, Capteur air humide, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Air chauffe dans une gaine (Moran 2003 ex. 10.2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** débit d'air sec (kg/s) : **3,046** (publié : 3,048) ; teneur en eau (g/kg) : 6,171 (publié : 6,160) ; puissance de chauffage (kW) : 61,98 (publié : 61,95).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air 10 °C, 80 % HR, 150 m3/min, 1 bar
     - Air Supply
     - Teneur en eau (g/kg as) = 6.1710 ; Enthalpie (kJ/kg as) = 25.6080 ; Débit d'air sec (kg/s) = 3.04572
   * - Gaine chauffée à 30 °C (Moran 10.2)
     - Heating Coil
     - Qth(kW) = 61.980
   * - Sortie de gaine
     - AirOutput
     - Humidité absolue (g/kg-as) = 6.17 g/kg-as ; Débit (kg/h) = 11032.3 kg/h ; Pression (bar) = 1.000 bar
   * - Référence
     - Libelle
     - Texte = Moran et al., Introduction to Thermal Systems Engineering (2003), § 10.5.2, Example 10.2 ; 150 m3/min d'air à 10 °C et 80 % HR sous 1 bar, chauffés à 30 °C sans apport d'eau. ; Publié : 182,9 kg/min d'air sec, 0,00616 kg/kg, 3 717 kJ/min (61,95 kW), 23,1 % HR en sortie. ; La pression saisie sert à la masse volumique et à l'humidité absolue.
   * - Sortie : Gaine chauffée à 30 °C (Moran 10.2)
     - Capteur air humide
     - 30.0 °C ; 23 % HR
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance thermique : 62.0 kW ; Valeurs = 62.0 ; Source = Heating Coil

Validation : § 10.5.2, Example 10.2 (p. 330-332 du PDF)
-------------------------------------------------------

**Source.** M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering: Thermodynamics, Fluid Mechanics, and Heat Transfer*, 1re, 2003 — § 10.5.2, Example 10.2 (p. 330-332 du PDF) (clé de registre ``moran_2003``).

**L'exemple publié.** 150 m3/min d'air à 10 °C, 80 % HR, 1 bar, chauffés à 30 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - débit d'air sec (kg/s)
     - 3,048
     - **3,046**
     - **−0,09 %**
     - ± 0,2 %
   * - teneur en eau (g/kg)
     - 6,160
     - **6,171**
     - **+0,18 %**
     - ± 0,3 %
   * - puissance de chauffage (kW)
     - 61,95
     - **61,98**
     - **+0,05 %**
     - ± 0,2 %

**Écart connu du modèle, déclaré.** Écarts de 0,1 à 0,2 % : arrondis du livre (volume massique à 0,82 m3/kg).

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
