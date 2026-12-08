Corps parallélépipédique — ParallelepipedicBody
===============================================

.. figure:: ../images/schema_corps_parallelepipede.svg
   :alt: Corps parallélépipédique : flux calculé de chaque face
   :width: 100%
   :align: center

   Simulation de l'exemple ci-dessous : flux de chaque face calculé par
   ``ParallelepipedicBody``. ``front`` et ``back`` mesurent ``W × H``,
   ``left`` et ``right`` ``L × H``, ``top`` et ``bottom`` ``L × W`` ; chaque
   face reçoit sa propre température ``Tp`` dans ``faces_config``.

Utilisation
-----------

.. code-block:: python

  from HeatTransfer import ParallelepipedicBody

  # Définir la configuration thermique de chaque face
  thermal_measurements = {
      'top': {'Tp': 60.0, 'isolated': False},
      'bottom': {'Tp': 60.0, 'isolated': False},
      'front': {'Tp': 60.0, 'isolated': False},
      'back': {'Tp': 60.0, 'isolated': False},
      'left': {'Tp': 60.0, 'isolated': False},
      'right': {'Tp': 60.0, 'isolated': False}
  }

  # Créer l'objet
  objet = ParallelepipedicBody.Object(
      L=0.6,  # Longueur [m]
      W=0.8,  # Largeur [m]
      H=1.5,  # Hauteur [m]
      Ta=25,  # Température ambiante [°C]
      faces_config=thermal_measurements
  )
  
  # Calculer les transferts
  objet.calculate()

  # Afficher les résultats
  print(f"Transfert total: {objet.get_total_heat_transfer():.2f} W")
  print(objet.df.to_string())   # tableau complet, sans colonnes masquées

Résultats ::

  Transfert total: 1956.56 W
       Face        Orientation  Surface (m²) Tp (°C)  Ta (°C) ΔT (°C) Isolated  Heat Transfer (W)  Heat Flux (W/m²)
  0     top    Horizontal (up)          0.48    60.0       25    35.0    False             191.19            398.31
  1  bottom  Horizontal (down)          0.48    60.0       25    35.0    False             189.98            395.80
  2   front           Vertical          1.20    60.0       25    35.0    False             450.11            375.09
  3    back           Vertical          1.20    60.0       25    35.0    False             450.11            375.09
  4    left           Vertical          0.90    60.0       25    35.0    False             337.58            375.09
  5   right           Vertical          0.90    60.0       25    35.0    False             337.58            375.09
  6   TOTAL                  -          5.16       -       25       -        -            1956.56            379.18

Le calcul retourne :

- **Transfert thermique total** : Somme des pertes par toutes les faces [W]
- **DataFrame détaillé** : Pour chaque face (top, bottom, front, back, left, right)
  
  - ``Orientation`` : ``Vertical``, ``Horizontal (up)`` ou ``Horizontal (down)``
  - ``Surface (m²)``, ``Tp (°C)``, ``Ta (°C)``, ``ΔT (°C)``, ``Isolated``
  - ``Heat Transfer (W)`` et ``Heat Flux (W/m²)`` de la face
  - une dernière ligne ``TOTAL`` (surface et flux cumulés)

Paramètres possibles
--------------------

**Configuration des faces** (dictionnaire ``faces_config``) :

Chaque face peut avoir :

- ``'Tp'`` : Température de paroi [°C]
- ``'isolated'`` : ``True`` ou ``False`` (face isolée ou non)

