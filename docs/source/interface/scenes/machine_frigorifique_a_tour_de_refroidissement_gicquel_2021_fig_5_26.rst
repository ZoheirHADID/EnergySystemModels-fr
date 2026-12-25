.. _scene_machine_frigorifique_a_tour_de_refroidissement_gicquel_2021_fig_5_26:

Machine frigorifique a tour de refroidissement (Gicquel 2021 fig. 5.26)
=======================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_machine_frigorifique_a_tour_de_refroidissement_gicquel_2021_fig_5_26.svg
   :alt: Scène Machine frigorifique a tour de refroidissement (Gicquel 2021 fig. 5.26)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 5.26, p. PDF 184 (modèle Thermoptim) : la même machine, condenseur à eau et tour de refroidissement à contact direct ; 1,5 kg/s de R134a, 11 bar, air à 25 °C et 70 % (bulbe humide 20,9 °C), 9,96 kg/s d'air sec. Publié : 204 kW de froid, 80 kW, COP 2,565, 13,3 kg/s d'eau de 26,03 à 31,1 °C, air rejeté à 27,87 °C. Débit d'eau calculé par le condenseur ; évaporation par la tour ; appoint (0,1 kg/s) arrondi.

**Nœuds employés** (18 nœuds, 22 liaisons) : Capteur ×7, Bouclage (recyclage) ×2, Échangeur DTLM, Détendeur, Evaporateur, Compresseur, Tour de refroidissement, Mélangeur fluides, Source, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Machine frigorifique a tour de refroidissement (Gicquel 2021 fig. 5.26)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Réfrigérant liquide
     - Bouclage (recyclage)
     - Résidu relatif (-) = 2.33e-07 ; Itérations = 2 ; Statut = convergé
   * - Condenseur
     - Échangeur DTLM
     - Puissance (kW) = -284.172 ; Conductance UA (W/K) = 12503.72 ; DTLM (K) = 22.73
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -17.13
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 204.129 ; Tevap(°C) = -17.13
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 80.043 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 65.68
   * - Eau froide
     - Bouclage (recyclage)
     - Résidu relatif (-) = 2.33e-07 ; Itérations = 2 ; Statut = convergé
   * - Tour de refroidissement
     - Tour de refroidissement
     - KaV/L requis / disponible (-) = 1.179 ; T° eau froide (°C) = 26.03 ; Range (K) = 5.07
   * - Bassin et appoint
     - Mélangeur fluides
     - T° sortie (°C) = 26.03 ; Débit mélangé (kg/s) = 13.4252 ; Enthalpie sortie (kJ/kg) = 109.226
   * - Eau d'appoint
     - Source
     - Temp. effective (°C) = 26.030 ; Pression effective (bar) = 1.010
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 5.26, p. PDF 184 (modèle Thermoptim) : la ; même machine, condenseur à eau et tour de ; refroidissement à contact direct ; 1,5 ; kg/s de R134a, 11 bar, air à 25 °C et 70 % ; (bulbe humide 20,9 °C), 9,96 kg/s d'air ; sec. Publié : 204 kW de froid, 80 kW, COP ; 2,565, 13,3 kg/s d'eau de 26,03 à 31,1 °C, ; air rejeté à 27,87 °C. Débit d'eau calculé ; par le condenseur ; évaporation par la ; tour ; appoint (0,1 kg/s) arrondi.
   * - Sortie : Condenseur
     - Capteur
     - 40.0 °C ; 11.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 31.1 °C ; 1.01 bar
   * - Sortie : Détendeur
     - Capteur
     - -17.1 °C ; 1.50 bar
   * - Sortie : Évaporateur
     - Capteur
     - -12.1 °C ; 1.50 bar
   * - …
     - 
     - 4 autres nœuds non reproduits

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_procedes.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Compresseur
     - Température (°C)
     - 65,08
     - 65,68
   * - Compresseur
     - Enthalpie (kJ/kg)
     - 445,7
     - 445,8
   * - Condenseur, sortie 1
     - Enthalpie (kJ/kg)
     - 256,4
     - 256,4
   * - Détendeur
     - Titre
     - 0,3746
     - 0,3745
   * - Condenseur, sortie 2
     - Débit (kg/s)
     - 13,30
     - 13,41
   * - Tour de refroidissement
     - Température (°C)
     - 26,03
     - 26,03
   * - Puissance utile
     - Bilan de la scène
     - 204,0
     - 204,1
   * - Puissance reçue
     - Bilan de la scène
     - 80,00
     - 80,04
   * - Rendement
     - Bilan de la scène
     - 2,565
     - 2,550

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
