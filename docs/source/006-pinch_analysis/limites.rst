.. _pinch_limites:

Annexe B — Cas limites, refus et relevé automatique
===================================================

À quoi ça sert
--------------

Cette page dit **quand l'étude de pincement ne s'applique pas**, ce que le
module refuse de calculer, et comment éviter la saisie manuelle des flux. Toutes
les sorties sont mesurées sur la bibliothèque : aucun cas n'est décrit de
mémoire.

Problème à seuil — une seule utilité, aucun pincement
------------------------------------------------------

Un procédé dit *à seuil* (``threshold problem``, Kemp 2007) n'a pas de pincement
interne : la GCC ne touche zéro qu'à une extrémité. Le module le **nomme**
(``pinch_case = 'seuil'``, ``has_pinch = False``) au lieu de présenter une
extrémité de courbe comme un pincement.

.. code-block:: python

   import pandas as pd
   from PinchAnalysis import PinchAnalysis

   # seuil : tout le froid peut être chauffé par le chaud, plus d'utilité chaude.
   df = pd.DataFrame({
       'id': [1, 2, 3], 'name': ['H1', 'H2', 'C1'],
       'Ti': [250, 200, 20], 'To': [60, 40, 200],
       'mCp': [1.0, 1.0, 1.0], 'dTmin2': [10] * 3,
   })
   seuil = PinchAnalysis.Object(df)
   print(f"cas : {seuil.pinch_case}   pincement interne : {seuil.has_pinch}")
   print(f"Qh,min : {seuil.Heating_duty} kW   Qc,min : {seuil.Cooling_duty} kW")
   print(f"frontière à zéro : {[float(t) for t in seuil.Pinch_Temperatures]}")

Sortie réelle :

.. code-block:: text

   cas : seuil   pincement interne : False
   Qh,min : 0 kW   Qc,min : 170.0 kW
   frontière à zéro : [240.0]

**Lecture.** ``Qh,min = 0`` : les flux chauds suffisent à chauffer les froids.
Il n'y a **pas** de règle de séparation à respecter — le design d'échangeurs est
contraint par les températures, pas par un pincement. ``Pinch_Temperature``
reste renseignée (240 °C) pour que les méthodes aval fonctionnent, mais
``has_pinch`` dit qu'elle n'a pas le sens d'un pincement.

.. figure:: ../images/006_pinch_limites_gcc.svg
   :alt: GCC du problème à seuil et du pincement unique

   Les deux cas limites en courbe. À gauche le **seuil** : la GCC ne revient
   pas à zéro, elle s'arrête à l'extrémité (Qh,min = 0, tout le chaud suffit) ;
   à droite le **pincement unique**, qui passe par zéro à 110 °C (décalé),
   d'où Qh,min = 170 kW et Qc,min = 60 kW. C'est la forme de la courbe qui
   dit à quel cas on a affaire — ``pinch_case`` et ``has_pinch`` le nomment.

Pincement multiple — plusieurs points à zéro
--------------------------------------------

Quand la GCC touche zéro plusieurs fois, il y a **plusieurs** pincements :
chaque zone entre deux points est indépendante, et un design qui n'en respecte
qu'un seul ne respecte pas l'autre. ``pinch_case`` vaut alors ``'multiple'``,
la liste complète est dans ``Pinch_Temperatures``, et ``Pinch_Temperature``
(singulier) ne rend que la première, pour compatibilité.

Le module détecte ce cas avec une tolérance **relative** à l'amplitude de la
GCC (1e-9), sans quoi une somme cumulée de flottants ne tomberait jamais
exactement à zéro. Si aucun point n'est atteint, il lève ``NoPinchFoundError``
au lieu de rendre un ``IndexError`` nu.

Le fragment ci-dessous produit, lui, un pincement **unique** — lire la sortie
est la meilleure façon de ne pas se tromper de cas :

.. code-block:: python

   # quatre flux qui ne créent qu'un seul passage par zéro
   df = pd.DataFrame({
       'id': [1, 2, 3, 4], 'name': ['H1', 'H2', 'C1', 'C2'],
       'Ti': [200, 120, 60, 100], 'To': [100, 40, 150, 300],
       'mCp': [1.0, 1.0, 1.0, 1.0], 'dTmin2': [10] * 4,
   })
   multiple = PinchAnalysis.Object(df)
   print(f"cas : {multiple.pinch_case}")
   print(f"pincements (décalés) : {[float(t) for t in multiple.Pinch_Temperatures]}")
   print(f"Qh,min : {multiple.Heating_duty} kW   Qc,min : {multiple.Cooling_duty} kW")

