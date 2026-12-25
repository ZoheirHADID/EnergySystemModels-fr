.. _scene_froid_mono_etage_nh3_30_30_isentropique_meunier_2010_p_188:

Froid - mono-etage NH3 -30 +30 isentropique (Meunier 2010 p. 188)
=================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_mono_etage_nh3_30_30_isentropique_meunier_2010_p_188.svg
   :alt: Scène Froid - mono-etage NH3 -30 +30 isentropique (Meunier 2010 p. 188)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** mono-étagé R-717, -30 / +30 °C, vapeur et liquide saturés, rendement 1

**Nœuds employés** (11 nœuds, 12 liaisons) : Capteur ×4, Bouclage (recyclage), Compresseur, Condenseur, Détendeur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - mono-etage NH3 -30 +30 isentropique (Meunier 2010 p. 188)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** COP du mono-étagé : **3,139** (publié : 3,150) ; refoulement isentropique (°C) : 136,0 (publié : 135,0).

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
     - Q_comp(kW) = 344.591 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 136.04
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 1426.336 ; Tcond(°C) = 30.00
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -30.00
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 1081.745 ; Tevap(°C) = -30.00
   * - Référence
     - Libelle
     - Texte = Meunier, Rivet et al., Froid industriel, 2e éd. (Dunod 2010), exemple p. 188-189 ; Mono-étagé jumeau du bi-étagé à injection totale : R-717, -30 / +30 °C, ; vapeur et liquide saturés, rendement 1. Publié : COP 3.15 ; ; refoulement isentropique 135 °C.
   * - Sortie : Compresseur
     - Capteur
     - 136.0 °C ; 11.67 bar
   * - Sortie : Condenseur
     - Capteur
     - 30.0 °C ; 11.67 bar
   * - Sortie : Détendeur
     - Capteur
     - -30.0 °C ; 1.19 bar
   * - Sortie : Évaporateur
     - Capteur
     - -30.0 °C ; 1.19 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP froid : 3.14 ; Compresseur : 344.6 kW ; Évaporateur : 1082 kW ; Condenseur : 1426 kW ; Valeurs = 3.14 ; 344.6 ; 1082 ; 1426 ; Source = Compresseur, Evaporateur, Condenseur

Validation : ch. 7, exemple p. 188-189
--------------------------------------

**Source.** Meunier, Rivet, Terrier, *Froid industriel*, 2e edition, Dunod, 2010, 2010 — ch. 7, exemple p. 188-189 (clé de registre ``meunier_2010``).

**L'exemple publié.** mono-étagé R-717, -30 / +30 °C, vapeur et liquide saturés, rendement 1

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - COP du mono-étagé
     - 3,150
     - **3,139**
     - **−0,34 %**
     - ± 0,0150
   * - refoulement isentropique (°C)
     - 135,0
     - **136,0**
     - **+0,77 %**
     - ± 1,500

**Écart connu du modèle, déclaré.** CoolProp : COP 3,139 pour 3,15 (η = 1, -0,35 %, tolérance 0,015), 1,884 (η = 0,6) ; refoulement 136,0 °C pour 135 publié (+1,0 K).

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
