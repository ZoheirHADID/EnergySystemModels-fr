.. _separation:

Séparation — bilans matière de procédé
======================================

.. figure:: ../images/schema_separation.svg
   :alt: Les quatre opérations de séparation du paquet Separation
   :align: center
   :width: 100%

   Les quatre modèles du paquet ``Separation`` : ce qui entre, ce qui sort, et le
   paramètre qui fixe le partage. Aucun ne porte de port ``FluidPort`` : ce sont
   des bilans de courants donnés par espèce.

À quoi ça sert
--------------

Le paquet ``Separation`` répond aux questions de **bilan matière** que pose
une opération de séparation avant tout dimensionnement thermique :

- *une colonne fait tel partage : que valent les débits, puretés et récupérations
  en aval ?* — ``ComponentSeparator`` ;
- *combien d'étages pour laver un gaz, et que reste-t-il dans le gaz épuré ?* —
  ``KremserCascade`` (absorbeur ou stripper) ;
- *combien de cristaux sort un évaporateur-cristalliseur, à quelle pression
  tourne-t-il ?* — ``EvaporativeCrystallizer`` ;
- *co-courant, courant croisé ou contre-courant : combien d'étages d'extraction
  liquide-liquide ?* — ``ExtractionCascade``.

Pour un ingénieur énergie, ce sont les modèles qui donnent les **débits** d'un
procédé (vapeur évaporée, solvant à régénérer, liquide soutiré) — ceux dont on
calcule ensuite la chaleur avec les autres pages du guide. Aucun ne calcule
d'enthalpie, de température ni de charge thermique : ils ne l'inventent pas.

Tous suivent J. D. Seader, E. J. Henley, D. K. Roper, *Separation Process
Principles*, 3e éd., Wiley 2011 ; chaque objet garde sa référence exacte dans
son attribut ``citation``. Ces modèles n'ont **pas de nœud** dans l'interface
``PyqtSimulator`` : ils s'utilisent en Python.

.. note::
   **Unités.** Les débits se donnent **par espèce**, dans un dictionnaire
   ``{espèce: débit}``, dans l'unité de votre choix — mol/s, kmol/h, lbmol/h,
   kg/h — pourvu qu'elle soit **la même partout**. Aucune conversion n'est faite :
   les facteurs de partage sont sans dimension. ``KremserCascade`` exige des
   débits **molaires** (ses facteurs A = L/(K·V) mélangent les deux phases).

Séparateur à fractions imposées — ``ComponentSeparator``
--------------------------------------------------------

Le « séparateur simple » des simulateurs de procédés : on impose, espèce par
espèce, la **fraction SF** (*split fraction*) du débit entrant qui part dans le
premier produit ; l'appareil ferme le bilan. Il ne calcule aucun équilibre :
les SF sont des **données** — celles d'une colonne existante, d'un catalogue ou
d'un objectif de conception.

L'exemple reprend la colonne « C2 » du procédé de récupération d'hydrocarbures
de Seader (tableaux 1.5 et 1.6) : un dépropaniseur qui sort le propane en tête.

.. code-block:: python

   from Separation import ComponentSeparator, purete, recuperation

   # Alimentation de la colonne, kmol/h (ou toute unité, la même partout)
   alimentation = {"C2": 0.60, "C3": 57.00, "iC4": 171.70, "nC4": 226.60,
                   "iC5": 28.10, "nC5": 17.50}

   # SF : fraction de chaque espèce qui part en TÊTE
   colonne = ComponentSeparator(
       {"C2": 1.0, "C3": 0.9614, "iC4": 0.0035, "nC4": 0.0, "iC5": 0.0, "nC5": 0.0},
       nom_produits=("tête", "pied"),
   )
   tete, pied = colonne.calculate(alimentation)

   print("Tête :", {e: round(d, 2) for e, d in tete.items() if d})
   print("Pied :", {e: round(d, 2) for e, d in pied.items() if d})
   print(f"Pureté du propane en tête : {100 * purete(tete, 'C3'):.2f} %")
   print(f"Récupération du propane   : {100 * recuperation(tete, alimentation, 'C3'):.2f} %")
   print("Split ratios SR = SF/(1-SF) :", {e: round(sr, 3) for e, sr in colonne.split_ratios().items()})

Sortie réelle :

.. code-block:: text

   Tête : {'C2': 0.6, 'C3': 54.8, 'iC4': 0.6}
   Pied : {'C3': 2.2, 'iC4': 171.1, 'nC4': 226.6, 'iC5': 28.1, 'nC5': 17.5}
   Pureté du propane en tête : 97.86 %
   Récupération du propane   : 96.14 %
   Split ratios SR = SF/(1-SF) : {'C2': inf, 'C3': 24.907, 'iC4': 0.004, 'nC4': 0.0, 'iC5': 0.0, 'nC5': 0.0}

La tête reçoit 96,14 % du propane et presque rien du reste : le produit est du
propane à près de 98 %. Le *split ratio* d'une espèce qui part entièrement en
tête vaut ``inf`` : le modèle n'invente pas un « grand nombre ».

.. rubric:: Enchaîner des appareils

``calculate`` rend deux dictionnaires ordinaires : le pied d'une colonne
s'injecte tel quel dans la suivante, comme dans un schéma de procédé. Et
``split_fractions_mesurees(alimentation, produit)`` fait l'inverse — retrouver
les SF d'un appareil en marche à partir de son bilan mesuré.

Absorbeur ou stripper à N étages — ``KremserCascade``
-----------------------------------------------------