Sortie réelle :

.. code-block:: text

   cas : unique
   pincements (décalés) : [110.0]
   Qh,min : 170.0 kW   Qc,min : 60.0 kW

**Lecture.** La cascade ne repasse par zéro **qu'une fois** (110 °C) : ce
tableau n'a qu'un pincement. Deux pincements exigent que la GCC retouche zéro
après un écart — c'est le cas des sites à plusieurs niveaux de vapeur, où la
zone basse est déjà équilibrée par elle-même. Le module les compte et les rend
tous : ne vous fiez jamais à ``Pinch_Temperature`` (la première valeur) pour
conclure qu'il n'y en a qu'un, lisez ``pinch_case``.

Flux isotherme — un ``mCp`` qui n'existe pas
--------------------------------------------

Un palier de condensation ou de vaporisation échange une enthalpie **à
température constante** : aucun ``mCp`` fini ne le représente.
``PinchAnalysis.Object`` ne le détecte pas — il le classe froid et lui donne
une puissance nulle, ce qui le fait disparaître de l'étude sans message. Le
relevé automatique (:ref:`plus bas <pinch_inventaire>`) le refuse, lui, par
``IsothermalStreamError``.

.. code-block:: python

   # alimenter l'objet avec un flux isotherme : accepté, mais puissance nulle
   df = pd.DataFrame({'id': [1, 2], 'name': ['H1', 'condenseur'],
                       'Ti': [200, 80], 'To': [50, 80],
                       'mCp': [3.0, 2.0], 'dTmin2': [5, 5],
                       'integration': [True, True]})
   isotherme = PinchAnalysis.Object(df)
   print(isotherme.stream_list[['name', 'Ti', 'To', 'StreamType', 'delta_H']])

Sortie réelle :

.. code-block:: text

   name   Ti  To StreamType  delta_H
   0   H1  200  50         HS   -450.0
   1   condenseur   80  80         CS      0.0

Le condensateur (2 kW/K × 0 K) pèse **0 kW** : dans une étude réelle, écartez-le
(``integration = False``) ou représentez son palier par un flux séparé à
enthalpie imposée.

Table incomplète
----------------

Aucune valeur par défaut n'est inventée pour une colonne absente : ``Object``
s'arrête au premier nom manquant.

.. code-block:: python

   from PinchAnalysis import PinchAnalysis

   try:
       PinchAnalysis.Object(pd.DataFrame({'name': ['H1', 'C1'], 'Ti': [200, 20],
                                          'To': [50, 150], 'mCp': [3.0, 2.0]}))
   except KeyError as exc:
       print("refus : colonne absente", exc)

Sortie réelle :

.. code-block:: text

   refus : colonne absente 'dTmin2'

Relevé automatique des flux d'une scène
---------------------------------------

.. _pinch_inventaire:

Saisir la table à la main est la principale source d'erreur : un débit en kg/h
pris pour du kg/s change toute l'étude sans la rendre fausse en apparence. Le
module ``PinchAnalysis.stream_inventory`` relève les flux **directement sur les
modèles déjà calculés**. Il est headless (aucun import Qt) : l'IHM n'en est
qu'une surcouche.

.. code-block:: python

   from ThermodynamicCycles.HEX import TwoStreamEffectivenessNTUHEX
   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI
   from PinchAnalysis import stream_inventory as si

   def echangeur(T_chaud, T_froid, UA=5000.0):
       hex_ = TwoStreamEffectivenessNTUHEX()
       hex_.UA = UA
       hex_.Inlet1.fluid, hex_.Inlet1.P, hex_.Inlet1.F = "water", 3e5, 1.0
       hex_.Inlet1.h = ThermoPropsSI("H", "P", 3e5, "T", T_chaud + 273.15, "water")
       hex_.Inlet2.fluid, hex_.Inlet2.P, hex_.Inlet2.F = "water", 3e5, 1.2
       hex_.Inlet2.h = ThermoPropsSI("H", "P", 3e5, "T", T_froid + 273.15, "water")
       hex_.calculate()
       return hex_

   flux = si.inventory([("Chaud", echangeur(170, 20)),
                        ("Froid", echangeur(150, 80))], dTmin2=5.0)
   for f in flux:
       print(f"{f.id} {f.name} {f.stream_type} {f.Ti:.1f} {f.To:.1f} °C")

**Sortie réelle** (les noms portent le côté du port relevé) :

