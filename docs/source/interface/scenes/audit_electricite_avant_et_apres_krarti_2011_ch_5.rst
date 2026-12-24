.. _scene_audit_electricite_avant_et_apres_krarti_2011_ch_5:

Audit - electricite, avant et apres (Krarti 2011 ch. 5)
=======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_electricite_avant_et_apres_krarti_2011_ch_5.svg
   :alt: Scène Audit - electricite, avant et apres (Krarti 2011 ch. 5)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- M. Krarti, Energy Audit of Building Systems, 2e éd. (2011), exemples 5.1, 5.3 et 5.6 (p. 107, 119 et 131 du PDF). Publié : 268 kvar pour passer de 0,70 à 0,90 ; 32 000 kWh/an économisés sur l'éclairage ; pertes du câble 197,6 W puis 123,9 W, soit 49,4 $ puis 31,0 $ par an à 0,10 $/kWh. Tout est retrouvé. Éclairage : l'énoncé parle de deux lampes de 40 W par luminaire, la solution compte quatre lampes de 32 W. Dimensions du local et flux des lampes : valeurs d'exemple, sans effet sur la consommation.

**Nœuds employés** (11 nœuds, 5 liaisons) : Afficheur multi-signaux ×5, Éclairage (installation existante) ×2, Câble (pertes et chute de tension) ×2, Batterie de condensateurs (répartition), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - electricite, avant et apres (Krarti 2011 ch. 5)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Condensateurs, cos phi 0,70 à 0,90
     - Batterie de condensateurs (répartition)
     - Compensation totale (kvar) = 267.94 ; Valeur normalisée (batterie centrale) (kvar) = 300 ; Compensation par départ (kvar) = [0.0]
   * - Afficheur
     - Afficheur multi-signaux
     - Condensateurs : 268 kvar ; Courant avant : 1031 A ; Courant après : 783 A ; Valeurs = 268 ; 1031 ; 783 ; Source = Batterie de condensateurs (répartition)
   * - Éclairage avant
     - Éclairage (installation existante)
     - Indice du local = 16.667 ; Facteur d'utilisation = 0.6 ; Éclairement moyen maintenu (lx) = 480
   * - Afficheur
     - Afficheur multi-signaux
     - Éclairage avant : 160000 kWh/an ; Puissance : 80.0 kW ; Valeurs = 160000 ; 80.0 ; Source = Éclairage (installation existante)
   * - Éclairage après
     - Éclairage (installation existante)
     - Indice du local = 16.667 ; Facteur d'utilisation = 0.6 ; Éclairement moyen maintenu (lx) = 480
   * - Afficheur
     - Afficheur multi-signaux
     - Éclairage après : 128000 kWh/an ; Puissance : 64.0 kW ; Valeurs = 128000 ; 64.0 ; Source = Éclairage (installation existante)
   * - Câble avant (AWG 12)
     - Câble (pertes et chute de tension)
     - Courant (A) = 16 ; Résistance d'un conducteur (ohm) = 0.386 ; Pertes Joule (W) = 197.63
   * - Afficheur
     - Afficheur multi-signaux
     - Câble avant (AWG 12), pertes : 197.6 W ; Par an : 494 kWh ; Chute de tension : 10.3 % ; Valeurs = 197.6 ; 494 ; 10.3 ; Source = Câble (pertes et chute de tension)
   * - Câble après (AWG 10)
     - Câble (pertes et chute de tension)
     - Courant (A) = 16 ; Résistance d'un conducteur (ohm) = 0.242 ; Pertes Joule (W) = 123.9
   * - Afficheur
     - Afficheur multi-signaux
     - Câble après (AWG 10), pertes : 123.9 W ; Par an : 310 kWh ; Chute de tension : 6.5 % ; Valeurs = 123.9 ; 310 ; 6.5 ; Source = Câble (pertes et chute de tension)
   * - Référence
     - Libelle
     - Texte = M. Krarti, Energy Audit of Building Systems, 2e éd. (2011), exemples 5.1, 5.3 et 5.6 (p. 107, 119 et 131 du PDF). ; Publié : 268 kvar pour passer de 0,70 à 0,90 ; 32 000 kWh/an économisés sur l'éclairage ; pertes du câble ; 197,6 W puis 123,9 W, soit 49,4 $ puis 31,0 $ par an à 0,10 $/kWh. Tout est retrouvé. ; Éclairage : l'énoncé parle de deux lampes de 40 W par luminaire, la solution compte quatre lampes de 32 W. ; Dimensions du local et flux des lampes : valeurs d'exemple, sans effet sur la consommation.

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_energetique.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Condensateurs, cos phi 0,70 à 0,90
     - Compensation totale (kvar)
     - 268,0
     - 267,9
   * - Éclairage avant
     - Consommation annuelle (kWh)
     - 160 000
     - 160 000
   * - Éclairage après
     - Consommation annuelle (kWh)
     - 128 000
     - 128 000
   * - Câble avant (AWG 12)
     - Pertes Joule (W)
     - 197,6
     - 197,6
   * - Câble après (AWG 10)
     - Pertes Joule (W)
     - 123,9
     - 123,9
   * - Câble avant (AWG 12)
     - Pertes annuelles (kWh)
     - 494,0
     - 494,1
   * - Câble après (AWG 10)
     - Pertes annuelles (kWh)
     - 310,0
     - 309,8

**7 grandeurs sur 7** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