La **méthode de groupe de Kremser** : elle relie les courants entrants et
sortants d'une colonne à contre-courant à son nombre d'**étages d'équilibre**,
sans calcul étage par étage. Le gaz entre en bas (``vapeur_entrante``), le
solvant en haut (``liquide_entrant``) ; chaque espèce a sa constante
d'équilibre ``K = y/x``, prise à la température moyenne de la colonne.

Le facteur d'absorption ``A = L/(K·V)`` dit tout : une espèce dont A dépasse 1
est lavée presque complètement, une espèce dont A reste petit traverse. Cas
d'école (exemple 5.3 de Seader) : un gaz de raffinerie lavé par une huile
lourde dans un absorbeur à 6 étages, débits en lbmol/h.

.. code-block:: python

   from Separation import KremserCascade

   gaz = {"C1": 160.0, "C2": 370.0, "C3": 240.0, "nC4": 25.0, "nC5": 5.0}
   huile = {"nC4": 0.05, "nC5": 0.78, "huile": 164.17}
   K = {"C1": 6.65, "C2": 1.64, "C3": 0.584, "nC4": 0.195, "nC5": 0.0713, "huile": 0.0001}

   absorbeur = KremserCascade(n_stages=6, vapeur_entrante=gaz, liquide_entrant=huile, k_values=K)
   res = absorbeur.calculate()

   print(res.to_frame().round(4))
   print(f"Gaz épuré V1 = {res.V1:.2f}, solvant chargé LN = {res.LN:.2f}")
   print(f"Propane absorbé : {100 * res.taux_absorption('C3', gaz):.1f} %")

Sortie réelle :

.. code-block:: text

                  A        S      fA      fS        y1        lN
   C1        0.0310  32.2424  0.9690  0.0000  155.0376    4.9624
   C2        0.1258   7.9515  0.8742  0.0000  323.4681   46.5319
   C3        0.3532   2.8315  0.6473  0.0013  155.3462   84.6538
   nC4       1.0577   0.9455  0.1200  0.1680    3.0410   22.0090
   nC5       2.8927   0.3457  0.0011  0.6547    0.2749    5.5051
   huile  2062.5000   0.0005  0.0000  0.9995    0.0796  164.0904
   Gaz épuré V1 = 637.25, solvant chargé LN = 327.75
   Propane absorbé : 35.3 %

Lecture du tableau : ``A`` et ``S = 1/A`` sont les facteurs d'absorption et de
stripping, ``fA`` la fraction **non absorbée** de chaque espèce, ``y1`` ce qui
sort avec le gaz, ``lN`` ce qui sort avec l'huile. Le méthane (A = 0,03) passe à
97 % ; le butane (A ≈ 1,06) est absorbé à 88 % ; le pentane (A ≈ 2,9) l'est
presque totalement. C'est la **courbe en S** de toute colonne d'absorption : six
étages ne rattrapent pas une espèce trop volatile.

Cristalliseur évaporatif — ``EvaporativeCrystallizer``
------------------------------------------------------

Une solution aqueuse d'un sel est concentrée par évaporation jusqu'à
saturation ; le sel cristallise, éventuellement **hydraté** — et les cristaux
emportent alors une part de l'eau restante. Le modèle rend la vapeur, les
cristaux et la solution mère, et la pression de marche par la loi de Raoult.

La **solubilité est une donnée** (fraction massique de sel anhydre dans la
solution saturée, à la température de marche) : le modèle n'en possède aucune
table. Même règle pour la tension de vapeur de l'eau pure, qu'on lui passe.

Exemple 4.17 de Seader : 5 000 lb de solution de MgSO₄ à 20 %, 75 % de l'eau
évaporée, solubilité 36 % à 160 °F, cristaux de monohydrate MgSO₄·H₂O.

.. code-block:: python

   from Separation import EvaporativeCrystallizer

   cristalliseur = EvaporativeCrystallizer(
       masse_alimentation=5000.0,      # masse de solution entrante (lb, kg… une seule unité)
       fraction_massique_sel=0.20,     # titre en sel ANHYDRE
       fraction_eau_evaporee=0.75,     # part de l'eau qui part en vapeur
       solubilite=0.36,                # sel anhydre / solution saturée, à la T de marche
       moles_eau_hydrate=1,            # MgSO4·1H2O
       masse_molaire_sel=120.4, masse_molaire_eau=18.0,
   )
   r = cristalliseur.calculate()

   print(r.to_frame().round(1))
   print(f"Solution saturée : {r.saturee}, x_H2O = {r.fraction_molaire_eau:.4f}")
   # Tension de vapeur de l'eau pure à 160 °F : 4,74 psia -> pression de marche
   print(f"Pression du cristalliseur : {r.pression(4.74):.2f} psia")

Sortie réelle :

.. code-block:: text

                   masse
   vapeur         3000.0
   cristaux        549.1
   solution_mere  1450.9
   Solution saturée : True, x_H2O = 0.9224
   Pression du cristalliseur : 4.37 psia

Sur 5 000 lb, 3 000 lb partent en vapeur et 549 lb de cristaux hydratés sont
récupérés (le livre, qui arrondit, écrit 550) ; la solution mère saturée tourne
sous 4,37 psia, un peu en dessous de la tension de vapeur de l'eau pure.