.. code-block:: text

   1 Chaud (1) HS 170.0 133.5 °C
   2 Chaud (2) CS 20.0 72.5 °C
   3 Froid (1) HS 150.0 133.5 °C
   4 Froid (2) CS 80.0 104.8 °C

Chaque échangeur porte **deux** flux (côté 1 et côté 2), de puissances égales :
l'inventaire lit les ports ``Inlet1``/``Outlet1`` et ``Inlet2``/``Outlet2``.
Le ``mCp`` est **équivalent** (``|ṁ·Δh| / |ΔT|``) : il restitue exactement
l'enthalpie, donc les utilités et la récupération, mais il linéarise la courbe
du flux entre ses deux extrémités ; ``linearized`` et ``phase_change`` le
signalent.

La table produite est **celle qu'attend** ``PinchAnalysis.Object`` :

.. code-block:: python

   df_flux = si.to_dataframe(flux)
   etude = PinchAnalysis.Object(df_flux, U=500.0)
   print(f"Qh,min : {etude.Heating_duty}   Qc,min : {round(etude.Cooling_duty, 6)}"
         f"   récupération : {round(etude.heat_recovery, 2)} kW")

   # le comportement « ProSim » : décocher les flux chauds retire le froid du bilan
   chauds = [f.name for f in flux if f.stream_type == "HS"]
   restreint = PinchAnalysis.Object(si.to_dataframe(si.select(flux, chauds)), U=500.0)
   print(f"chauds seuls : {restreint.rowCount} flux, récupération {restreint.heat_recovery} kW")

Sortie réelle :

.. code-block:: text

   Qh,min : 0   Qc,min : 0.0   récupération : 388.82 kW
   chauds seuls : 2 flux, récupération 0.0 kW

Sans aucun flux froid, il n'y a rien à récupérer : tout part en utilité froide.
C'est le comportement attendu — décocher un flux doit changer le résultat,
sinon la case ne sert à rien.

Le piège que le module écarte tout seul : **toute variation de température n'est
pas un flux**. Un compresseur porte son air de 20 à 288 °C, mais par le
**travail** : le compter comme flux froid ferait dimensionner un chauffage qui
n'existe pas. ``classify`` reconnaît les machines et les écarte ; un modèle
non classé est relevé **décocé**, à l'utilisateur de trancher.

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Compressor import Compressor
   from ThermodynamicCycles.Connect import Fluid_connect

   source = Source.Object()
   source.Ti_degC, source.fluid, source.Pi_bar, source.F_Sm3h = 20, "air", 1.0, 2000
   source.calculate()
   comp = Compressor.Object()
   comp.eta_is, comp.HP = 0.8, 7e5
   Fluid_connect(comp.Inlet, source.Outlet)
   comp.calculate()

   print("classe       :", si.classify(comp))
   print("flux relevés :", len(si.streams_of_model(comp)))
   print(f"air comprimé : {comp.Inlet.T - 273.15:.1f} -> {comp.Outlet.T - 273.15:.1f} °C")

Sortie réelle :

.. code-block:: text

   classe       : work
   flux relevés : 0
   air comprimé : 20.0 -> 288.4 °C

Un **refroidisseur** en aval de ce compresseur, lui, est un échangeur : son flux
est relevé normalement. C'est lui qui se récupère.

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1
   :widths: 30 50 20

   * - Paramètre
     - Effet
     - Valeur / plage
   * - ``inventory(models, dTmin2=5.0)``
     - ``models`` : modèles « nus », ou couples ``(nom, modèle)`` — le nom devient
       celui de la scène
     - ``dTmin2`` en K
   * - ``streams_of_model(modele, skip_isothermal=True)``
     - Les flux d'**un** modèle ; un palier isotherme est écarté au lieu de faire
       échouer tout l'inventaire
     - ``skip_isothermal=False`` pour lever
   * - ``select(flux, noms)``
     - Applique le choix de l'utilisateur : seuls les noms listés sont intégrés
     - liste de noms
   * - ``ambient_cooling_stream(nom, T, T_amb, mCp)``
     - Flux de refroidissement vers l'**ambiance** (aéroréfrigérant, tour) :
       ``kind='ambient'``, une utilité froide et non une source valorisable
     - ``T > T_amb``, sinon ``ValueError``
   * - ``isothermal_streams(modele)``
     - Les paliers écartés, avec leur motif — pour ne pas les perdre sans le savoir
     - —

Variante : un flux de refroidissement vers l'ambiance
-----------------------------------------------------