**Faces disponibles** : ``'top'``, ``'bottom'``, ``'front'``, ``'back'``, ``'left'``, ``'right'``

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 26 50

   * - Paramètre
     - Valeurs essayées
     - Effet mesuré (boîte 0,6 × 0,8 × 1,5 m, ``Ta`` = 25 °C)
   * - ``Tp`` (par face)
     - 60 / 80 °C, toutes faces
     - 1 956,6 W / 3 454,1 W : la perte croît plus vite que l'écart (rayonnement)
   * - ``isolated``
     - ``True`` sur 5 faces, ``False`` sur ``bottom``
     - 190,0 W : seule la face du bas compte
   * - ``Tp`` = ``Ta``
     - 25 °C partout
     - 0,0 W
   * - ``L``, ``W``, ``H``
     - 0,6 / 0,8 / 1,5 m
     - fixent la surface de chaque face (voir la légende de la figure)
   * - ``Ta``
     - 25 °C
     - température de l'air ambiant, commune aux six faces

Variante : isoler la boîte
--------------------------

.. code-block:: python

  # variante : cinq faces isolées, seule la face du bas reste nue
  from HeatTransfer import ParallelepipedicBody

  faces = ['top', 'bottom', 'front', 'back', 'left', 'right']
  config = {f: {'Tp': 60.0, 'isolated': f != 'bottom'} for f in faces}
  objet = ParallelepipedicBody.Object(L=0.6, W=0.8, H=1.5, Ta=25,
                                      faces_config=config)
  objet.calculate()
  print(f"{objet.get_total_heat_transfer():.2f} W")

Sortie réelle :

.. code-block:: text

  189.98 W

On passe de 1 956,6 W à 190,0 W, soit 90 % de perte en moins. Une face isolée est
comptée pour zéro : le modèle ne calcule pas la perte à travers l'isolant.

Pièges d'usage
--------------

- **Les six faces sont obligatoires** dans ``faces_config`` : une face absente
  lève ``KeyError: 'bottom'``, sans message explicite.
- **Dimensions non contrôlées** : ``L=-1`` est accepté et rend -789,57 W
  (défaut de bibliothèque, voir ``BUGS_LIB.md``). Vérifier ses cotes.
