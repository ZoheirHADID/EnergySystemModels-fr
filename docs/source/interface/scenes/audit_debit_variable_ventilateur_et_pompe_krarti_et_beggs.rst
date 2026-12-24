.. _scene_audit_debit_variable_ventilateur_et_pompe_krarti_et_beggs:

Audit - debit variable, ventilateur et pompe (Krarti et Beggs)
==============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_debit_variable_ventilateur_et_pompe_krarti_et_beggs.svg
   :alt: Scène Audit - debit variable, ventilateur et pompe (Krarti et Beggs)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- M. Krarti (2011), p. 187, 35 hp. Publié en kWh/an : 101 539 à débit constant ; après réglage : 92 690, 71 832, 52 394 et 40 587.
- Retours publiés : 7,9 ; 5,4 ; 3,7 et 3,0 ans. Loi du cube : 40 372 kWh/an sans les arrondis du livre.
- Krarti p. 182, parking de 450 places. Publié : 33 728 kWh/an d'économie. Cette valeur est la consommation restante.
- C. Beggs (2009), p. 304 : de 2,06 à 1,8 m³/s. Publié 1 350 W au registre et 687,2 W en vitesse réduite.
- A. Emadi (2005), p. 279 : pompe de 125 hp à 75 % du débit. Vanne : 92,65 kW publiés, 86,7 kW par la courbe type.
- W. Turner (2005), p. 319 : 24 600 $ au registre, 13 900 $ au variateur. Calcul avec la courbe de Kreith (2007, p. 414).

**Nœuds employés** (22 nœuds, 8 liaisons) : Débit variable (ventilateur, pompe) ×8, Afficheur multi-signaux ×8, Libelle ×6.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - debit variable, ventilateur et pompe (Krarti et Beggs)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_debits.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Registre
     - Consommation avant (kWh/an)
     - 101 539
     - 101 539
   * - Registre
     - Consommation après (kWh/an)
     - 92 690
     - 92 705
   * - Registre
     - Temps de retour simple (ans)
     - 7,900
     - 7,924
   * - Aubages d'entrée
     - Consommation après (kWh/an)
     - 71 832
     - 71 788
   * - Aubages d'entrée
     - Temps de retour simple (ans)
     - 5,400
     - 5,378
   * - Variateur
     - Consommation après (kWh/an)
     - 52 394
     - 52 394
   * - Variateur
     - Temps de retour simple (ans)
     - 3,700
     - 3,663
   * - Loi du cube
     - Consommation après (kWh/an)
     - 40 372
     - 40 372
   * - Parking à 61 %
     - Consommation après (kWh/an)
     - 33 728
     - 33 728
   * - Parking à 61 %
     - Économie (kWh/an)
     - 114 867
     - 114 867
   * - Registre ou vitesse
     - Puissance électrique moyenne avant (kW)
     - 1,350
     - 1,350
   * - Registre ou vitesse
     - Puissance électrique moyenne après (kW)
     - 0,6872
     - 0,6872
   * - Registre ou vitesse
     - Économie (%)
     - 49,10
     - 49,10
   * - Pompe, hauteur fixe
     - Puissance électrique moyenne avant (kW)
     - 86,70
     - 86,70
   * - Pompe, hauteur fixe
     - Puissance électrique moyenne après (kW)
     - 48,39
     - 48,68
   * - Ventilateur 100 hp
     - Coût avant (monnaie/an)
     - 23 454
     - 23 454
   * - Ventilateur 100 hp
     - Gain annuel (monnaie/an)
     - 10 138
     - 10 138

**17 grandeurs sur 17** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
