.. _scene_brayton_inverse_a_helium_gicquel_2021_fig_11_38:

Brayton inverse a helium (Gicquel 2021 fig. 11.38)
==================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_brayton_inverse_a_helium_gicquel_2021_fig_11_38.svg
   :alt: Scène Brayton inverse a helium (Gicquel 2021 fig. 11.38)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 11.38, p. 313 (modèle Thermoptim) : cycle de Brayton inverse à hélium, 5 et 20 bar, 1 kg/s, froid sous 20 K pour une chambre à bulles à hydrogène. Publié : 261,4 °C au refoulement, -160 °C avant le partage, -258,04 °C après la turbine 2, 24 kW de froid pour 1 184 kW. Rendements (0,90, 0,873 et 0,894) et écarts des régénérateurs déduits du schéma. L'aspiration sort du bilan : 22,2 °C au lieu de 20 (régénérateurs du schéma équilibrés à 1,5 % près).

**Nœuds employés** (24 nœuds, 32 liaisons) : Capteur ×10, Bouclage (recyclage) ×3, Heater_Cooler ×2, Évapocondenseur ×2, Turbine ×2, Compresseur, Diviseur, Mélangeur fluides, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Brayton inverse a helium (Gicquel 2021 fig. 11.38)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Compresseur
     - Capteur
     - 265.4 °C ; 20.00 bar
   * - Sortie : Refroidisseur
     - Capteur
     - 30.0 °C ; 20.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - -160.0 °C ; 20.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - 22.2 °C ; 5.00 bar
   * - Sortie : Turbine
     - Capteur
     - -201.9 °C ; 5.00 bar
   * - Sortie : Régénérateur 2
     - Capteur
     - -248.5 °C ; 20.00 bar
   * - Sortie : Régénérateur 2
     - Capteur
     - -163.3 °C ; 5.00 bar
   * - Sortie : Turbine 2
     - Capteur
     - -258.0 °C ; 5.00 bar
   * - Sortie : Charge froide (chambre à bulles)
     - Capteur
     - -253.2 °C ; 5.00 bar
   * - Sortie : Mélangeur
     - Capteur
     - -168.0 °C ; 5.00 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_cryogenie.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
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
     - 261,4
     - 265,4
   * - Régénérateur
     - Température (°C)
     - −160,0
     - −160,0
   * - Turbine
     - Température (°C)
     - −201,9
     - −201,9
   * - Régénérateur 2
     - Température (°C)
     - −248,5
     - −248,5
   * - Turbine 2
     - Température (°C)
     - −258,0
     - −258,0

**5 grandeurs sur 5** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
