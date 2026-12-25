.. _scene_stockage_par_nodules_climatisation_desmons_2009:

Stockage par nodules - climatisation (Desmons 2009)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_stockage_par_nodules_climatisation_desmons_2009.svg
   :alt: Scène Stockage par nodules - climatisation (Desmons 2009)
   :align: center
   :width: 442px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- J. Desmons, Aide-mémoire de génie climatique (2009), § 11.6 à 11.8, p. 357 à 362 : climatisation, pointe de 400 kW, 2 200 kWh par jour, charge de 17 h à 8 h. Publié : groupe de 121 kW au lieu de 400 kW, 1 215 kWh stockés, 56,9 kWh/m3, cuve de 21,4 m3.

**Nœuds employés** (3 nœuds, 1 liaisons) : Stockage par nodules (dimensionnement), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Stockage par nodules - climatisation (Desmons 2009)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Cuve de nodules AC.00
     - Stockage par nodules (dimensionnement)
     - Volume de cuve (m3) = 21.226 ; Condition qui fixe le volume = énergie ; Puissance du groupe en production directe (W) = 1.2023e+05
   * - Référence
     - Libelle
     - Texte = J. Desmons, Aide-mémoire de génie climatique (2009), § 11.6 à 11.8, p. 357 à 362 : climatisation, pointe de ; 400 kW, 2 200 kWh par jour, charge de 17 h à 8 h. Publié : groupe de 121 kW au lieu de 400 kW, 1 215 kWh ; stockés, 56,9 kWh/m3, cuve de 21,4 m3.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance de pointe appelée : 400.0 kW ; Puissance d'échange en décharge : 283.3 kW ; Puissance du groupe en production directe : 120.2 kW ; Puissance d'échange en charge : 100.1 kW ; Puissance du groupe en charge : 80.6 kW ; Énergie stockée : 1208 kWh ; Densité de stockage : 56.9 kWh/m³ ; Volume de cuve : 21.2 m³ ; Valeurs = 400.0 ; 283.3 ; 120.2 ; 100.1 ; 80.6 ; 1208 ; 56.9 ; 21.2 ; Source = Stockage par nodules (dimensionnement)

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_froid_sechage_adsorption.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Cuve de nodules AC.00
     - Puissance du groupe en production directe (W)
     - 121 000
     - 120 235
   * - Cuve de nodules AC.00
     - Énergie stockée (kWh)
     - 1 215
     - 1 208
   * - Cuve de nodules AC.00
     - Densité de stockage (kWh/m3)
     - 56,90
     - 56,93
   * - Cuve de nodules AC.00
     - Volume de cuve (m3)
     - 21,40
     - 21,23

**4 grandeurs sur 4** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
