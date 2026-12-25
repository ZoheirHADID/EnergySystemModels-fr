.. _scene_bi_etage_a_evaporateur_moyenne_pression_r134a_gicquel_2021_fig_11_9:

Bi-etage a evaporateur moyenne pression R134a (Gicquel 2021 fig. 11.9)
======================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_bi_etage_a_evaporateur_moyenne_pression_r134a_gicquel_2021_fig_11_9.svg
   :alt: Scène Bi-etage a evaporateur moyenne pression R134a (Gicquel 2021 fig. 11.9)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 11.9, p. 294 (modèle Thermoptim) : R134a, 1, 2,5 et 12 bar, 80 % du liquide du séparateur évaporés à la moyenne pression (-4,28 °C), le reste à -26,37 °C ; rendements isentropiques 0,8. Publié : 253 + 60 kW de froid pour 97 kW, COP moyen 3,217. Les trois vapeurs sont mélangées en deux fois.

**Nœuds employés** (27 nœuds, 34 liaisons) : Capteur ×12, Compresseur ×2, Détendeur ×2, Mélangeur fluides ×2, Evaporateur ×2, Bouclage (recyclage), Désurchauffeur, Condenseur, Ballon de flash / séparateur, Diviseur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Bi-etage a evaporateur moyenne pression R134a (Gicquel 2021 fig. 11.9)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - 61.5 °C ; 12.00 bar
   * - Sortie : Désurchauffeur
     - Capteur
     - 46.3 °C ; 12.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 36.3 °C ; 12.00 bar
   * - Sortie : Détendeur HP
     - Capteur
     - -4.3 °C ; 2.50 bar
   * - Sortie : Séparateur
     - Capteur
     - -4.3 °C ; 2.50 bar
   * - Sortie : Séparateur
     - Capteur
     - -4.3 °C ; 2.50 bar
   * - Sortie : Mélangeur
     - Capteur
     - -2.0 °C ; 2.50 bar
   * - Sortie : Évaporateur MP
     - Capteur
     - -4.3 °C ; 2.50 bar
   * - Sortie : Détendeur BP
     - Capteur
     - -26.4 °C ; 1.00 bar
   * - Sortie : Évaporateur BP
     - Capteur
     - -21.4 °C ; 1.00 bar
   * - Sortie : Compresseur BP
     - Capteur
     - 11.7 °C ; 2.50 bar
   * - Sortie : Mélangeur
     - Capteur
     - -1.1 °C ; 2.50 bar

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
     - 2,180
     - 2,180
   * - Séparateur
     - Débit (kg/s)
     - 0,6130
     - 0,6118
   * - Évaporateur MP
     - Débit (kg/s)
     - 1,250
     - 1,255
   * - Évaporateur BP
     - Débit (kg/s)
     - 0,3130
     - 0,3136
   * - Compresseur BP
     - Température (°C)
     - 10,96
     - 11,72
   * - Mélangeur
     - Température (°C)
     - −2,160
     - −1,991
   * - Compresseur HP
     - Température (°C)
     - 60,89
     - 61,51
   * - Détendeur HP
     - Titre
     - 0,2813
     - 0,2806
   * - Détendeur BP
     - Titre
     - 0,1330
     - 0,1328
   * - Évaporateur MP
     - Q_evap (kW)
     - 253,0
     - 253,2
   * - Évaporateur BP
     - Q_evap (kW)
     - 60,00
     - 60,31

**11 grandeurs sur 11** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
