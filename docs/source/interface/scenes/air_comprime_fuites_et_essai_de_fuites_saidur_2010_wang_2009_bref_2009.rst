.. _scene_air_comprime_fuites_et_essai_de_fuites_saidur_2010_wang_2009_bref_2009:

Air comprime - fuites et essai de fuites (Saidur 2010, Wang 2009, BREF 2009)
============================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_air_comprime_fuites_et_essai_de_fuites_saidur_2010_wang_2009_bref_2009.svg
   :alt: Scène Air comprime - fuites et essai de fuites (Saidur 2010, Wang 2009, BREF 2009)
   :align: center
   :width: 532px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- Saidur et al. (2010), Table 6, p. 1142 : orifice de 0,64 cm, 689,5 kPa effectifs. Publié : 991 500 m3/an. L. Wang (2009), Example 5.2, p. 111 et 112 : 290,38 m3/h perdus. Publié : 31,2 kW. BREF ENE (2009), p. 223 : 50 kW, 3000 h/an, 20 % de fuites, soit 30 000 kWh/an.

**Nœuds employés** (7 nœuds, 3 liaisons) : Fuite d'air comprimé ×2, Source_P_h, Sortie, Essai de fuites d'air comprimé, Libelle, Capteur.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Air comprime - fuites et essai de fuites (Saidur 2010, Wang 2009, BREF 2009)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Fuite de 6,4 mm
     - Fuite d'air comprimé
     - Débit de fuite (kg/s) = 0.038205 ; Débit de fuite, air libre (m3/h) = 114.18 ; Écoulement critique = oui
   * - Air utile
     - Sortie
     - Température (°C) = 20.0 °C ; Pression (bar) = 7.908 bar ; Débit (kg/h) = 1662.462 kg/h
   * - Fuites mesurées
     - Fuite d'air comprimé
     - Débit de fuite (kg/s) = 0.093308 ; Débit de fuite, air libre (m3/h) = 290.38 ; Puissance électrique perdue (W) = 31221
   * - Essai de fuites
     - Essai de fuites d'air comprimé
     - Fuites, part du débit du compresseur = 0.2 ; Énergie électrique perdue par an (kWh) = 30000
   * - Référence
     - Libelle
     - Texte = Saidur et al. (2010), Table 6, p. 1142 : orifice de 0,64 cm, 689,5 kPa effectifs. Publié : 991 500 m3/an. ; L. Wang (2009), Example 5.2, p. 111 et 112 : 290,38 m3/h perdus. Publié : 31,2 kW. ; BREF ENE (2009), p. 223 : 50 kW, 3000 h/an, 20 % de fuites, soit 30 000 kWh/an.
   * - Sortie : Fuite de 6,4 mm
     - Capteur
     - 20.0 °C ; 7.91 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_utilites.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Fuite de 6,4 mm
     - Volume perdu par an, air libre (m3)
     - 991 500
     - 1 000 215
   * - Fuites mesurées
     - Puissance électrique perdue (W)
     - 31 200
     - 31 221
   * - Essai de fuites
     - Énergie électrique perdue par an (kWh)
     - 30 000
     - 30 000

**3 grandeurs sur 3** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
