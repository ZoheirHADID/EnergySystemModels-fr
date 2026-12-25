.. _scene_conduite_adiabatique_bloquee_fanno_babu_2015:

Conduite adiabatique bloquee - Fanno (Babu 2015)
================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_conduite_adiabatique_bloquee_fanno_babu_2015.svg
   :alt: Scène Conduite adiabatique bloquee - Fanno (Babu 2015)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- V. Babu, Fundamentals of Gas Dynamics (2015), Example 5.1, p. 77 et 78 : air, D 3 cm, réservoir 100 kPa et 300 K, f 0,02, entrée à 100 m/s. Publié : Mach 0,29, 94 kPa, 295 K, blocage à 8,698 m ; avec 14,5 m, le débit tombe à 0,066 kg/s et le Mach d'entrée à 0,24. À droite, le débit de la source n'est pas utilisé : le nœud rend le débit maximal.

**Nœuds employés** (11 nœuds, 8 liaisons) : Source_P_h ×2, Conduite adiabatique avec frottement (Fanno) ×2, Sortie ×2, Capteur ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Conduite adiabatique bloquee - Fanno (Babu 2015)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - 1 m, débit donné
     - Conduite adiabatique avec frottement (Fanno)
     - Débit massique (kg/s) = 0.078291 ; Débit maximal (sortie sonique) (kg/s) = 0.1328 ; Écoulement bloqué = non
   * - Sortie (1)
     - Sortie
     - Température (°C) = 26.8 °C ; Pression (bar) = 0.901 bar ; Débit (kg/h) = 281.847 kg/h
   * - 14,5 m, bloquée
     - Conduite adiabatique avec frottement (Fanno)
     - Débit massique (kg/s) = 0.065171 ; Débit maximal (sortie sonique) (kg/s) = 0.065171 ; Écoulement bloqué = oui
   * - Sortie (2)
     - Sortie
     - Température (°C) = 26.7 °C ; Pression (bar) = 0.209 bar ; Débit (kg/h) = 234.616 kg/h
   * - Référence
     - Libelle
     - Texte = V. Babu, Fundamentals of Gas Dynamics (2015), Example 5.1, p. 77 et 78 : air, D 3 cm, réservoir 100 kPa et ; 300 K, f 0,02, entrée à 100 m/s. Publié : Mach 0,29, 94 kPa, 295 K, blocage à 8,698 m ; avec 14,5 m, le ; débit tombe à 0,066 kg/s et le Mach d'entrée à 0,24. À droite, le débit de la source n'est pas utilisé : ; le nœud rend le débit maximal.
   * - Sortie : 1 m, débit donné
     - Capteur
     - 26.8 °C ; 0.90 bar
   * - Sortie : 14,5 m, bloquée
     - Capteur
     - 26.7 °C ; 0.21 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit maximal (sortie sonique) : 0.133 kg/s ; Débit massique : 0.078 kg/s ; Longueur de blocage depuis cette entrée : 8.73 m ; Mach à la sortie : 0.303 ; Mach à l'entrée : 0.290 ; Valeurs = 0.133 ; 0.078 ; 8.73 ; 0.303 ; 0.290 ; Source = Conduite adiabatique avec frottement (Fanno)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit massique : 0.065 kg/s ; Mach à l'entrée : 0.237 ; Valeurs = 0.065 ; 0.237 ; Source = Conduite adiabatique avec frottement (Fanno)

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_utilites.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - 1 m, débit donné
     - Mach à l'entrée
     - 0,2900
     - 0,2896
   * - 1 m, débit donné
     - Pression statique à l'entrée (Pa)
     - 94 000
     - 94 345
   * - 1 m, débit donné
     - Longueur de blocage depuis cette entrée (m)
     - 8,698
     - 8,732
   * - 14,5 m, bloquée
     - Mach à l'entrée
     - 0,2400
     - 0,2371
   * - 14,5 m, bloquée
     - Débit massique (kg/s)
     - 0,0660
     - 0,0652

**5 grandeurs sur 5** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