Un aéroréfrigérant rejette sa chaleur à l'air. Il ne se récupère pas : c'est une
**utilité froide**, et l'inventaire le marque ``kind='ambient'`` pour que
l'étude ne le compte pas comme une source de chaleur valorisable.

.. code-block:: python

   # variante : un rejet vers l'ambiance, déclaré comme utilité froide
   ambiance = si.ambient_cooling_stream("Aéroréfrigérant", 70.0, 25.0, 3.0)
   print(ambiance.kind, ambiance.stream_type, f"{ambiance.duty_kW} kW")

Sortie réelle :

.. code-block:: text

   ambient HS 135.0 kW

L'IHM
-----

L'interface ``PyqtSimulator`` porte le même calcul, sans Python :

- nœud **« Étude de pincement »** (op 960, autonome, sans port) : il balaye la
  scène, relève les flux avec ``stream_inventory``, affiche ceux qu'il a cochés
  et ceux qu'il a décocés, et publie les quatre chiffres (besoin chaud, besoin
  froid, récupération, température de pincement en °C décalés). Champs :
  ``ΔTmin``, ``U``, température et ``mCp`` du refroidissement vers l'ambiance,
  et la liste des flux exclus ;
- nœud **échangeur de pincement** (op 410) pour un appariement donné.

Le relevé est le même que celui décrit plus haut : une étude faite dans l'IHM se
rejoue en script, et réciproquement.

Ce que le module ne fait pas, et pourquoi
-----------------------------------------

- **Il ne modifie pas le procédé.** Diminuer un pincement en repressurisant une
  colonne ou en changeant une température cible change les flux : c'est une
  décision de conception, pas un résultat de calcul.
- **Il ne calcule pas les propriétés des flux.** Le ``mCp`` est fourni (table) ou
  relevé sur les ports (inventaire) ; un mélange, un changement d'état ou un
  ``cp`` très variable doit être découpé en tronçons par l'utilisateur.
- **Il ne tient pas compte de la dynamique.** Une condensation discontinue, un
  batch, une charge saisonnière : l'étude est en régime permanent à charge
  nominale. Une analyse de pincement **temporelle** (courbes composites par
  période) se construit en rejouant l'étude sur chaque période.
- **Il ne rend pas d'``UA`` exact pour une géométrie.** Les aires proposées
  supposent un ``U`` unique et ne tiennent compte ni des corrections de
  calandre, ni de la perte de charge, ni du coût réel des échangeurs. Pour le
  dimensionnement, voir :doc:`../001-heat_transfer/index` et
  :doc:`../002-thermodynamic_cycles/echangeur_calandre`.

Pièges
------

- **Un ``mCp`` relevé est linéarisé** : juste en enthalpie, faux en profil de
  température. Vérifiez le drapeau ``linearized`` avant de conclure qu'un
  appariement est faisable.
- **Un flux isotherme relevé n'est pas silencieux** : ``isothermal_streams`` le
  rend ; mais un condenseur peut porter l'essentiel de la chaleur disponible et
  il n'entre pas dans la table.
- **Un modèle non reconnu est décocé** : si vous attendiez qu'il compte, la
  récupération sera sous-estimée. La colonne ``note`` le dit.
- **L'IHM publie des températures décalées** : le champ est libellé en °C, mais
  c'est la valeur de ``Pinch_Temperature`` — l'usage industriel parle en
  températures chaudes et froides (+/− ``dTmin2``).

Pour aller plus loin
--------------------

- La méthode et ses règles : :doc:`methode`.
- Les méthodes de réseau : :doc:`graphique` à :doc:`implantation` ; leurs validations : :doc:`validations`.
- L'exemple complet : :doc:`index`.
- Les tests de la bibliothèque : ``test/PinchAnalysis/test_stream_inventory.py``
  (compresseur écarté, échangeur à deux flux, mCp qui restitue l'enthalpie,
  palier isotherme refusé, table qui alimente l'étude) et
  ``test_intégration_thermique.py`` (bilan de l'étude, réseau jamais au-dessus
  de la cible, saisie refusée).

.. admonition:: Validation : l'exemple publié
   :class: validation

   **Linnhoff & Hindmarsh (1983) et Yee & Grossmann (1990) : les hypothèses du pincement** (régime permanent, Cp constants par intervalle). Le chapitre dit ce que le modèle ne couvre pas.

   Source : **Linnhoff & Hindmarsh, Chem. Eng. Sci. 38 (1983) 745-763** ; **Yee & Grossmann, Comput. Chem. Eng. 14 (1990) 1165-1184**.