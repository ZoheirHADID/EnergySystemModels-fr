.. _scene_bi_etage_a_injection_totale_r134a_gicquel_2021_fig_11_5:

Bi-etage a injection totale R134a (Gicquel 2021 fig. 11.5)
==========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_bi_etage_a_injection_totale_r134a_gicquel_2021_fig_11_5.svg
   :alt: Scène Bi-etage a injection totale R134a (Gicquel 2021 fig. 11.5)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 11.5, p. 291 (modèle Thermoptim) : R134a, 1, 3,5 et 12 bar, injection totale, rendements isentropiques 0,8, surchauffe 5 K, sous-refroidissement 10 K. Publié : 1 kg/s à l'évaporateur et 1,41 kg/s au condenseur, 180 kW de froid pour 77 kW, COP 2,343.

**Nœuds employés** (22 nœuds, 27 liaisons) : Capteur ×10, Compresseur ×2, Détendeur ×2, Bouclage (recyclage), Ballon de flash / séparateur, Désurchauffeur, Condenseur, Mélangeur fluides, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Bi-etage a injection totale R134a (Gicquel 2021 fig. 11.5)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Séparateur
     - Capteur
     - 5.0 °C ; 3.50 bar
   * - Sortie : Séparateur
     - Capteur
     - 5.0 °C ; 3.50 bar
   * - Sortie : Compresseur HP
     - Capteur
     - 56.2 °C ; 12.00 bar
   * - Sortie : Désurchauffeur
     - Capteur
     - 46.3 °C ; 12.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 36.3 °C ; 12.00 bar
   * - Sortie : Détendeur HP
     - Capteur
     - 5.0 °C ; 3.50 bar
   * - Sortie : Mélangeur
     - Capteur
     - 5.0 °C ; 3.50 bar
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
   * - Séparateur
     - Débit (kg/s)
     - 1,410
     - 1,410
   * - Évaporateur
     - Débit (kg/s)
     - 1,000
     - 1,000
   * - Compresseur BP
     - Température (°C)
     - 23,63
     - 24,35
   * - Compresseur HP
     - Température (°C)
     - 55,36
     - 56,17
   * - Condenseur
     - Température (°C)
     - 36,33
     - 36,31
   * - Détendeur HP
     - Titre
     - 0,2271
     - 0,2266
   * - Mélangeur
     - Titre
     - 0,5854
     - 0,5850
   * - Détendeur BP
     - Titre
     - 0,1907
     - 0,1904
   * - Évaporateur
     - Q_evap (kW)
     - 180,0
     - 179,8

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
