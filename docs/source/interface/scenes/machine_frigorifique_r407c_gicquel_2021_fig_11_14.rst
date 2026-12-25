.. _scene_machine_frigorifique_r407c_gicquel_2021_fig_11_14:

Machine frigorifique R407C (Gicquel 2021 fig. 11.14)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_machine_frigorifique_r407c_gicquel_2021_fig_11_14.svg
   :alt: Scène Machine frigorifique R407C (Gicquel 2021 fig. 11.14)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 11.14, p. 299 (modèle Thermoptim) : R407C, 5 et 18 bar, rendement isentropique 0,8, surchauffe 5 K, sous-refroidissement 5 K, 1 kg/s. Publié : 162 kW de froid pour 44 kW, COP 3,638, 75,15 °C au refoulement. Ici 70,0 °C et 40,0 kW, COP 4,03 : les enthalpies aux autres points concordent à 1 % près, mais de 5 à 18 bar au rendement 0,8 l'équation de référence donne 40,1 kJ/kg (pseudo-corps pur comme mélange R32/R125/R134a). Les 44,4 du livre correspondent à un rendement de 0,72.

**Nœuds employés** (13 nœuds, 15 liaisons) : Capteur ×5, Bouclage (recyclage), Compresseur, Désurchauffeur, Condenseur, Détendeur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Machine frigorifique R407C (Gicquel 2021 fig. 11.14)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - Résidu relatif (-) = 8.57e-09 ; Itérations = 1 ; Statut = convergé
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 40.025 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 69.97
   * - Désurchauffeur
     - Désurchauffeur
     - Qdesu (kW) = 29.773 ; Tcond(°C) = 46.03
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 171.450 ; Tcond(°C) = 41.18
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -2.14
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 161.198 ; Tevap(°C) = -3.85
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 11.14, p. 299 (modèle Thermoptim) : R407C, ; 5 et 18 bar, rendement isentropique 0,8, ; surchauffe 5 K, sous-refroidissement 5 K, ; 1 kg/s. Publié : 162 kW de froid pour 44 ; kW, COP 3,638, 75,15 °C au refoulement. ; Ici 70,0 °C et 40,0 kW, COP 4,03 : les ; enthalpies aux autres points concordent à ; 1 % près, mais de 5 à 18 bar au rendement ; 0,8 l'équation de référence donne 40,1 ; kJ/kg (pseudo-corps pur comme mélange ; R32/R125/R134a). Les 44,4 du livre ; correspondent à un rendement de 0,72.
   * - Sortie : Compresseur
     - Capteur
     - 70.0 °C ; 18.00 bar
   * - Sortie : Désurchauffeur
     - Capteur
     - 46.0 °C ; 18.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 36.2 °C ; 18.00 bar
   * - Sortie : Détendeur
     - Capteur
     - -2.1 °C ; 5.00 bar
   * - Sortie : Évaporateur
     - Capteur
     - 7.4 °C ; 5.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP : 4.03 ; Compresseur : 40.0 kW ; Évaporateur : 161.2 kW ; Condenseur : 171.4 kW ; Désurchauffeur : 29.8 kW ; Valeurs = 4.03 ; 40.0 ; 161.2 ; 171.4 ; 29.8 ; Source = Compresseur, Evaporateur, Condenseur, Désurchauffeur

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
     - 75,15
     - 69,97
   * - Désurchauffeur
     - Température (°C)
     - 46,05
     - 46,03
   * - Condenseur
     - Température (°C)
     - 36,30
     - 36,18
   * - Détendeur
     - Titre
     - 0,2763
     - 0,2758
   * - Évaporateur
     - Température (°C)
     - 7,470
     - 7,360
   * - Évaporateur
     - Q_evap (kW)
     - 162,8
     - 161,2
   * - Condenseur
     - Q_cond (kW)
     - 171,1
     - 171,4
   * - Compresseur
     - Q_comp(kW)
     - 44,42
     - 40,02

**8 grandeurs sur 8** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
