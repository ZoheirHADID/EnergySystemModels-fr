.. _scene_audit_etancheite_degres_jours_et_eau_chaude_krarti_ashrae_shapiro:

Audit - etancheite, degres-jours et eau chaude (Krarti, ASHRAE, Shapiro)
========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_etancheite_degres_jours_et_eau_chaude_krarti_ashrae_shapiro.svg
   :alt: Scène Audit - etancheite, degres-jours et eau chaude (Krarti, ASHRAE, Shapiro)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- M. Krarti (2011), p. 143 : 14 points par essai. Publié : n = 0,679 et 0,694 ; 2 385 et 2 450 cm² ; 0,70 vol/h.
- Colmatage : 3 vol/h à 50 Pa visés, 11 K et 5 000 h par an. Ce sont des hypothèses, à remplacer par celles du site.
- ASHRAE (2021), ch. 14, ex. 10 : octobre, 17,5 °C, écart-type 3,93 K, base 15 °C. Publié : 19,4 et 96,9 K.j.
- M. Krarti (2011), p. 153 : mai, base 60 °F. Publié : 156,5 et 69,7 °F.j, soit 86,9 et 38,7 K.j. Le signal les donne au chauffage.
- M. Krarti (2011), p. 326 et 330 : douche, 75 $ par an ; bureaux au fioul, 869 $ par an de moins avec des conduites calorifugées.
- I. Shapiro (2016), p. 211 : eau mitigée à 100 °F, 60 % d'eau chaude. L'énergie se compte sur tout le débit mitigé.
- M. Krarti (2011), p. 341 : luminaires de 192 puis 140 W, 2 000 h. Publié : 83 200 kWh/an.
- M. Krarti (2011), p. 342 : douze centrales de 40 kW, puissance selon le carré du débit. Publié : 1 267 200 kWh/an.

**Nœuds employés** (30 nœuds, 12 liaisons) : Afficheur multi-signaux ×11, Libelle ×8, Test d'étanchéité à l'air ×3, Économies d'eau chaude ×3, Degrés-jours mensuels ×2, Chauffage par degrés-jours, Remplacement d'équipement (économie), Débit variable (ventilateur, pompe).

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - etancheite, degres-jours et eau chaude (Krarti, ASHRAE, Shapiro)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_etancheite.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Essai en pression
     - Exposant n
     - 0,6790
     - 0,6794
   * - Essai en pression
     - Surface de fuite effective (4 Pa) (cm²)
     - 2 385
     - 2 374
   * - Essai en pression
     - Renouvellement d'air par infiltration (vol/h)
     - 0,7000
     - 0,6904
   * - Essai en dépression
     - Exposant n
     - 0,6940
     - 0,6938
   * - Essai en dépression
     - Surface de fuite effective (4 Pa) (cm²)
     - 2 450
     - 2 439
   * - Colmatage, objectif
     - Après : taux n50 (vol/h)
     - 3,000
     - 3,000
   * - Atlanta, octobre
     - Degrés-jours de chauffage (K.j)
     - 19,40
     - 19,37
   * - Atlanta, octobre
     - Degrés-jours de froid (K.j)
     - 96,90
     - 96,87
   * - Denver, mai
     - Degrés-jours de chauffage (K.j)
     - 86,94
     - 86,96
   * - Denver, mai
     - Degrés-jours de froid (K.j)
     - 38,72
     - 38,73
   * - Pomme de douche
     - Gain annuel (monnaie/an)
     - 75,00
     - 74,57
   * - Bureaux, 1 000 personnes
     - Gain annuel (monnaie/an)
     - 869,0
     - 860,2
   * - Robinet à 0,5 gal/min
     - Part d'eau chaude dans le puisage
     - 0,6000
     - 0,6000
   * - 800 luminaires
     - Économie (unité/an)
     - 83 200
     - 83 200
   * - Ventilateur, vitesse variable
     - Économie (kWh/an)
     - 105 600
     - 105 600

**15 grandeurs sur 15** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
