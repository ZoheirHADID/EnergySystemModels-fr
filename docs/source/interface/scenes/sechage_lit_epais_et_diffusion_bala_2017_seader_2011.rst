.. _scene_sechage_lit_epais_et_diffusion_bala_2017_seader_2011:

Sechage - lit epais et diffusion (Bala 2017, Seader 2011)
=========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_sechage_lit_epais_et_diffusion_bala_2017_seader_2011.svg
   :alt: Scène Sechage - lit epais et diffusion (Bala 2017, Seader 2011)
   :align: center
   :width: 588px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- B. K. Bala, Drying and Storage of Cereal Grains (2017), exemple 7.1, p. 153 : riz sur 0,27 m, 12,25 % à mi-hauteur après 5 h ; exemple 7.2, p. 154 : blé sur 0,50 m, air à 42,55 °C à mi-hauteur après 3 h. J. D. Seader, Separation Process Principles (2011), exemple 18.13, p. 758 : plaque de 25,4 mm, 41,8 h ; exemple 3.12, p. 105 : bois de 5 x 10 x 20 cm, 136 h, une diffusivité par direction.

**Nœuds employés** (11 nœuds, 8 liaisons) : Séchage en lit épais (grains) ×3, Capteur air humide ×3, Séchage par diffusion interne ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Sechage - lit epais et diffusion (Bala 2017, Seader 2011)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Riz, après 5 h
     - Séchage en lit épais (grains)
     - Durée de séchage (s) = 18000 ; Teneur moyenne du lit (kg/kg sec) = 0.12524 ; Teneur côté entrée d'air (kg/kg sec) = 0.10223
   * - Blé, après 3 h
     - Séchage en lit épais (grains)
     - Durée de séchage (s) = 10800 ; Teneur moyenne du lit (kg/kg sec) = 0.15665 ; Teneur côté entrée d'air (kg/kg sec) = 0.14757
   * - Riz, jusqu'à 15 % en moyenne
     - Séchage en lit épais (grains)
     - Durée de séchage (s) = 12955 ; Teneur moyenne du lit (kg/kg sec) = 0.15 ; Teneur côté entrée d'air (kg/kg sec) = 0.11851
   * - Plaque de bois
     - Séchage par diffusion interne
     - Durée de séchage (s) = 1.5015e+05 ; Teneur moyenne (kg/kg sec) = 0.1 ; Teneur au centre (kg/kg sec) = 0.12283
   * - Bois anisotrope
     - Séchage par diffusion interne
     - Durée de séchage (s) = 4.872e+05 ; Teneur moyenne (kg/kg sec) = 0.05 ; Teneur au centre (kg/kg sec) = 0.11883
   * - Référence
     - Libelle
     - Texte = B. K. Bala, Drying and Storage of Cereal Grains (2017), exemple 7.1, p. 153 : riz sur 0,27 m, 12,25 % à ; mi-hauteur après 5 h ; exemple 7.2, p. 154 : blé sur 0,50 m, air à 42,55 °C à mi-hauteur après 3 h. ; J. D. Seader, Separation Process Principles (2011), exemple 18.13, p. 758 : plaque de 25,4 mm, 41,8 h ; ; exemple 3.12, p. 105 : bois de 5 x 10 x 20 cm, 136 h, une diffusivité par direction.
   * - Sortie : Riz, après 5 h
     - Capteur air humide
     - 36.5 °C ; 32 % HR
   * - Sortie : Blé, après 3 h
     - Capteur air humide
     - 38.3 °C ; 30 % HR
   * - Sortie : Riz, jusqu'à 15 % en moyenne
     - Capteur air humide
     - 33.9 °C ; 40 % HR
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Blé, après 3 h, eau évaporée à cet instant : 0.0007 kg/s ; Riz, après 5 h, eau évaporée à cet instant : 0.0007 kg/s ; Riz, après 5 h, eau évaporée depuis le départ : 20.2 kg ; Blé, après 3 h, eau évaporée depuis le départ : 13.0 kg ; Blé, après 3 h, profondeur réduite du lit : 2.18 ; Riz, après 5 h, teneur à mi-profondeur : 0.123 kg/kg sec ; Valeurs = 0.0007 ; 0.0007 ; 20.2 ; 13.0 ; 2.18 ; 0.123 ; Source = Séchage en lit épais (grains), Séchage en lit épais (grains)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Riz, jusqu'à 15 % en moyenne, eau évaporée à cet instant : 0.0009 kg/s ; Bois anisotrope, durée de séchage : 487204 s ; Plaque de bois, durée de séchage : 150147 s ; Riz, jusqu'à 15 % en moyenne, durée de séchage : 12955 s ; Riz, jusqu'à 15 % en moyenne, profondeur réduite du lit : 1.75 ; Bois anisotrope, part de l'eau évaporable restante : 0.167 ; Valeurs = 0.0009 ; 487204 ; 150147 ; 12955 ; 1.75 ; 0.167 ; Source = Séchage en lit épais (grains), Séchage par diffusion interne, Séchage par diffusion interne

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_froid_sechage_adsorption.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Riz, après 5 h
     - Teneur à mi-profondeur (kg/kg sec)
     - 0,1225
     - 0,1233
   * - Blé, après 3 h
     - Température de l'air à mi-profondeur (°C)
     - 42,55
     - 42,54
   * - Plaque de bois
     - Durée de séchage (s)
     - 150 480
     - 150 147
   * - Bois anisotrope
     - Durée de séchage (s)
     - 489 600
     - 487 204

**4 grandeurs sur 4** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
