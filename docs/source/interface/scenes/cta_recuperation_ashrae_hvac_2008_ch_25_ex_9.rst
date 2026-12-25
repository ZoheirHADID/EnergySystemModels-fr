.. _scene_cta_recuperation_ashrae_hvac_2008_ch_25_ex_9:

CTA récupération (ASHRAE HVAC 2008 ch. 25 ex. 9)
================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cta_recuperation_ashrae_hvac_2008_ch_25_ex_9.svg
   :alt: Scène CTA récupération (ASHRAE HVAC 2008 ch. 25 ex. 9)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** prérefroidisseur-réchauffeur, efficacité 58,4 %

**Nœuds employés** (9 nœuds, 7 liaisons) : Air Supply ×2, AirOutput ×2, Capteur air humide ×2, CTA récupération air, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > CTA récupération (ASHRAE HVAC 2008 ch. 25 ex. 9)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** air réchauffé (°C) : **25,23** (publié : 25,10).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air neuf 35 °C / 27 °C humide
     - Air Supply
     - Teneur en eau (g/kg as) = 19.2800 ; Enthalpie (kJ/kg as) = 84.6840 ; Débit d'air sec (kg/s) = 1.74605
   * - Air batterie froide 11,2 °C / 11,0 °C humide
     - Air Supply
     - Teneur en eau (g/kg as) = 8.0820 ; Enthalpie (kJ/kg as) = 31.6490 ; Débit d'air sec (kg/s) = 1.76551
   * - Prérefroidisseur-réchauffeur
     - CTA récupération air
     - Température soufflage (°C) = 21.10 ; Humidité soufflage (%) = 121.70 ; Température rejet (°C) = 25.23
   * - Air prérefroidi
     - AirOutput
     - Humidité absolue (g/kg-as) = 19.28 g/kg-as ; Débit (kg/h) = 6407.0 kg/h ; Pression (bar) = 1.013 bar
   * - Air réchauffé
     - AirOutput
     - Humidité absolue (g/kg-as) = 8.08 g/kg-as ; Débit (kg/h) = 6407.2 kg/h ; Pression (bar) = 1.013 bar
   * - Référence
     - Libelle
     - Texte = ASHRAE HVAC Systems and Equipment (SI) 2008, ch. 25, Example 9 p. 25.22 ; Efficacité sensible 58,4 %, débits massiques égaux : air réchauffé 25,1 °C, q 24,7 kW. ; Écart documenté : l'air prérefroidi sort sursaturé (pas de condensation côté air neuf).
   * - Sortie : Prérefroidisseur-réchauffeur
     - Capteur air humide
     - 21.1 °C ; 122 % HR
   * - Sortie : Prérefroidisseur-réchauffeur
     - Capteur air humide
     - 25.2 °C ; 40 % HR
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance récupérée : -25.3 kW ; Débit soufflage : 1.78 kg/s ; Valeurs = -25.3 ; 1.78 ; Source = CTA récupération air

Validation : ch. 25, Example 9 p. 25.22
---------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-HVAC Systems and Equipment*, 2008 SI, 2008 — ch. 25, Example 9 p. 25.22 (clé de registre ``ashrae_hvac_systems_equipment_2008``).

**L'exemple publié.** prérefroidisseur-réchauffeur, efficacité 58,4 %

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - air réchauffé (°C)
     - 25,10
     - **25,23**
     - **+0,52 %**
     - ± 0,2000

**Écart connu du modèle, déclaré.** +0,13 K ; air prérefroidi sursaturé (écart documenté de Heat_plate_exchanger).

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
