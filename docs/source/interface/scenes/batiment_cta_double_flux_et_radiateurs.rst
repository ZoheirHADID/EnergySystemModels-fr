.. _scene_batiment_cta_double_flux_et_radiateurs:

Batiment - CTA double flux et radiateurs
========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_batiment_cta_double_flux_et_radiateurs.svg
   :alt: Scène Batiment - CTA double flux et radiateurs
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un bureau de 300 m³ en hiver, par -5 °C : 120 m² de mur en brique, 15 m² de fenêtres, une dalle de 80 m². Une CTA double flux (efficacité 70 %, batterie chaude) souffle 150 m³/h à 18 °C, et des radiateurs à eau chaude couvrent le besoin que le bâtiment leur transmet par signal.

**Nœuds employés** (7 nœuds, 8 liaisons) : Air Supply ×2, Afficheur multi-signaux ×2, CTA récupération air, Volume de bâtiment, Émetteur de chauffage (terminal).

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Batiment - CTA double flux et radiateurs**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Il faut **6,89 kW** de chauffage pour tenir 20 °C : 6,15 kW partent par le mur et le sol, 1,12 kW par les fenêtres et 0,11 kW par l'air, soufflé à 18 °C ; les apports en rendent 0,50. Les radiateurs couvrent ce besoin à 88 % de leur capacité (7,84 kW avec de l'eau à 70/60 °C). **Piège.** L'air repris est saisi à 20 °C, il ne suit pas la température de la zone : si vous changez la consigne, changez aussi ce nœud.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air neuf -5 degC
     - Air Supply
     - Teneur en eau (g/kg as) = 1.9790 ; Enthalpie (kJ/kg as) = -0.0990 ; Débit d'air sec (kg/s) = 0.05466
   * - Air repris 20 degC
     - Air Supply
     - Teneur en eau (g/kg as) = 6.5280 ; Enthalpie (kJ/kg as) = 36.6890 ; Débit d'air sec (kg/s) = 0.04964
   * - CTA double flux
     - CTA récupération air
     - Température soufflage (°C) = 18.00 ; Humidité soufflage (%) = 15.57 ; Température rejet (°C) = 5.21
   * - Batiment RC 300 m3
     - Volume de bâtiment
     - Besoin annuel de froid (MWh) = - ; Puissance max de froid sur l'année (kW) = - ; Besoins par m² : chauffage / froid (kWh/m²) = -
   * - Radiateurs eau chaude
     - Émetteur de chauffage (terminal)
     - Puissance de chauffage transmise (W) = 6887.3 ; Capacité du terminal (W) = 7839.9 ; Taux de charge (%) = 87.8
   * - Batiment
     - Afficheur multi-signaux
     - Besoin de chauffage : 6887 W ; T zone : 20.00 °C ; Pertes mur : 3897 W ; Pertes sol : 2255 W ; Pertes fenetres : 1125 W ; Valeurs = 6887 ; 20.00 ; 3897 ; 2255 ; 1125 ; Source = Volume de bâtiment
   * - Radiateurs
     - Afficheur multi-signaux
     - Puissance radiateurs : 6887 W ; Capacite : 7840 W ; Charge : 0.88 - ; Retour eau : 60.0 °C ; Valeurs = 6887 ; 7840 ; 0.88 ; 60.0 ; Source = Émetteur de chauffage (terminal)

Validation
----------

**Aucun exemple publié n'est rejoué dans cette scène.** Elle montre le
fonctionnement des nœuds qu'elle assemble ; ses valeurs ne sont confrontées à
aucun article ni à aucun exemple résolu. Les modèles qu'elle emploie peuvent
l'être séparément : voir l'encadré *Validation* de leur page. Une scène de
validation par un cas publié reste **à construire** pour cette configuration
(demande du 08/12/2026, suivie dans la feuille de route du guide).

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
