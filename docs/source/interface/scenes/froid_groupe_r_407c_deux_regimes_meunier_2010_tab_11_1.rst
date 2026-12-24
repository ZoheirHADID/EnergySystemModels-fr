.. _scene_froid_groupe_r_407c_deux_regimes_meunier_2010_tab_11_1:

Froid - groupe R-407C, deux regimes (Meunier 2010 tab. 11.1)
============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_groupe_r_407c_deux_regimes_meunier_2010_tab_11_1.svg
   :alt: Scène Froid - groupe R-407C, deux regimes (Meunier 2010 tab. 11.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** groupe refroidisseur de liquide R-407C : 3 / 40 °C à 0,0417 kg/s et 3,5 / 47 °C à 0,0410 kg/s, surchauffe 5 K, sous-refroidissement 3 K

**Nœuds employés** (19 nœuds, 18 liaisons) : Capteur ×8, Bouclage (recyclage) ×2, Compresseur ×2, Condenseur ×2, Détendeur ×2, Evaporateur ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - groupe R-407C, deux regimes (Meunier 2010 tab. 11.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** 11.1a : h aspiration (kJ/kg) : **415,6** (publié : 415,6) ; 11.1a : h refoulement réel (kJ/kg) : 449,1 (publié : 449,1) ; 11.1a : T refoulement réel (°C) : 60,62 (publié : 60,82). Sur les 16 grandeurs comparées ci-dessous, le plus grand écart est de 0,33 % (11.1a : T refoulement réel (°C)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage - 11.1a nominal
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur - 11.1a nominal
     - Compresseur
     - Q_comp(kW) = 1.393 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 60.62
   * - Condenseur - 11.1a nominal
     - Condenseur
     - Q_cond (kW) = 8.409 ; Tcond(°C) = 34.91
   * - Détendeur - 11.1a nominal
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -1.71
   * - Évaporateur - 11.1a nominal
     - Evaporateur
     - Q_evap (kW) = 7.016 ; Tevap(°C) = -3.20
   * - Bouclage - 11.1b air 35 °C
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur - 11.1b air 35 °C
     - Compresseur
     - Q_comp(kW) = 1.526 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 68.69
   * - Condenseur - 11.1b air 35 °C
     - Condenseur
     - Q_cond (kW) = 7.959 ; Tcond(°C) = 42.20
   * - Détendeur - 11.1b air 35 °C
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -0.88
   * - Évaporateur - 11.1b air 35 °C
     - Evaporateur
     - Q_evap (kW) = 6.432 ; Tevap(°C) = -2.69
   * - Référence
     - Libelle
     - Texte = Meunier, Rivet et al., Froid industriel, 2e éd. (Dunod 2010), tableaux 11.1a et 11.1b p. 292-293 ; Groupe refroidisseur R-407C (glissement ~5 K) : surchauffe 5 K, sous-refroidissement 3 K sous la bulle. ; 11.1a : évaporation 3 °C (rosée), condensation 40 °C (rosée), 0,0417 kg/s ; 11.1b : 3,5 / 47 °C, 0,0410 kg/s. ; Rendement isentropique tiré des enthalpies publiées (0,823 et 0,850).
   * - Sortie : Compresseur - 11.1a nominal
     - Capteur
     - 60.6 °C ; 15.41 bar
   * - Sortie : Condenseur - 11.1a nominal
     - Capteur
     - 31.9 °C ; 15.41 bar
   * - Sortie : Détendeur - 11.1a nominal
     - Capteur
     - -1.7 °C ; 5.11 bar
   * - …
     - 
     - 5 autres nœuds non reproduits

Validation : ch. 11, § 11.2, tableaux 11.1a et 11.1b p. 292-293
---------------------------------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 11, § 11.2, tableaux 11.1a et 11.1b p. 292-293 (clé de registre ``meunier_2010``).

**L'exemple publié.** groupe refroidisseur de liquide R-407C : 3 / 40 °C à 0,0417 kg/s et 3,5 / 47 °C à 0,0410 kg/s, surchauffe 5 K, sous-refroidissement 3 K

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - 11.1a : h aspiration (kJ/kg)
     - 415,6
     - **415,6**
     - **+0,00 %**
     - ± 0,0500
   * - 11.1a : h refoulement réel (kJ/kg)
     - 449,1
     - **449,1**
     - **−0,00 %**
     - ± 0,0500
   * - 11.1a : T refoulement réel (°C)
     - 60,82
     - **60,62**
     - **−0,33 %**
     - ± 0,3000
   * - 11.1a : h liquide avant détente (kJ/kg)
     - 247,4
     - **247,4**
     - **−0,01 %**
     - ± 0,0500
   * - 11.1a : T liquide avant détente (°C)
     - 31,91
     - **31,91**
     - **−0,00 %**
     - ± 0,0500
   * - 11.1a : puissance frigorifique (kW)
     - 7,010
     - **7,016**
     - **+0,08 %**
     - ± 0,0150
   * - 11.1a : puissance au condenseur (kW)
     - 8,400
     - **8,409**
     - **+0,11 %**
     - ± 0,0150
   * - 11.1a : v aspiration (m3/kg)
     - 0,0472
     - **0,0472**
     - **−0,01 %**
     - ± 0,0000
   * - 11.1b : h aspiration (kJ/kg)
     - 415,9
     - **415,9**
     - **+0,00 %**
     - ± 0,0500
   * - 11.1b : h refoulement réel (kJ/kg)
     - 453,1
     - **453,1**
     - **−0,00 %**
     - ± 0,0500
   * - 11.1b : T refoulement réel (°C)
     - 68,88
     - **68,69**
     - **−0,27 %**
     - ± 0,3000
   * - 11.1b : h liquide avant détente (kJ/kg)
     - 258,9
     - **259,0**
     - **+0,03 %**
     - ± 0,1000
   * - 11.1b : T liquide avant détente (°C)
     - 39,20
     - **39,20**
     - **−0,00 %**
     - ± 0,0500
   * - 11.1b : puissance frigorifique (kW)
     - 6,440
     - **6,432**
     - **−0,12 %**
     - ± 0,0150
   * - 11.1b : puissance au condenseur (kW)
     - 7,970
     - **7,959**
     - **−0,14 %**
     - ± 0,0150
   * - 11.1b : v aspiration (m3/kg)
     - 0,0464
     - **0,0464**
     - **+0,01 %**
     - ± 0,0000

**Écart connu du modèle, déclaré.** Points d'état du livre rejoués avec CoolProp (mélange R-407C, glissement compris) ; le rendement isentropique est tiré des enthalpies publiées. Non contrôlés : coefficients d'échange KS et puissance absorbée (rendement effectif du constructeur).

**Conclusion.** Relevé du 2026-12-24 : les **16 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
