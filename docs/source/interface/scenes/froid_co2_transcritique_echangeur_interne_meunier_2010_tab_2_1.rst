.. _scene_froid_co2_transcritique_echangeur_interne_meunier_2010_tab_2_1:

Froid - CO2 transcritique echangeur interne (Meunier 2010 tab. 2.1)
===================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_co2_transcritique_echangeur_interne_meunier_2010_tab_2_1.svg
   :alt: Scène Froid - CO2 transcritique echangeur interne (Meunier 2010 tab. 2.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** CO2 transcritique, évaporation -10 °C, 100 bar, refroidisseur de gaz 40 °C, échangeur interne idéal, compression isentropique

**Nœuds employés** (15 nœuds, 18 liaisons) : Capteur ×6, Bouclage (recyclage) ×2, Évapocondenseur, Compresseur, Heater_Cooler, Détendeur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - CO2 transcritique echangeur interne (Meunier 2010 tab. 2.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** COP : **2,281** (publié : 2,280) ; production frigorifique q0 (kJ/kg) : 182,1 (publié : 182,5) ; échange interne h1 - h6 (kJ/kg) : 60,02 (publié : 60,00). Sur les 5 grandeurs comparées ci-dessous, le plus grand écart est de 0,49 % (sortie de l'échangeur interne T4 (°C)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 1 ; Statut = convergé
   * - Échangeur interne
     - Évapocondenseur
     - Puissance (kW) = 60.018 ; T° sortie chaud (°C) = 23.82 ; T° sortie froid (°C) = 40.00
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 79.852 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 152.44
   * - Refroidisseur de gaz
     - Heater_Cooler
     - Qth(kW) = -261.963 ; Temp. sortie (°C) = 40.00 ; Débit (kg/h) = 3600.000
   * - Bouclage haute pression
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 1 ; Statut = convergé
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -10.00
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 182.111 ; Tevap(°C) = -10.00
   * - Référence
     - Libelle
     - Texte = Meunier, Rivet et al., Froid industriel, 2e éd. (Dunod 2010), tableau 2.1 p. 44-46 ; CO2 transcritique : évaporation -10 °C, haute pression 100 bar, sortie du refroidisseur ; de gaz 40 °C, échangeur interne idéal, compression isentropique. Publié : COP 2,28 ; ; T2 152,38 °C ; T4 23,7 °C ; q0 182,5 kJ/kg ; h1 - h6 = 60 kJ/kg.
   * - Sortie : Échangeur interne
     - Capteur
     - 23.8 °C ; 100.00 bar
   * - Sortie : Échangeur interne
     - Capteur
     - 40.0 °C ; 26.49 bar
   * - Sortie : Compresseur
     - Capteur
     - 152.4 °C ; 100.00 bar
   * - Sortie : Refroidisseur de gaz
     - Capteur
     - 40.0 °C ; 100.00 bar
   * - Sortie : Détendeur
     - Capteur
     - -10.0 °C ; 26.49 bar
   * - Sortie : Évaporateur
     - Capteur
     - -10.0 °C ; 26.49 bar
   * - …
     - 
     - 1 autres nœuds non reproduits

Validation : ch. 2, tableau 2.1 p. 44-46
----------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 2, tableau 2.1 p. 44-46 (clé de registre ``meunier_2010``).

**L'exemple publié.** CO2 transcritique, évaporation -10 °C, 100 bar, refroidisseur de gaz 40 °C, échangeur interne idéal, compression isentropique

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - COP
     - 2,280
     - **2,281**
     - **+0,03 %**
     - ± 0,0100
   * - production frigorifique q0 (kJ/kg)
     - 182,5
     - **182,1**
     - **−0,21 %**
     - ± 0,5000
   * - échange interne h1 - h6 (kJ/kg)
     - 60,00
     - **60,02**
     - **+0,03 %**
     - ± 0,1000
   * - refoulement T2 (°C)
     - 152,4
     - **152,4**
     - **+0,04 %**
     - ± 0,2000
   * - sortie de l'échangeur interne T4 (°C)
     - 23,70
     - **23,82**
     - **+0,49 %**
     - ± 0,1500

**Écart connu du modèle, déclaré.** Propriétés du livre contre CoolProp (Span-Wagner) : q0 182,1 pour 182,5 (-0,2 %), T4 23,8 pour 23,7 ; échangeur idéal rendu par 0,001 K de pincement.

**Conclusion.** Relevé du 2026-12-25 : les **5 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