- **``Tp`` = ``Ta``** donne 0 W, pas une erreur. **``Tp`` < ``Ta``** (paroi plus
  froide que l'ambiance, par exemple une cuve froide) fait échouer le calcul avec
  ``TypeError: type complex doesn't define __round__ method`` : le modèle ne
  traite que la perte d'un corps plus chaud que l'air.

Explication du modèle
----------------------

Ce modèle calcule le transfert thermique d'un corps parallélépipédique (boîte rectangulaire) vers l'environnement ambiant. 

Le calcul prend en compte :

1. **Convection naturelle** : Échange thermique entre la surface et l'air ambiant
2. **Rayonnement** : Émission de chaleur par radiation vers l'environnement

Pour chaque face, le modèle :

- Calcule la surface d'échange
- Détermine le coefficient de convection selon l'orientation (horizontale/verticale)
- Calcule les flux de convection et de rayonnement
- Somme les contributions pour obtenir le transfert total

.. admonition:: Validation : l'exemple publié
   :class: validation

   **Çengel & Ghajar, exemple 9-2 p. 546-547** (convection naturelle) : les trois
   orientations d'une plaque de 0,6 × 0,6 m à 90 °C dans une pièce à 30 °C, puis le
   cube qui les assemble.

   Vérifié par ``test/HeatTransfer/test_corps_parallelepipedique_cengel.py``.

   Source : **Çengel & Ghajar, *Heat and Mass Transfer*, 5e éd. SI (2015)**,
   exemple 9-2 p. 546-547 ; Table 1-5 p. 26 (plages du coefficient de convection).

Six faces, trois orientations, un total
----------------------------------------

**Le montage.** Un **cube de 0,6 m** à 90 °C dans une pièce à 30 °C (ΔT = 60 K),
dont chaque face est exactement la plaque de l'exemple 9-2. Les quatre faces
verticales valent la plaque verticale, le dessus la plaque chauffante vers le haut,
le dessous la plaque chauffante vers le bas.

.. list-table:: Exemple 9-2, face par face
   :header-rows: 1
   :widths: 22 20 22 20 16

   * - Face
     - Orientation
     - Publié (W)
     - Calculé (W)
     - Écart
   * - 4 × vertical
     - plaque verticale
     - 115,0
     - **114,578**
     - **−0,37 %**
   * - Dessus
     - face chaude vers le haut
     - 128,0
     - **128,384**
     - **+0,30 %**
   * - Dessous
     - face chaude vers le bas
     - 64,2
     - **64,192**
     - **−0,01 %**
   * - **Total du cube**
     - 4 × 115 + 128 + 64,2
     - **652,2**
     - **650,887**
     - **−0,20 %**

**Ce que le tableau fait apparaître, et qu'un total seul cacherait.** Le dessous
évacue **presque exactement moitié moins** que le dessus (64,2 contre 128), et les
faces verticales se placent entre les deux. C'est la physique de la convection
naturelle : une face chaude qui regarde le plafond est **aidée** par le panache,
une face qui regarde le sol est **gênée** par sa propre couche limite. Les écarts du
modèle (−0,37, +0,30, −0,01) alternent autour de ces trois régimes sans en
privilégier un — c'est ce qu'on demande à une corrélation.

**Conclusion.** Le corps parallélépipédique reproduit les **trois orientations**
publiées à mieux que **0,4 %**, et le total du cube à **0,20 %** (650,887 W contre
652,2 W publiés). La validation est d'autant plus forte qu'elle porte sur **quatre
grandeurs indépendantes** : si une seule corrélation d'orientation était fausse, le
total ne pourrait pas tomber juste.

.. warning::

   **Pour une boîte de moins d'un mètre de haut, écrire** ``correlation='cengel'``.

   Le réglage par défaut, ``correlation='legacy'``, surestime beaucoup les pertes
   des petites boîtes :

   .. list-table::
      :header-rows: 1
      :widths: 40 20 20 20

      * - Boîte (toutes faces à 35 K au-dessus de l'air)
        - ``legacy`` (défaut)
        - ``cengel``
        - Rapport
      * - cube de 0,3 m
        - 3 039 W
        - 206 W
        - × 15
      * - cube de 0,6 m
        - 16 816 W
        - 790 W
        - × 21

   Sur le cube de l'exemple 9-2 ci-dessus (90 °C dans l'air à 30 °C), ``legacy``
   donne 30 394 W au lieu des 652 W publiés, soit 47 fois trop.

   **Pourquoi.** La formule ``legacy`` est fausse pour une face verticale de moins
   d'un mètre environ (Ra < 10⁹). Au-delà, elle redevient juste : l'exemple en tête
   de page (faces de 1,5 m de haut) n'est donc pas touché.

   **Comment le voir sans calcul.** Ramené à la surface, le résultat ``legacy``
   correspond à un coefficient d'échange de 217 W/m²·K (cube de 0,6 m, 35 K,
   rayonnement exclu). Or la convection naturelle dans l'air ne dépasse pas
   25 W/m²·K (Çengel, Table 1-5 p. 26). ``cengel`` donne 4,65 W/m²·K.

   **Limite de** ``'cengel'`` : il refuse une face du dessus trop grande
   (Ra > 1,2·10⁷, hors du domaine de son éq. 9-22), par exemple le dessus de
   0,6 × 0,8 m à 60 °C de l'exemple en tête de page. Dans ce cas, ``legacy``
   reste utilisable : juste sur les faces verticales de plus d'un mètre et sur le
   dessus, il surestime le dessous d'un facteur 1,9 (mesuré sur le cube de
   l'exemple 9-2).

   Vérifié par ``test/HeatTransfer/test_corps_parallelepipedique_cengel.py``.

   Source : **Çengel & Ghajar, *Heat and Mass Transfer*, 5e éd. SI (2015)**, ch. 9, exemple 9-2, p. 546-547 ;
   Table 1-5 p. 26 (convection libre des gaz, 2 à 25 W/m²·K).