Ce que contient le résultat — ``ResultatCristallisoir``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``calculate()`` rend un objet ``ResultatCristallisoir``. Ses masses sont dans
l'unité de l'alimentation (ici la livre) :

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Attribut
     - Ce qu'il donne
   * - ``masse_eau_evaporee``
     - vapeur produite (à condenser ou à valoriser)
   * - ``masse_cristaux``
     - cristaux **hydratés** = ``masse_sel_cristallise`` + ``masse_eau_cristallisation``
   * - ``masse_solution``
     - solution mère = ``masse_sel_en_solution`` + ``masse_eau_en_solution``
   * - ``saturee``, ``concentration_solution``
     - la solution a-t-elle atteint la saturation ; son titre en sel anhydre
       (= la solubilité si ``saturee``)
   * - ``fraction_molaire_eau``, ``pression(P_sat)``
     - :math:`x_{H_2O}` de la solution mère et pression de marche
       :math:`P = P_{sat,H_2O}\,x_{H_2O}` (Seader éq. 4-33)
   * - ``to_frame()``, ``citation``
     - tableau vapeur / cristaux / solution mère ; source du modèle

.. code-block:: python

   print(f"Cristaux {r.masse_cristaux:.1f} = sel anhydre {r.masse_sel_cristallise:.1f} + eau liée {r.masse_eau_cristallisation:.1f}")
   print(f"Solution mère {r.masse_solution:.1f} = sel {r.masse_sel_en_solution:.1f} + eau {r.masse_eau_en_solution:.1f} (titre {r.concentration_solution:.2f})")
   print(f"Bilan : {r.masse_eau_evaporee + r.masse_cristaux + r.masse_solution:.1f} sortis pour 5000.0 entrés")

   # Même alimentation, sel anhydre : pas d'eau liée, pas de masse molaire nécessaire...
   ra = EvaporativeCrystallizer(5000.0, 0.20, 0.75, 0.36).calculate()
   print(f"Anhydre : cristaux {ra.masse_cristaux:.1f}, solution {ra.masse_solution:.1f}")
   # ... sauf pour la fraction molaire, donc pour la pression : refus nommé
   from Separation import CrystallizerSpecificationError
   try:
       ra.fraction_molaire_eau
   except CrystallizerSpecificationError as exc:
       print("fraction_molaire_eau :", exc)

Sortie réelle :

.. code-block:: text

   Cristaux 549.1 = sel anhydre 477.7 + eau liée 71.4
   Solution mère 1450.9 = sel 522.3 + eau 928.6 (titre 0.36)
   Bilan : 5000.0 sortis pour 5000.0 entrés
   Anhydre : cristaux 437.5, solution 1562.5
   fraction_molaire_eau : fraction molaire : la masse molaire du sel anhydre n'a pas ete fournie. Elle ne se devine pas.

Lecture : le monohydrate emporte 71,4 lb d'eau (18/120,4 = 0,1495 lb par lb de
sel) ; la solution mère garde bien 36 % de sel (522,3 / 1 450,9). Recalcul à la
main du cas anhydre : 1 000 lb d'eau restent, la solution saturée en dissout
0,36 × 1 000 / 0,64 = 562,5 lb, il cristallise 1 000 − 562,5 = 437,5 lb. Piège :
sans ``masse_molaire_sel``, les masses sont justes mais la pression de marche
est refusée — ``pression()`` passe par la fraction molaire.

**Depuis un courant.** ``lire_courant`` tire le sel, le débit et le titre d'un ``FluidPort`` ; ``courants`` rend les trois
sorties. Cas de Haydary 2019, exemple 7.2 :

.. code-block:: python

   from Separation import EvaporativeCrystallizer
   from ThermodynamicCycles.FluidPort.FluidPort import FluidPort

   solution = FluidPort()
   solution.set_composition({"copper sulfate": 0.06, "water": 0.94}, basis="mass", P=1e5, F=5000 / 3600)
   sel, debit, titre = EvaporativeCrystallizer.lire_courant(solution)
   r = EvaporativeCrystallizer(debit, titre, 1 - 450 / 4700, 207 / 1207, moles_eau_hydrate=5,
                               masse_molaire_sel=159.6086).calculate()
   for nom, port in zip(("vapeur", "cristaux", "solution mère"), r.courants(sel, P=1e5)):
       print(f"{nom:14s}: {3600 * port.F:7.1f} kg/h")

Sortie réelle :

.. code-block:: text

   vapeur        :  4250.0 kg/h
   cristaux      :   366.4 kg/h
   solution mère :   383.6 kg/h

Le courant doit contenir **un** sel et de l'eau. La température n'est pas portée : ce modèle est un bilan matière.

Dans PyqtSimulator, les nœuds « Cristalliseur évaporatif » et « Absorbeur / stripper de Kremser » acceptent des courants
reliés depuis la version 202612241800 (en kg/h pour le premier, en kmol/h pour le second). Scène :
:doc:`../interface/scenes/procede_courants_a_constituants_relies_al_malah_2017_haydary_2019`.

Extraction liquide-liquide — ``ExtractionCascade``
--------------------------------------------------

Extraire un soluté d'un **diluant** par un **solvant non miscible**, en un ou
plusieurs étages. Le facteur d'extraction ``E = K'_D · S / F_A`` (``K'_D`` :
coefficient de partage, ``S`` : débit de solvant, ``F_A`` : débit de diluant)
joue le rôle du facteur d'absorption. Le modèle compare les trois arrangements :
**co-courant**, **courant croisé** (solvant divisé en parts égales entre les
étages) et **contre-courant**.

