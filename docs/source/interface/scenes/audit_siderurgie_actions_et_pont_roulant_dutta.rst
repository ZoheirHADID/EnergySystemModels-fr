.. _scene_audit_siderurgie_actions_et_pont_roulant_dutta:

Audit - siderurgie, actions et pont roulant (Dutta)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_siderurgie_actions_et_pont_roulant_dutta.svg
   :alt: Scène Audit - siderurgie, actions et pont roulant (Dutta)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- Dutta, Saxena, Choudhury, Energy Efficiency and Conservation in Metal Industries (2023). Pages du PDF.
- Actions (p. 157 à 162) : retours publiés 10, 4, 27 et 11 mois. Calculés : 10,3 ; 4,5 ; 26,8 et 10,7.
- Erreur du livre (p. 159) : 1 461 600 kWh/an recopiés pour le brassage. Juste : 800 × 350 = 280 000 kWh, soit 9,6 INR/kWh.
- Pont de 40 t (p. 164), 5 256 h/an. Publié 56,21 ; 32,51 ; 35,01 et 11,66 kW ; total 711 694 kWh/an.

**Nœuds employés** (14 nœuds, 5 liaisons) : Afficheur multi-signaux ×5, Câble (pertes et chute de tension) ×4, Libelle ×4, Synthèse des actions d'audit.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - siderurgie, actions et pont roulant (Dutta)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Quatre actions d'une aciérie
     - Synthèse des actions d'audit
     - Retours par action (mois) = Préchauffage des ferrailles 10,3 ; Brassage par gaz inerte 4,5 ; Jet d'oxygène cohérent 26,8 ; Réfractaires 10,7 ; Énergie économisée, total (énergie/an) = 3.6581e+06 ; Gain total (monnaie/an) = 237.42
   * - Afficheur
     - Afficheur multi-signaux
     - Prix atypique : Brassage par gaz inerte : 1,839e-05 lakh/kWh ; Prix médian : 9.59 INR/kWh ; Valeurs = Brassage par gaz inerte : 1,839e-05 ; 9.59 ; Source = Synthèse des actions d'audit
   * - Levage
     - Câble (pertes et chute de tension)
     - Courant (A) = 156 ; Résistance d'un conducteur (ohm) = 0.77 ; Pertes Joule (W) = 56216
   * - Afficheur
     - Afficheur multi-signaux
     - Levage : 56.22 kW ; Par an : 295472 kWh ; Valeurs = 56.22 ; 295472 ; Source = Câble (pertes et chute de tension)
   * - Levage auxiliaire
     - Câble (pertes et chute de tension)
     - Courant (A) = 85 ; Résistance d'un conducteur (ohm) = 1.5 ; Pertes Joule (W) = 32512
   * - Afficheur
     - Afficheur multi-signaux
     - Levage auxiliaire : 32.51 kW ; Par an : 170886 kWh ; Valeurs = 32.51 ; 170886 ; Source = Câble (pertes et chute de tension)
   * - Translation du pont
     - Câble (pertes et chute de tension)
     - Courant (A) = 67 ; Résistance d'un conducteur (ohm) = 2.6 ; Pertes Joule (W) = 35014
   * - Afficheur
     - Afficheur multi-signaux
     - Translation du pont : 35.01 kW ; Par an : 184035 kWh ; Valeurs = 35.01 ; 184035 ; Source = Câble (pertes et chute de tension)
   * - Direction du chariot
     - Câble (pertes et chute de tension)
     - Courant (A) = 36 ; Résistance d'un conducteur (ohm) = 3 ; Pertes Joule (W) = 11664
   * - Afficheur
     - Afficheur multi-signaux
     - Direction du chariot : 11.66 kW ; Par an : 61306 kWh ; Valeurs = 11.66 ; 61306 ; Source = Câble (pertes et chute de tension)
   * - Référence
     - Libelle
     - Texte = Dutta, Saxena, Choudhury, Energy ; Efficiency and Conservation in Metal ; Industries (2023). Pages du PDF.
   * - Référence
     - Libelle
     - Texte = Actions (p. 157 à 162) : retours ; publiés 10, 4, 27 et 11 mois. ; Calculés : 10,3 ; 4,5 ; 26,8 et ; 10,7.
   * - Référence
     - Libelle
     - Texte = Erreur du livre (p. 159) : 1 461 600 ; kWh/an recopiés pour le brassage. ; Juste : 800 × 350 = 280 000 kWh, ; soit 9,6 INR/kWh.
   * - Référence
     - Libelle
     - Texte = Pont de 40 t (p. 164), 5 256 h/an. ; Publié 56,21 ; 32,51 ; 35,01 et ; 11,66 kW ; total 711 694 kWh/an.

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_doty.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Levage
     - Pertes Joule (W)
     - 56 210
     - 56 216
   * - Levage auxiliaire
     - Pertes Joule (W)
     - 32 510
     - 32 512
   * - Translation du pont
     - Pertes Joule (W)
     - 35 010
     - 35 014
   * - Direction du chariot
     - Pertes Joule (W)
     - 11 660
     - 11 664

**4 grandeurs sur 4** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
