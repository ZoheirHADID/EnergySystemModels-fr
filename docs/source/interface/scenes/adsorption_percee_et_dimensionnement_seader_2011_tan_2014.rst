.. _scene_adsorption_percee_et_dimensionnement_seader_2011_tan_2014:

Adsorption - percee et dimensionnement (Seader 2011, Tan 2014)
==============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_adsorption_percee_et_dimensionnement_seader_2011_tan_2014.svg
   :alt: Scène Adsorption - percee et dimensionnement (Seader 2011, Tan 2014)
   :align: center
   :width: 494px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- J. D. Seader, Separation Process Principles (2011), exemple 15.13, p. 603 : benzène à 0,9 % dans l'air, gel de silice. Publié : percée à 5 % après 97,1 min pour un lit de 6 ft (155 min si le front était raide), 641 min pour 30 ft : le lit long s'use mieux. Z. Tan, Air Pollution and Greenhouse Gases (2014), exemple 5.3, p. 130 : 66,3 kg de charbon actif sur 1,66 m pour tenir 60 jours.

**Nœuds employés** (6 nœuds, 3 liaisons) : Lit d'adsorption (existant) ×2, Afficheur multi-signaux ×2, Lit d'adsorption (dimensionnement), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Adsorption - percee et dimensionnement (Seader 2011, Tan 2014)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Gel de silice, 6 ft
     - Lit d'adsorption (existant)
     - Durée avant percée (s) = 5782.3 ; Durée d'un lit idéal (s) = 9358.3 ; Durée avant percée sur durée idéale = 0.61788
   * - Gel de silice, 30 ft
     - Lit d'adsorption (existant)
     - Durée avant percée (s) = 38460 ; Durée d'un lit idéal (s) = 46792 ; Durée avant percée sur durée idéale = 0.82194
   * - Charbon actif, 60 jours
     - Lit d'adsorption (dimensionnement)
     - Longueur du lit (m) = 1.659 ; Masse d'adsorbant (kg) = 66.359 ; Volume du lit (m3) = 0.1659
   * - Référence
     - Libelle
     - Texte = J. D. Seader, Separation Process Principles (2011), exemple 15.13, p. 603 : benzène à 0,9 % dans l'air, gel de ; silice. Publié : percée à 5 % après 97,1 min pour un lit de 6 ft (155 min si le front était raide), 641 min ; pour 30 ft : le lit long s'use mieux. Z. Tan, Air Pollution and Greenhouse Gases (2014), exemple 5.3, p. 130 : ; 66,3 kg de charbon actif sur 1,66 m pour tenir 60 jours.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Durée d'un lit idéal : 9358 s ; Durée avant percée : 5782 s ; Masse d'adsorbant : 333.3 kg ; Nombre d'unités de transfert : 32.1 ; Masse adsorbée à cet instant : 24.4 kg ; Longueur de lit inutilisée : 0.699 m ; Valeurs = 9358 ; 5782 ; 333.3 ; 32.1 ; 24.4 ; 0.699 ; Source = Lit d'adsorption (existant)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Gel de silice, 30 ft, durée d'un lit idéal : 46792 s ; Gel de silice, 30 ft, durée avant percée : 38460 s ; Gel de silice, 30 ft, masse d'adsorbant : 1667 kg ; Gel de silice, 30 ft, masse adsorbée à cet instant : 163.2 kg ; Charbon actif, 60 jours, masse d'adsorbant : 66.4 kg ; Charbon actif, 60 jours, longueur du lit : 1.66 m ; Valeurs = 46792 ; 38460 ; 1667 ; 163.2 ; 66.4 ; 1.66 ; Source = Lit d'adsorption (existant), Lit d'adsorption (dimensionnement)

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
   * - Gel de silice, 6 ft
     - Durée avant percée (s)
     - 5 826
     - 5 782
   * - Gel de silice, 6 ft
     - Durée d'un lit idéal (s)
     - 9 300
     - 9 358
   * - Gel de silice, 30 ft
     - Durée avant percée (s)
     - 38 460
     - 38 460
   * - Charbon actif, 60 jours
     - Masse d'adsorbant (kg)
     - 66,30
     - 66,36
   * - Charbon actif, 60 jours
     - Longueur du lit (m)
     - 1,660
     - 1,659

**5 grandeurs sur 5** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
