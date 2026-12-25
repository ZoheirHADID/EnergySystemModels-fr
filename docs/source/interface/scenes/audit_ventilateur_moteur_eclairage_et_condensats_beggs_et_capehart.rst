.. _scene_audit_ventilateur_moteur_eclairage_et_condensats_beggs_et_capehart:

Audit - ventilateur, moteur, eclairage et condensats (Beggs et Capehart)
========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_ventilateur_moteur_eclairage_et_condensats_beggs_et_capehart.svg
   :alt: Scène Audit - ventilateur, moteur, eclairage et condensats (Beggs et Capehart)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- Beggs (2009), p. 304 ; Capehart et al. (2008), p. 228, 304, 330 et 403 ; BEE, Thermal Utilities, p. 87 du PDF.
- 14.3 : publié 1 030, 1 350 et 687,2 W. La vitesse variable coûte 49 % de moins que le registre.
- 12-2 : 91,5 à 93,8 %. Publié 574 €/an et 0,82 an, écart arrondi de 1,07 à 1,1 kW. 5-3 : publié 42 048 kWh et 2 102 €.
- 9-1 : air à 20 °C rejeté par 0 °C dehors. Publié 12 417 €/an de gaz. S'y ajoutent 1 525 € d'électricité, oubliés du total.
- BEE : condensat ramené à la pression atmosphérique. Publié 13,4 %.
- 8-2 : 250 kg/h, de 14 à 0,3 bar. Erreur du livre : 7,1 %, avec les enthalpies de la vapeur. Juste : 23,2 %.

**Nœuds employés** (32 nœuds, 18 liaisons) : Afficheur multi-signaux ×8, Libelle ×6, Sortie ×4, Capteur ×4, Ventilateur (puissance, SFP) ×3, Remplacement d'équipement (économie) ×2, Source ×2, Ballon de flash / séparateur ×2, Volume de bâtiment.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - ventilateur, moteur, eclairage et condensats (Beggs et Capehart)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Détente (BEE)
     - Capteur
     - 100.0 °C ; 1.01 bar
   * - Sortie : Détente (BEE)
     - Capteur
     - 100.0 °C ; 1.01 bar
   * - Sortie : Détente (8-2)
     - Capteur
     - 69.1 °C ; 0.30 bar
   * - Sortie : Détente (8-2)
     - Capteur
     - 69.1 °C ; 0.30 bar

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
   * - Ventilateur, plein débit
     - Énergie (kWh/an)
     - 1 030
     - 1 030
   * - Débit réduit au registre
     - Énergie (kWh/an)
     - 1 350
     - 1 350
   * - Débit réduit par la vitesse
     - Énergie (kWh/an)
     - 687,2
     - 687,0
   * - Moteur de 40 kW
     - Économie (unité/an)
     - 9 390
     - 9 390
   * - Moteur de 40 kW
     - Temps de retour simple (ans)
     - 0,8400
     - 0,8400
   * - 800 tubes fluorescents
     - Économie (unité/an)
     - 42 048
     - 42 048
   * - 800 tubes fluorescents
     - Gain annuel (monnaie/an)
     - 2 102
     - 2 102
   * - Air extrait, 5 000 l/s
     - Besoin de chauffage (kW)
     - 120,6
     - 120,6
   * - Détente (BEE)
     - Fraction vapeur (-)
     - 0,1340
     - 0,1338
   * - Détente (8-2)
     - Fraction vapeur (-)
     - 0,2315
     - 0,2315

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
