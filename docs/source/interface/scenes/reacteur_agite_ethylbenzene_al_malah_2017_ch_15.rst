.. _scene_reacteur_agite_ethylbenzene_al_malah_2017_ch_15:

Reacteur agite ethylbenzene (Al-Malah 2017 ch. 15)
==================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_reacteur_agite_ethylbenzene_al_malah_2017_ch_15.svg
   :alt: Scène Reacteur agite ethylbenzene (Al-Malah 2017 ch. 15)
   :align: center
   :width: 405px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 0,1 kmol/s d'éthylène + 0,2 kmol/s de benzène, RCSTR 60 m3 à 400 K et 15 bar

**Nœuds employés** (3 nœuds, 1 liaisons) : Réacteur agité continu (liquide), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Reacteur agite ethylbenzene (Al-Malah 2017 ch. 15)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** conversion de l'éthylène (p. 415) : **0,8752** (publié : 0,8700) ; débit volumique de sortie, m3/s (Fig. 15.11) : 0,0274 (publié : 0,0280) ; puissance reçue, kW (Fig. 15.19, éq. 15.10) : −8 185 (publié : −8 083).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - RCSTR éthylbenzène, 60 m3, 400 K, 15 bar
     - Réacteur agité continu (liquide)
     - Conversion du 1er réactif (-) = 0.8752 ; Débits de sortie (kmol/s) = benzene 0.11251, 1,3-diethylbenzene 0.00003, ethylene 0.01248, ethylbenzene 0.08747 ; Débit volumique de sortie (m3/s) = 0.02739
   * - Référence
     - Libelle
     - Texte = Al-Malah, Aspen Plus: Chemical Engineering Applications, Wiley 2017, ch. 15 p. 410-420 : ; E + B -> EB, E + EB -> DEB, B + DEB -> 2 EB (Luyben, éq. 15.7-15.9), RCSTR liquide, PSRK chez Aspen. ; Publié (Fig. 15.11, 15.19) : éthylène 0,013 kmol/s, X = 0,87, Q = -8,083 MW. ; Ici SRK : 0,01248 kmol/s, X = 0,8752, Q = -8,185 MW (+1,3 %) : écart déclaré.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance reçue : -8185 kW ; Débit volumique de sortie : 0.027 m³/s ; Conversion du 1er réactif : 0.875 ; Valeurs = -8185 ; 0.027 ; 0.875 ; Source = Réacteur agité continu (liquide)

Validation : ch. 15, Fig. 15.11 p. 416 et Fig. 15.19 p. 420
-----------------------------------------------------------

**Source.** K. I. M. Al-Malah, *Aspen Plus: Chemical Engineering Applications*, 1re (Wiley), 2017 — ch. 15, Fig. 15.11 p. 416 et Fig. 15.19 p. 420 (clé de registre ``al_malah_2017``).

**L'exemple publié.** 0,1 kmol/s d'éthylène + 0,2 kmol/s de benzène, RCSTR 60 m3 à 400 K et 15 bar

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - conversion de l'éthylène (p. 415)
     - 0,8700
     - **0,8752**
     - **+0,60 %**
     - ± 0,0060
   * - débit volumique de sortie, m3/s (Fig. 15.11)
     - 0,0280
     - **0,0274**
     - **−2,18 %**
     - ± 2,5 %
   * - puissance reçue, kW (Fig. 15.19, éq. 15.10)
     - −8 083
     - **−8 185**
     - **+1,26 %**
     - ± 1,5 %

**Écart connu du modèle, déclaré.** SRK (kij = 0) au lieu du PSRK d'Aspen (UNIFAC, Mathias-Copeman, paramètres non publiés) : éthylène 0,01248 kmol/s pour 0,013 (-4 %), Qv -2,2 %, Q +1,3 % (enthalpie du benzène liquide d'alimentation +0,5 %). DOCUMENTÉ, NON CORRIGÉ.

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
