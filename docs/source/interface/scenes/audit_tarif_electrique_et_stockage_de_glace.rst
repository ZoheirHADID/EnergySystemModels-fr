.. _scene_audit_tarif_electrique_et_stockage_de_glace:

Audit - tarif electrique et stockage de glace
=============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_tarif_electrique_et_stockage_de_glace.svg
   :alt: Scène Audit - tarif electrique et stockage de glace
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- B. Capehart (2008), p. 121 : 250 kW, cos φ 0,75. Publié 7 409,26 €. La pointe de juillet impose 325 kW.
- M. Krarti (2011), p. 48 : 300 kW facturés 400. Publié 9 950 $ ; 2 000 $ de moins avec un bon cos φ.
- Krarti p. 54 : tranches d'énergie et de puissance, 150 kvar. Publié 9 344,50 $.
- A. Thumann (2013), p. 27 : 800 000 kWh en 30 jours. Publié 0,55. L'énoncé écrit 200 kW : impossible.
- C. Beggs (2009), p. 288 : 5 210 kWh par jour, pointe 620 kW. Publié 992,4 ; 341,6 ; 406,6 kW.
- Coûts publiés : 95,52 ; 59,51 ; 83,11 ; 80,77 £ par jour. Profil horaire choisi, somme et pointe du livre.

**Nœuds employés** (22 nœuds, 8 liaisons) : Afficheur multi-signaux ×8, Libelle ×6, Facture d'électricité générique ×4, Stockage de glace ×4.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - tarif electrique et stockage de glace**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_tarifs.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Facture de septembre
     - Total de la période (monnaie)
     - 7 409
     - 7 409
   * - Facture de septembre
     - Puissance facturée (kW ou kVA)
     - 325,0
     - 325,0
   * - Cos φ de 0,60 à 0,85
     - Total de la période (monnaie)
     - 9 950
     - 9 950
   * - Cos φ de 0,60 à 0,85
     - Économie par période (monnaie)
     - 2 000
     - 2 000
   * - Tranches et kvar
     - Total de la période (monnaie)
     - 9 344
     - 9 344
   * - Usine à 2 000 kW
     - Facteur de charge
     - 0,5556
     - 0,5556
   * - Sans stockage
     - Coût du jour (monnaie/j)
     - 95,52
     - 95,52
   * - Sans stockage
     - Puissance nominale du groupe (kW)
     - 620,0
     - 620,0
   * - Stockage total
     - Puissance nominale du groupe (kW)
     - 992,4
     - 992,4
   * - Stockage total
     - Capacité du stock (kWh)
     - 5 210
     - 5 210
   * - Stockage total
     - Coût du jour (monnaie/j)
     - 59,51
     - 59,51
   * - Stockage total
     - Temps de retour simple (ans)
     - 16,71
     - 16,71
   * - Partiel, groupe d'abord
     - Puissance nominale du groupe (kW)
     - 341,6
     - 341,6
   * - Partiel, groupe d'abord
     - Capacité du stock (kWh)
     - 1 794
     - 1 794
   * - Partiel, groupe d'abord
     - Coût du jour (monnaie/j)
     - 83,11
     - 83,12
   * - Partiel, stock d'abord
     - Puissance nominale du groupe (kW)
     - 406,6
     - 406,6
   * - Partiel, stock d'abord
     - Capacité du stock (kWh)
     - 2 134
     - 2 134
   * - Partiel, stock d'abord
     - Coût du jour (monnaie/j)
     - 80,77
     - 80,77

**18 grandeurs sur 18** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
