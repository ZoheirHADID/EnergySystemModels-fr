.. _scene_audit_combustion_siegert_et_exces_d_air_bref_2009:

Audit - combustion, Siegert et exces d'air (BREF 2009)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_combustion_siegert_et_exces_d_air_bref_2009.svg
   :alt: Scène Audit - combustion, Siegert et exces d'air (BREF 2009)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- BREF 2009, p. 125 : 240 °C, CO2 9,8 %. Publié : 11,1 % de pertes avec de l'air à 10 °C, 10,2 % à 30 °C.
- Siegert compte les pertes depuis l'air entrant. Le rendement sur le gaz seul gagne aussi 0,8 point.
- Débits de gaz et d'eau, humidité : exemple. Ils ne changent pas les pertes de Siegert.
- Chaudière de cours : excès d'air relevé 38 %, CO2 10,5 %. Les deux se contredisent : 38 % donneraient 8,5 %.
- Lire le message dans la configuration du nœud. Coefficient 0,47 saisi : 88,81 %, valeur du cours.
- Méthane, 15 % d'excès d'air, 6 % du carbone en CO : sans l'option CO, l'O2 donnerait 16,7 %.

**Nœuds employés** (30 nœuds, 20 liaisons) : Capteur ×8, Libelle ×6, Source ×4, Chaudière GN ×4, Sortie ×4, Afficheur multi-signaux ×4.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - combustion, Siegert et exces d'air (BREF 2009)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Air à 10 °C
     - Capteur
     - 80.0 °C ; 3.00 bar
   * - Sortie : Air à 10 °C
     - Capteur
     - 243.3 °C ; 1.01 bar
   * - Sortie : Air préchauffé à 30 °C
     - Capteur
     - 80.0 °C ; 3.00 bar
   * - Sortie : Air préchauffé à 30 °C
     - Capteur
     - 243.3 °C ; 1.01 bar
   * - Sortie : CO2 contre excès d'air
     - Capteur
     - 80.0 °C ; 3.00 bar
   * - Sortie : CO2 contre excès d'air
     - Capteur
     - 274.6 °C ; 1.01 bar
   * - Sortie : CO mesuré
     - Capteur
     - 80.0 °C ; 3.00 bar
   * - Sortie : CO mesuré
     - Capteur
     - 181.4 °C ; 1.01 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_combustion.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Air à 10 °C
     - Pertes par les fumées selon Siegert (% du PCI)
     - 11,10
     - 11,13
   * - Air préchauffé à 30 °C
     - Pertes par les fumées selon Siegert (% du PCI)
     - 10,20
     - 10,16
   * - CO2 contre excès d'air
     - Rendement de combustion selon Siegert (%)
     - 88,81
     - 88,81
   * - CO mesuré
     - Excès d'air (%)
     - 15,00
     - 15,00

**4 grandeurs sur 4** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
