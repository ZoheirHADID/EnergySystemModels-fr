.. _scene_bi_etage_a_injection_partielle_r134a_gicquel_2021_fig_11_8:

Bi-etage a injection partielle R134a (Gicquel 2021 fig. 11.8)
=============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_bi_etage_a_injection_partielle_r134a_gicquel_2021_fig_11_8.svg
   :alt: Scène Bi-etage a injection partielle R134a (Gicquel 2021 fig. 11.8)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 11.8, p. 293 (modèle Thermoptim) : R134a, 1, 3,5 et 12 bar, injection partielle (seule la vapeur du séparateur rejoint le compresseur HP), rendements isentropiques 0,8, surchauffe 5 K, sous-refroidissement 10 K. Publié : 1 et 1,29 kg/s, 70,47 °C au refoulement HP, 180 kW de froid pour 77 kW, COP 2,328.

**Nœuds employés** (22 nœuds, 27 liaisons) : Capteur ×10, Compresseur ×2, Détendeur ×2, Bouclage (recyclage), Désurchauffeur, Condenseur, Ballon de flash / séparateur, Mélangeur fluides, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Bi-etage a injection partielle R134a (Gicquel 2021 fig. 11.8)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Compresseur HP
     - Capteur
     - 70.9 °C ; 12.00 bar
   * - Sortie : Désurchauffeur
     - Capteur
     - 46.3 °C ; 12.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 36.3 °C ; 12.00 bar
   * - Sortie : Détendeur HP
     - Capteur
     - 5.0 °C ; 3.50 bar
   * - Sortie : Séparateur
     - Capteur
     - 5.0 °C ; 3.50 bar
   * - Sortie : Séparateur
     - Capteur
     - 5.0 °C ; 3.50 bar
   * - Sortie : Mélangeur
     - Capteur
     - 20.0 °C ; 3.50 bar
   * - Sortie : Détendeur BP
     - Capteur
     - -26.4 °C ; 1.00 bar
   * - Sortie : Évaporateur
     - Capteur
     - -21.4 °C ; 1.00 bar
   * - Sortie : Compresseur BP
     - Capteur
     - 24.4 °C ; 3.50 bar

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
   * - Compresseur HP
     - Débit (kg/s)
     - 1,290
     - 1,293
   * - Évaporateur
     - Débit (kg/s)
     - 1,000
     - 1,000
   * - Séparateur
     - Débit (kg/s)
     - 0,2940
     - 0,2930
   * - Compresseur BP
     - Température (°C)
     - 23,63
     - 24,35
   * - Mélangeur
     - Température (°C)
     - 19,31
     - 19,96
   * - Compresseur HP
     - Température (°C)
     - 70,47
     - 70,93
   * - Détendeur HP
     - Titre
     - 0,2271
     - 0,2266
   * - Évaporateur
     - Q_evap (kW)
     - 180,0
     - 179,8

**8 grandeurs sur 8** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