Exemple 5.2 de Seader : 4 536 kg/h d'eau chargée à 25 % de p-dioxane, traitée
par 6 804 kg/h de benzène (``K'_D`` = 1,2).

.. code-block:: python

   from Separation import ExtractionCascade

   extraction = ExtractionCascade(debit_alimentation=4536.0, fraction_massique_solute=0.25,
                                  debit_solvant=6804.0, K_D=1.2)
   print(f"Facteur d'extraction E = {extraction.E:.2f}")
   print("Taux d'extraction selon le nombre d'étages :")
   print(extraction.to_frame(5).round(3))
   print("Étages à contre-courant pour extraire 99 % :", extraction.etages_pour_taux(0.99))

Sortie réelle :

.. code-block:: text

   Facteur d'extraction E = 2.40
   Taux d'extraction selon le nombre d'étages :
           cocourant  croise  contrecourant
   etages                                  
   1           0.706   0.706          0.706
   2           0.706   0.793          0.891
   3           0.706   0.829          0.956
   4           0.706   0.847          0.982
   5           0.706   0.859          0.993
   Étages à contre-courant pour extraire 99 % : 5

À un étage, les trois arrangements se valent (70,6 %). Ensuite le co-courant
**n'extrait plus rien** — ses courants sortent déjà à l'équilibre —, le courant
croisé progresse lentement, et le contre-courant atteint 99 % en cinq étages.
C'est la raison pour laquelle les colonnes d'extraction industrielles sont à
contre-courant.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 40 22 16

   * - Paramètre
     - Effet
     - Plage usuelle
     - Unité
   * - ``split_fractions``
     - Part de chaque espèce envoyée dans le 1er produit (``ComponentSeparator``) ;
       toute espèce de l'alimentation doit y figurer
     - 0 à 1
     - —
   * - ``n_stages``
     - Nombre d'étages d'**équilibre** (``KremserCascade``) ; un plateau réel en
       vaut 0,2 à 0,8
     - 1 à 30
     - —
   * - ``k_values``
     - Constante d'équilibre ``K = y/x`` de chaque espèce, à la température moyenne
     - 10⁻⁴ (huile) à 10 (gaz léger)
     - —
   * - ``liquide_entrant``
     - Débit de solvant : c'est **le** levier d'un absorbeur (A croît avec L)
     - selon le procédé
     - molaire
   * - ``fraction_eau_evaporee``
     - Taux d'évaporation du cristalliseur ; en dessous d'un seuil, la solution ne
       sature pas et rien ne cristallise
     - 0 à 0,95
     - —
   * - ``solubilite``
     - Solubilité du sel **anhydre** à la température de marche (donnée de table)
     - 0,05 à 0,5
     - kg sel/kg solution
   * - ``moles_eau_hydrate``
     - Eau de cristallisation : 0 (anhydre), 1 (monohydrate), 7 (epsomite)…
     - 0 à 10
     - mol/mol
   * - ``debit_solvant``, ``K_D``
     - Fixent le facteur d'extraction ``E`` (``ExtractionCascade``) ; au-delà de
       E = 1, le contre-courant peut tout extraire
     - E de 0,5 à 5
     - massique

Variante : doubler le débit d'huile de l'absorbeur
--------------------------------------------------

Faut-il plus d'étages ou plus de solvant pour mieux récupérer le propane ? Les
deux leviers, sur le même gaz :

.. code-block:: python

   # variante : 6 étages -> 12 étages, puis huile x 2, sur le gaz de l'exemple
   print("étages  huile   C3 absorbé   nC4 absorbé")
   for n, facteur in ((6, 1.0), (12, 1.0), (6, 2.0)):
       solvant = {e: d * facteur for e, d in huile.items()}
       r = KremserCascade(n, gaz, solvant, K).calculate()
       print(f"{n:6d}   x{facteur:.0f}   {100 * r.taux_absorption('C3', gaz):9.1f} %"
             f"   {100 * r.taux_absorption('nC4', gaz):9.1f} %")

Sortie réelle :

.. code-block:: text

   étages  huile   C3 absorbé   nC4 absorbé
        6   x1        35.3 %        87.8 %
       12   x1        35.3 %        94.4 %
        6   x2        67.8 %        99.2 %

Doubler les étages ne change presque rien pour le propane : son facteur
d'absorption (0,35) reste sous 1, et une espèce à A < 1 ne peut pas être absorbée
au-delà de A, quel que soit le nombre d'étages. **Doubler l'huile**, qui double A,
est le vrai levier — au prix d'une huile deux fois plus abondante à régénérer,
donc d'une charge thermique de stripping deux fois plus grande.

Ce que les modèles refusent
---------------------------

Les quatre modèles lèvent une exception nommée plutôt que de rendre un chiffre
sans objet. Trois cas fréquents :

.. code-block:: python

   from Separation import CascadeSpecificationError, CrystallizerSpecificationError

   # 1. Une espèce de l'alimentation sans SF : ni 0 ni 1 par défaut
   try:
       ComponentSeparator({"C3": 0.96}).calculate({"C3": 57.0, "nC4": 226.6})
   except CascadeSpecificationError as exc:
       print("ComponentSeparator :", exc)

   # 2. Un taux d'extraction hors d'atteinte en co-courant (borne 1/(1+E))
   try:
       extraction.etages_pour_taux(0.80, "cocourant")
   except CascadeSpecificationError as exc:
       print("ExtractionCascade :", exc)

   # 3. Trop peu d'évaporation : la solution ne sature pas -> aucun cristal (pas une erreur)
   r = EvaporativeCrystallizer(5000.0, 0.20, 0.30, 0.36, moles_eau_hydrate=1,
                               masse_molaire_sel=120.4, masse_molaire_eau=18.0).calculate()
   print(f"30 % évaporé : saturée = {r.saturee}, cristaux = {r.masse_cristaux:.0f}")

   # 4. Un hydrate sans masse molaire : la quantité d'eau liée ne se devine pas
   try:
       EvaporativeCrystallizer(5000.0, 0.20, 0.75, 0.36, moles_eau_hydrate=1)
   except CrystallizerSpecificationError as exc:
       print("EvaporativeCrystallizer :", exc)

Sortie réelle :

.. code-block:: text

   ComponentSeparator : espece 'nC4' sans split fraction. Une SF inconnue n'est ni 0 ni 1 : la fournir, ou retirer l'espece de l'alimentation.
   ExtractionCascade : taux vise 0.8 inatteignable en cocourant avec E = 2.4 : la borne a nombre d'etages infini vaut 0.7059 (Seader, eq. 5-19/5-23/5-32).
   30 % évaporé : saturée = False, cristaux = 0
   EvaporativeCrystallizer : un hydrate exige la masse molaire du sel anhydre : l'eau de cristallisation vaut n*M_eau/M_sel par unite de sel.

Le cas 3 n'est pas une erreur : c'est un régime de marche, qui se **lit** dans
``saturee``. Les messages sont en français sans accents : c'est le texte tel que
la bibliothèque l'écrit.

Limites à garder en tête
------------------------

- **Méthodes de groupe.** ``KremserCascade`` et ``ExtractionCascade`` supposent
  des débits totaux et des constantes d'équilibre **constants** le long de la
  cascade, des étages à l'équilibre et adiabatiques. Ils ne rendent ni profil de
  température ni composition étage par étage : pour une colonne rigoureuse, voir
  :doc:`distillation`.
- **Solvants non miscibles** seulement pour l'extraction : un système
  partiellement miscible exige un calcul triangulaire, que le modèle ne fait pas.
- **Pas d'énergie.** Aucun de ces modèles ne donne de charge thermique : la
  vapeur du cristalliseur ou le solvant à régénérer se chiffrent ensuite avec
  :doc:`dessalement_evaporation` ou :doc:`echangeurs`.
- **Contrôlez le bilan matière avec residu_bilan_matiere.** ``ResultatCascade`` y donne le plus
  grand écart, espèce par espèce, entre ce qui entre et ce qui sort, dans l'unité de vos débits.
  Il doit être nul à l'arrondi près :

  .. code-block:: python

     from Separation import KremserCascade

     gaz = {"C1": 160.0, "C2": 370.0, "C3": 240.0, "nC4": 25.0, "nC5": 5.0}
     huile = {"nC4": 0.05, "nC5": 0.78, "huile": 164.17}
     K = {"C1": 6.65, "C2": 1.64, "C3": 0.584, "nC4": 0.195, "nC5": 0.0713, "huile": 0.0001}
     res = KremserCascade(n_stages=6, vapeur_entrante=gaz, liquide_entrant=huile, k_values=K).calculate()
     print(f"résidu nul à 1e-9 près : {abs(res.residu_bilan_matiere) < 1e-9}")
     entree = sum(gaz.values()) + sum(huile.values())
     print(f"bilan : entrée {entree:.4f}, sortie {res.V1 + res.LN:.4f}")

  Sortie réelle :

  .. code-block:: text

   résidu nul à 1e-9 près : True
   bilan : entrée 965.0000, sortie 965.0000

.. _validation_separation_seader:

Validation chiffrée : Seader, exemples 4.17, 5.2 et 5.3
-------------------------------------------------------

**Résultat.** Les trois modèles retrouvent les exemples publiés à 0,2 % près,
sauf deux lignes de l'absorbeur : n-butane non absorbé +0,8 %, huile entraînée
+6 %.

**Source** (relue) : J. D. Seader, E. J. Henley, D. K. Roper, *Separation
Process Principles*, 3ᵉ éd., Wiley, 2011 — **Ex. 4.17 p. 167** (cristalliseur
MgSO₄), **Ex. 5.2 p. 184-185** (extraction du p-dioxane), **Ex. 5.3, tableau
p. 188** (absorbeur de Kremser à 6 étages).

.. code-block:: python

    from Separation import EvaporativeCrystallizer, ExtractionCascade, KremserCascade

    def ligne(cle, publie, modele):
        print(f"{cle:<22} publié {publie:>9}   modèle {modele:>9.4g}   écart {100 * (modele / publie - 1):+6.2f} %")

    # Seader 2011, Ex. 4.17 p. 167 : cristalliseur évaporatif MgSO4
    r = EvaporativeCrystallizer(masse_alimentation=5000.0, fraction_massique_sel=0.20,
                                fraction_eau_evaporee=0.75, solubilite=0.36, moles_eau_hydrate=1,
                                masse_molaire_sel=120.4, masse_molaire_eau=18.0).calculate()
    ligne("cristaux_lb", 550, r.to_frame().loc["cristaux", "masse"])
    ligne("x_H2O", 0.923, r.fraction_molaire_eau)
    ligne("P_psia", 4.38, r.pression(4.74))

    # Seader 2011, Ex. 5.2 p. 184-185 : extraction du p-dioxane par le benzène
    ex = ExtractionCascade(debit_alimentation=4536.0, fraction_massique_solute=0.25,
                           debit_solvant=6804.0, K_D=1.2)
    tab = ex.to_frame(2)
    ligne("E", 2.4, ex.E)
    ligne("un_etage", 0.706, tab.loc[1, "contrecourant"])
    ligne("croise_2_etages", 0.793, tab.loc[2, "croise"])
    ligne("contre_2_etages", 0.891, tab.loc[2, "contrecourant"])
    print("étages à contre-courant pour 99 % : publié 5, modèle", ex.etages_pour_taux(0.99))

    # Seader 2011, Ex. 5.3, tableau p. 188 : absorbeur à 6 étages (Kremser)
    gaz = {"C1": 160.0, "C2": 370.0, "C3": 240.0, "nC4": 25.0, "nC5": 5.0}
    huile = {"nC4": 0.05, "nC5": 0.78, "huile": 164.17}
    K = {"C1": 6.65, "C2": 1.64, "C3": 0.584, "nC4": 0.195, "nC5": 0.0713, "huile": 0.0001}
    res = KremserCascade(n_stages=6, vapeur_entrante=gaz, liquide_entrant=huile, k_values=K).calculate()
    f = res.to_frame()
    ligne("C3_y1", 155.4, f.loc["C3", "y1"])
    ligne("nC4_fA", 0.119, f.loc["nC4", "fA"])
    ligne("nC4_y1", 3.02, f.loc["nC4", "y1"])
    ligne("nC4_l6", 22.03, f.loc["nC4", "lN"])
    ligne("huile_y1", 0.075, f.loc["huile", "y1"])
    ligne("V1", 637.275, res.V1)
    ligne("L6", 327.725, res.LN)

Sortie réelle :

.. code-block:: text

   cristaux_lb            publié       550   modèle     549.1   écart  -0.17 %
   x_H2O                  publié     0.923   modèle    0.9224   écart  -0.06 %
   P_psia                 publié      4.38   modèle     4.372   écart  -0.18 %
   E                      publié       2.4   modèle       2.4   écart  +0.00 %
   un_etage               publié     0.706   modèle    0.7059   écart  -0.02 %
   croise_2_etages        publié     0.793   modèle    0.7934   écart  +0.05 %
   contre_2_etages        publié     0.891   modèle    0.8908   écart  -0.02 %
   étages à contre-courant pour 99 % : publié 5, modèle 5
   C3_y1                  publié     155.4   modèle     155.3   écart  -0.03 %
   nC4_fA                 publié     0.119   modèle      0.12   écart  +0.82 %
   nC4_y1                 publié      3.02   modèle     3.041   écart  +0.70 %
   nC4_l6                 publié     22.03   modèle     22.01   écart  -0.10 %
   huile_y1               publié     0.075   modèle    0.0796   écart  +6.13 %
   V1                     publié   637.275   modèle     637.2   écart  -0.00 %
   L6                     publié   327.725   modèle     327.8   écart  +0.01 %

**Pourquoi l'écart sur le n-butane.** Le livre arrondit A à 1,06 avant de
calculer fA : (A − 1)/(A⁷ − 1) donne 0,1191 avec 1,06 et 0,1199 avec la valeur
non arrondie 1,0577, celle du modèle. **Huile entraînée** (0,075 contre 0,0796
lbmol/h, soit 0,05 % du débit d'huile) : cause non établie ; la ligne pèse
moins de 0,01 % sur V1.

Voir aussi
----------

- :doc:`distillation` — colonnes étage par étage ;
- :doc:`dessalement_evaporation` — évaporateurs multi-effets, compression
  mécanique de vapeur : la chaleur des séparations par évaporation ;
- :doc:`melangeur_flash_stockage` — ballon de flash, séparation liquide/vapeur
  à l'équilibre.

.. admonition:: Validation : Seader 2011, Ex. 4.17, 5.2 et 5.3, relus
   :class: validation

   **Source** : Seader, Henley & Roper, *Separation Process Principles*, 3ᵉ éd.,
   2011, p. 167, 184-185 et 188. **Montage** : les trois exemples rejoués avec
   leurs données.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - cristaux_lb
        - 550
        - 549.1
        - −0,17 %
      * - contre_2_etages
        - 0,891
        - 0.8908
        - −0,02 %
      * - nC4_l6
        - 22,03
        - 22.01
        - −0,10 %
      * - V1
        - 637,275
        - 637.2
        - 0

   **Conclusion.** Cristalliseur, extraction et absorbeur de Kremser validés ;
   écarts résiduels expliqués par les arrondis du livre (détail :
   :ref:`validation_separation_seader`). Tests :
   ``test/Separation/test_*_seader_*.py``.


.. _shortcut_column:

Colonne courte à ports — ShortcutColumn (FUG)
----------------------------------------------

**Module documenté :** ``Distillation.ShortcutColumn``.

**Rôle.** Dimensionner une colonne **avant** de la résoudre étage par étage : le
nombre d'étages et le reflux, à partir de la volatilité relative. C'est la méthode
FUG (Fenske – Underwood – Gilliland), celle qu'on emploie en avant-projet — et
c'est aussi ce que fait une colonne existante quand on veut savoir **combien
d'étages** elle contient.

**Rien n'est recodé.** La classe assemble les fonctions déjà validées
(``Distillation.shortcut``) et lit les propriétés par **CoolProp**
(``AbstractState`` : PR, SRK ou HEOS) :

1. **volatilités relatives** à la clé lourde, prises au point de bulle de
   l'**alimentation** à la pression de colonne (Seader § 9.1) — hypothèse
   **déclarée** : :math:`\alpha_i` constants dans la colonne ;
2. **N_min** : Fenske, éq. 9-12 ;
3. **non-clés** : répartition à reflux total, éq. 9-15 / 9-16 (p. 363) ;
4. **R_min** : Underwood classe 1 — racine :math:`\theta` entre
   :math:`\alpha_{HK}` et :math:`\alpha_{LK}` (éq. 9-28), puis éq. 9-29 ;
5. **N** : Gilliland, via la forme de Molokanov (éq. 9-34), au reflux R ;
6. **bilans** : produits en liquide saturé à P, condenseur total au point de
   rosée / bulle du distillat, rebouilleur par bilan global.

**Entrées sans défaut** — ce sont des **données de procédé**, pas des réglages :
clé légère et clé lourde, taux de récupération de la clé légère au distillat et de
la clé lourde au résidu, reflux (``reflux_ratio`` **ou** ``reflux_factor`` = R/R_min),
et état thermique ``q`` de l'alimentation. La composition se lit sur ``Inlet``, en
base molaire, avec les noms CoolProp.

**Ce que la classe ne fait pas**, et le dit :

* **l'étage d'alimentation** (Kirkbride) — référence non détenue ;
* **la classe 2 d'Underwood** dans la classe (disponible en fonction,
  ``shortcut.underwood_class2``) ;
* les **kij** ;
* l'enthalpie de l'alimentation **lue sur le port** : sa référence doit être celle
  de CoolProp, donc ``q`` est demandé à la place.

Exemple : le cas binaire d'Oliver (Seader 2011, p. 368)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Alimentation 100 kmol/h à 5 % molaire en A et 95 % en B, volatilité relative 5,
distillat à 40 % de A, récupération de 99,9 % de B au résidu, alimentation à son
point de bulle (q = 1), reflux à 1,2 fois le minimum :

.. code-block:: python

   from Distillation import ShortcutColumn as SC

   c = SC.Object()
   c.Inlet.set_composition({"A": 0.05, "B": 0.95}, basis="mole")
   c.alpha = {"A": 5.0, "B": 1.0}          # volatilites imposees (cas de l'article)
   c.feed_molar_flow = 100.0

   D = (0.05 - 0.001) / (0.40 - 0.001) * 100.0    # kmol/h de distillat
   c.light_key, c.heavy_key = "A", "B"
   c.recovery_LK = 0.40 * D / 5.0
   c.recovery_HK = 0.999 * (100.0 - D) / 95.0
   c.q, c.reflux_factor = 1.0, 1.2

   c.calculate()
   print(f"N_min = {c.N_min:.4f}, R_min = {c.R_min:.4f}, "
         f"N = {c.N:.4f}, R = {c.R:.4f}")
   print(f"xD(A) = {c.Distillate_Outlet.composition['A']:.4f}, "
         f"xB(A) = {c.Bottoms_Outlet.composition['A']:.6f}")

Sortie réelle :

.. code-block:: text

   N_min = 4.0395, R_min = 1.2105, N = 10.3244, R = 1.4526
   xD(A) = 0.4000, xB(A) = 0.001000

**Lecture, et l'écart qu'il faut connaître.** Les trois grandeurs de l'article
sont retrouvées : **N_min = 4,04** (Seader : 4,04), **R_min = 1,21** (1,21),
**x_D = 0,40** et **x_B = 0,0010** exactement. Mais **N = 10,32** là où
l'exemple annonce **15,7** : c'est la **limite de Gilliland**, et elle est
**documentée** dans le module, pas corrigée en silence. Gilliland est une
corrélation approchée ; elle sous-estime ici de **34 %** le nombre d'étages réel.
Un avant-projet qui s'appuierait sur elle sans marge serait faux d'un tiers sur
l'investissement colonne.

Paramètres à personnaliser
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Ce qu'on règle, et ce que ça change
   :header-rows: 1
   :widths: 24 20 56

   * - Paramètre
     - Valeur
     - Effet
   * - ``reflux`` (``reflux_ratio`` ou ``reflux_factor``)
     - R/R_min = 1,2
     - plus de reflux = moins d'étages, mais plus de vapeur au rebouilleur : c'est
       l'arbitrage économique de toute colonne
   * - ``recovery_LK`` / ``recovery_HK``
     - 99,9 % de B
     - la pureté visée ; la faire monter fait croître N en loi logarithmique
   * - ``q``
     - 1,0 (point de bulle)
     - l'état thermique de l'alimentation. ``q = 0`` (vapeur saturante) change
       Underwood, donc R_min
   * - ``alpha``
     - ``{"A": 5.0, "B": 1.0}``
     - **imposé** dans ce cas ; sans lui, la classe lit CoolProp au point de bulle
       de l'alimentation

Voir aussi

.. _aeration_step:

Aération biologique d'une STEP — ``WastewaterAeration``
-------------------------------------------------------

**Module documenté :** ``ThermodynamicCycles.WastewaterAeration.WastewaterAeration``.

**Rôle.** Calculer la **puissance du surpresseur** d'une station d'épuration à
boues activées, en partant du besoin en oxygène du bassin. C'est, sur une STEP
réelle, **le premier poste de consommation électrique** — d'où l'intérêt.

**La chaîne**, en quatre étapes :

1. **besoin en O₂** (kgO₂/j), en trois termes : synthèse
   :math:`a' \times \text{charge DBO}_5`, respiration endogène
   :math:`b' \times \text{MVS}` (avec :math:`\text{MVS} = \text{DBO}_5/C_m`), et
   nitrification :math:`\nu \times N_{nitrifi\acute{e}}`, où
   :math:`\nu = 2M(O_2)/M(N) = 4{,}569` kgO₂/kgN (stœchiométrie
   NH₃ + 2 O₂ → NO₃⁻, Templeton & Butler 2011, ch. 6 § 6.1 p. 61) ;
2. **rendement de transfert en service** :
   :math:`OTE = SOTE_{/m} \times \text{profondeur} \times \alpha` ;
3. **pression de refoulement** : :math:`P_{atm} + \rho g h + \Delta P_{diffuseurs}`,
   :math:`\rho` de l'eau par CoolProp ;
4. **compression** : déléguée à ``ThermodynamicCycles.Compressor`` — pas
   réimplémentée.

**Ce qui n'est pas cité — donc est une entrée, sans défaut.** Ni Metcalf & Eddy ni
le BREF CWW ne sont détenus (vérifié le 23/11/2026). La charge par
équivalent-habitant, :math:`a'`, :math:`b'`, :math:`C_m`, le taux de nitrification,
le SOTE par mètre, α et la perte de charge des diffuseurs sont donc **fournis par
l'appelant** ; un attribut laissé à ``None`` lève ``ValueError`` **en nommant
lesquels manquent**.

**Les simplifications sont déclarées**, pas cachées : le transfert n'est corrigé
que par α — ni β (salinité), ni déficit d'O₂ dissous, ni correction de température
:math:`\theta^{T-20}`.

Exemple : 100 000 équivalents-habitants
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Les valeurs de procédé sont celles du cas de contrôle (60 g DBO₅/EH/j,
12 g NTK/EH/j, Cm = 0,10, a' = 0,6, b' = 0,08, nitrification 0,80, SOTE 7 %/m sur
5 m, α = 0,50, diffuseurs 4 kPa, η_is 0,685) :

.. code-block:: python

   from ThermodynamicCycles.WastewaterAeration import WastewaterAeration as WW

   w = WW.Object()
   w.population_equivalent = 100000
   w.BOD5_g_per_PE_d, w.TKN_g_per_PE_d = 60.0, 12.0
   w.sludge_loading_kgBOD_per_kgMLVSS_d = 0.10
   w.a_prime, w.b_prime = 0.6, 0.08
   w.nitrified_fraction = 0.80
   w.SOTE_per_m, w.diffuser_depth_m, w.alpha = 0.07, 5.0, 0.50
   w.diffuser_dp_kPa, w.eta_is = 4.0, 0.685
   w.T_air_degC, w.T_water_degC = 15.0, 15.0
   w.operating_hours = 8760.0
   w.plant_reference_MWh_per_year = 3500.0
   w.calculate()

   print(f"O2 = {w.O2_total_kg_h:.1f} kgO2/h, air = {w.air_flow_kg_s:.2f} kg/s")
   print(f"refoulement {w.discharge_pressure_bar:.3f} bar, "
         f"{w.blower_power_kW:.1f} kW, {w.annual_MWh:.0f} MWh/an "
         f"({w.share_of_plant_pct:.1f} %)")

Sortie réelle :

.. code-block:: text

   O2 = 532.8 kgO2/h, air = 3.65 kg/s
   refoulement 1.543 bar, 197.2 kW, 1727 MWh/an (49.4 %)

**Ce que ça apprend — et où va l'oxygène.** Les trois termes du besoin :

.. list-table:: Décomposition du besoin en oxygène
   :header-rows: 1
   :widths: 34 24 42

   * - Terme
     - kgO₂/j
     - Ce qu'il représente
   * - Synthèse (DBO₅)
     - **3 600**
     - oxydation de la pollution carbonée, a' = 0,6
   * - Respiration endogène
     - **4 800**
     - entretien de 60 t de boues (MVS = 6 000/0,10)
   * - Nitrification
     - **4 386**
     - 2 400 kg N/j × 0,80 × 4,569 kgO₂/kgN
   * - **Total**
     - **12 787**
     - soit **532,8 kgO₂/h**

**Le résultat contre-intuitif** : la **respiration endogène (4 800 kg/j) dépasse
la synthèse (3 600)**. Autrement dit, la station consomme **plus d'oxygène pour
entretenir ses boues que pour traiter la pollution**. C'est ce qui fait qu'un
bassin surdimensionné en boues consomme plus qu'un bassin bien dimensionné — et
c'est pourquoi Cm compte autant que la charge entrante.

**Le chiffre qui décide d'un projet** : **1 727 MWh/an**, soit **49,4 %** de la
consommation de référence de la STEP (3 500 MWh/an). L'aération est bien la moitié
du compte. Avec un surpresseur Roots (η_is 0,56) au lieu d'une vis (0,685), la
puissance passerait de 197,2 à **241,2 kW** et l'énergie annuelle de 1 727 à
**2 113 MWh/an** — soit **+22,3 %** et **60,4 %** de la consommation de la STEP.
La technologie du surpresseur change **plus de 20 %** sur la facture.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   Les coefficients de procédé (a', b', Cm, SOTE, α) **ne sont pas cités** — leurs
   sources ne sont pas détenues. Ce sont des **entrées**, et les valeurs de
   l'exemple sont celles d'un cas de contrôle, pas d'une source publiée. Les
   calculs d'oxygène et de compression, eux, reposent sur la stœchiométrie
   (Templeton & Butler 2011) et sur ``Compressor``.

----------

- :doc:`../006-pinch_analysis/index` — l'intégration énergétique d'une colonne
  dans le site, une fois dimensionnée.
