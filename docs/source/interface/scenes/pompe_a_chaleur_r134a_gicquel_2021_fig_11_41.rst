.. _scene_pompe_a_chaleur_r134a_gicquel_2021_fig_11_41:

Pompe a chaleur R134a (Gicquel 2021 fig. 11.41)
===============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pompe_a_chaleur_r134a_gicquel_2021_fig_11_41.svg
   :alt: Scène Pompe a chaleur R134a (Gicquel 2021 fig. 11.41)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 11.41, p. 316 (modèle Thermoptim) : pompe à chaleur au R134a, 1,5 et 9 bar, surchauffe 5 K, sous-refroidissement 10 K, 1 kg/s. Publié : 205 kW au condenseur (23 + 182), 157 kW à l'évaporateur, 48 kW au compresseur, COP de chauffage 4,298. Rendement isentropique 0,80 déduit du schéma.

**Nœuds employés** (13 nœuds, 15 liaisons) : Capteur ×5, Bouclage (recyclage), Compresseur, Désurchauffeur, Condenseur, Détendeur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Pompe a chaleur R134a (Gicquel 2021 fig. 11.41)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Aspiration
     - Bouclage (recyclage)
     - Résidu relatif (-) = 9.73e-09 ; Itérations = 1 ; Statut = convergé
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 47.829 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 57.09
   * - Désurchauffeur
     - Désurchauffeur
     - Qdesu (kW) = 22.848 ; Tcond(°C) = 35.53
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 182.129 ; Tcond(°C) = 35.53
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -17.13
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 157.147 ; Tevap(°C) = -17.13
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 11.41, p. 316 (modèle Thermoptim) : pompe ; à chaleur au R134a, 1,5 et 9 bar, ; surchauffe 5 K, sous-refroidissement 10 K, ; 1 kg/s. Publié : 205 kW au condenseur (23 ; + 182), 157 kW à l'évaporateur, 48 kW au ; compresseur, COP de chauffage 4,298. ; Rendement isentropique 0,80 déduit du ; schéma.
   * - Sortie : Compresseur
     - Capteur
     - 57.1 °C ; 9.00 bar
   * - Sortie : Désurchauffeur
     - Capteur
     - 35.5 °C ; 9.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 25.5 °C ; 9.00 bar
   * - Sortie : Détendeur
     - Capteur
     - -17.1 °C ; 1.50 bar
   * - Sortie : Évaporateur
     - Capteur
     - -12.1 °C ; 1.50 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP : 4.29 ; Compresseur : 47.8 kW ; Évaporateur : 157.1 kW ; Condenseur : 182.1 kW ; Désurchauffeur : 22.8 kW ; Valeurs = 4.29 ; 47.8 ; 157.1 ; 182.1 ; 22.8 ; Source = Compresseur, Evaporateur, Condenseur, Désurchauffeur

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_froid.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Compresseur
     - Température (°C)
     - 56,47
     - 57,09
   * - Condenseur
     - Température (°C)
     - 25,55
     - 25,53
   * - Détendeur
     - Température (°C)
     - −17,14
     - −17,13
   * - Détendeur
     - Titre
     - 0,2756
     - 0,2747
   * - Évaporateur
     - Température (°C)
     - −12,14
     - −12,13
   * - Compresseur
     - Q_comp(kW)
     - 47,61
     - 47,83
   * - Désurchauffeur
     - Qdesu (kW)
     - 22,61
     - 22,85
   * - Condenseur
     - Q_cond (kW)
     - 182,1
     - 182,1
   * - Évaporateur
     - Q_evap (kW)
     - 157,1
     - 157,1

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
