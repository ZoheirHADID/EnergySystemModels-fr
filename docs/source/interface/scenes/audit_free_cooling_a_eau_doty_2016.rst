.. _scene_audit_free_cooling_a_eau_doty_2016:

Audit - free-cooling a eau (Doty 2016)
======================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_free_cooling_a_eau_doty_2016.svg
   :alt: Scène Audit - free-cooling a eau (Doty 2016)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- S. Doty, Commercial Energy Auditing Reference Handbook, 3e éd. (2016), p. 141 à 143, 300 à 308 et 342 du PDF.
- Principe : par temps froid, la tour refroidit l'eau glacée à travers un échangeur et le groupe s'arrête.
- Limite humide = départ d'eau glacée - échangeur - pompes - approche de la tour. Ici 48 - 2 - 1 - 8 = 37 °F, soit 2,8 °C.
- Fig. 9-15 : 400 tons (1 407 kW), 0,6 kW/ton. Publié 413 104 kWh/an, avec la classe à 37,3 °F.
- Avec la limite annoncée de 37 °F, cette classe sort : 340 000 kWh/an.
- Fig. 9-14 : charge nulle à 37,5 °F secs. Publié 21 160 kWh/an : peu de froid à produire quand il fait froid.
- Ex. B : 250 tons à 30 °F humides. Ventilateur de tour de 6,25 à 25 kW. Publié 231,25 kW évités.
- P. 141 : limite de 35 °F (1,7 °C). Publié 1 042 h par an.
- Fig. 5-2 : cinq classes d'une heure. Prérefroidissement : 100 % jusqu'à 35 °F humides, 50 % à 40 °F, 0 % dès 45 °F.

**Nœuds employés** (21 nœuds, 6 liaisons) : Libelle ×9, Free-cooling à eau ×6, Afficheur multi-signaux ×6.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - free-cooling a eau (Doty 2016)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_free_cooling.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Charge presque constante
     - Économie d'électricité (kWh/an)
     - 413 104
     - 413 103
   * - Charge presque constante
     - Heures, groupe arrêté (h/an)
     - 2 071
     - 2 071
   * - Limite annoncée, 37 °F
     - Économie d'électricité (kWh/an)
     - 340 000
     - 340 000
   * - Limite annoncée, 37 °F
     - Température humide limite (°C)
     - 2,778
     - 2,778
   * - Charge liée au climat
     - Économie d'électricité (kWh/an)
     - 21 160
     - 21 160
   * - 250 tons, une heure
     - Économie d'électricité (kWh/an)
     - 231,2
     - 231,2
   * - Heures à El Paso
     - Heures, groupe arrêté (h/an)
     - 1 042
     - 1 042
   * - Heures à El Paso
     - Température humide limite (°C)
     - 1,667
     - 1,667
   * - Prérefroidissement
     - Part du besoin couverte (%)
     - 50,00
     - 50,00
   * - Prérefroidissement
     - Heures de prérefroidissement (h/an)
     - 1,000
     - 1,000

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
