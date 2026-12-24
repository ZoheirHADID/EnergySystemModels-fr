.. _scene_audit_rentabilite_cout_global_et_droite_capehart_et_beggs:

Audit - rentabilite, cout global et droite (Capehart et Beggs)
==============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_rentabilite_cout_global_et_droite_capehart_et_beggs.svg
   :alt: Scène Audit - rentabilite, cout global et droite (Capehart et Beggs)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- Capehart et al. (2008), p. 158 à 164 ; Beggs (2009), p. 121 à 162 et 255 ; Krarti (2011), p. 79 ; Thumann et al. (2013), p. 72 du PDF.
- 4.10 : publié 66 097 € et 23,8 %. 4.11 : 73 012 € contre 89 518 €, soit 16 506 € d'écart.
- 8.5 : publié 10 868 £ (facteurs arrondis). 8.6 : publié 12,93 %, lu sur un graphique. Exact : 12,87 %.
- 3.5 : 5 000 gallons, 60 à 85 %. Erreurs du livre : 3 682 $ et 12,5 %. Juste : 3 629 $ et 11,9 %.
- 12.2 : 80 kWe, 42 485 £/an avant, 25 628 après. Publié 4,51 ans. 4-3 : publié 21 %, contre 10 % sans hausse.
- 6.2 : gaz et degrés-jours. Publié 336,73 + 2,355 DJ et r = 0,96.

**Nœuds employés** (22 nœuds, 8 liaisons) : Afficheur multi-signaux ×8, Rentabilité (retour, VAN, TRI) ×7, Libelle ×6, Droite énergie-production.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - rentabilite, cout global et droite (Capehart et Beggs)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_autres_livres.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Régulation à débit variable
     - VAN (monnaie)
     - 66 097
     - 66 096
   * - Régulation à débit variable
     - TRI (%)
     - 23,80
     - 23,83
   * - Compresseur efficace
     - VAN (monnaie)
     - 16 506
     - 16 506
   * - Projet 2
     - VAN (monnaie)
     - 10 868
     - 10 874
   * - Flux décroissants
     - TRI (%)
     - 12,87
     - 12,87
   * - Flux décroissants
     - VAN (monnaie)
     - 459,5
     - 456,7
   * - Chaudière remplacée
     - VAN (monnaie)
     - 3 629
     - 3 629
   * - Chaudière remplacée
     - TRI (%)
     - 11,93
     - 11,93
   * - Chaudière remplacée
     - Temps de retour simple (ans)
     - 5,700
     - 5,666
   * - Petite cogénération
     - Temps de retour simple (ans)
     - 4,510
     - 4,509
   * - Énergie, +10 % par an
     - TRI (%)
     - 20,78
     - 20,78
   * - Hôpital, 12 mois
     - Pente (première variable) (énergie/unité)
     - 2,355
     - 2,355
   * - Hôpital, 12 mois
     - Constante de la droite (énergie)
     - 336,7
     - 336,7
   * - Hôpital, 12 mois
     - R²
     - 0,9216
     - 0,9210

**14 grandeurs sur 14** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
