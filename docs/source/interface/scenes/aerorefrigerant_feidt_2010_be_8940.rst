.. _scene_aerorefrigerant_feidt_2010_be_8940:

Aerorefrigerant (Feidt 2010 BE 8940)
====================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_aerorefrigerant_feidt_2010_be_8940.svg
   :alt: Scène Aerorefrigerant (Feidt 2010 BE 8940)
   :align: center
   :width: 687px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** hydrocarbure léger 180 kg/s 165 -> 95 °C, air 25 °C, U 540, 5 rangs

**Nœuds employés** (7 nœuds, 5 liaisons) : Source ×2, Capteur ×2, Aéroréfrigérant (dimensionnement), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Aerorefrigerant (Feidt 2010 BE 8940)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance évacuée (kW) : **29 005** (publié : 29 005) ; température d'air soufflé (°C) : 90,50 (publié : 90,50) ; baies nécessaires : 1,982 (publié : 1,980). Sur les 7 grandeurs comparées ci-dessous, le plus grand écart est de 0,1 % (baies nécessaires).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Hydrocarbure léger 165 °C, 180 kg/s
     - Source
     - Temp. effective (°C) = 165.000 ; Pression effective (bar) = 5.000
   * - Air ambiant 25 °C
     - Source
     - Temp. effective (°C) = 25.000 ; Pression effective (bar) = 1.013
   * - Aéroréfrigérant (Feidt § 3.3.10)
     - Aéroréfrigérant (dimensionnement)
     - Puissance évacuée (kW) = 29005.20 ; U retenu (W/m².K) = 540 ; Nombre de rangs = 5
   * - Référence
     - Libelle
     - Texte = Feidt, Techniques de l'Ingénieur BE 8 940 (2010), § 3.3.10, tableaux 7 et 8 p. 16-17 ; Hydrocarbure léger 180 kg/s 165 -> 95 °C, air 25 °C, U = 540, 5 rangs, tubes 10 m. ; Publié : Q = 29 005 200 W ; air 90,5 °C ; 1,98 -> 2 baies ; 120 m2 au sol ; 15 375 m2 ailetés ; 4 ventilateurs.
   * - Sortie : Aéroréfrigérant (Feidt § 3.3.10)
     - Capteur
     - 95.0 °C ; 5.00 bar
   * - Sortie : Aéroréfrigérant (Feidt § 3.3.10)
     - Capteur
     - 90.5 °C ; 1.01 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance évacuée : 29.0 MW ; Puissance avant arrondi des moteurs : 99.6 kW ; Surface ailetée totale : 15377 m² ; Emprise au sol : 120.0 m² ; Valeurs = 29.0 ; 99.6 ; 15377 ; 120.0 ; Source = Aéroréfrigérant (dimensionnement)

Validation : § 3.3.10, tableaux 7 et 8, p. BE 8 940-16/-17
----------------------------------------------------------

**Source.** R. Feidt, *Refrigerants atmospheriques -- Aerorefrigerants directs secs*, Techniques de l'Ingenieur BE 8 940 v1, 2010 — § 3.3.10, tableaux 7 et 8, p. BE 8 940-16/-17 (clé de registre ``feidt_2010_be8940``).

**L'exemple publié.** hydrocarbure léger 180 kg/s 165 -> 95 °C, air 25 °C, U 540, 5 rangs

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance évacuée (kW)
     - 29 005
     - **29 005**
     - **+0,00 %**
     - ± 0,0001 %
   * - température d'air soufflé (°C)
     - 90,50
     - **90,50**
     - **+0,00 %**
     - ± 0,0500
   * - baies nécessaires
     - 1,980
     - **1,982**
     - **+0,10 %**
     - ± 0,0050
   * - baies retenues
     - 2,000
     - **2,000**
     - **+0,00 %**
     - ± 0
   * - emprise au sol (m2)
     - 120,0
     - **120,0**
     - **+0,00 %**
     - ± 0,5000
   * - surface ailetée totale (m2)
     - 15 375
     - **15 377**
     - **+0,01 %**
     - ± 0,02 %
   * - nombre de ventilateurs
     - 4,000
     - **4,000**
     - **+0,00 %**
     - ± 0

**Écart connu du modèle, déclaré.** Surface ailetée 15 377 m2 pour 15 375 : la source arrondit la surface nue par faisceau à 375 m2. Propriétés imposées aux valeurs de la source (options cp / rho) ; référence du débit d'air 20 °C, défaut du modèle (l'ancienne référence, T ambiante minimale, donne 99,7 m3/s au lieu de 94,6).

**Conclusion.** Relevé du 2026-12-25 : les **7 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
