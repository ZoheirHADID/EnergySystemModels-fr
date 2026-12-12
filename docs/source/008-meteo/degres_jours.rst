Degrés-jours unifiés (DJU)
==========================

À quoi ça sert
--------------

Les **degrés-jours** mesurent la rigueur climatique d'une période : plus il fait
froid, plus il y a de DJU de chauffage. Ils servent à comparer deux hivers, à
normaliser une consommation (« kWh par DJU ») et à construire le modèle de
référence d'un plan de mesure et vérification (voir :doc:`../007-ipmvp/index`).

La fonction ``MeteoCiel.DJU_costic.DJU_costic`` calcule, pour **une journée**, les
DJU de chauffage et de rafraîchissement par la **méthode COSTIC** : elle part des
températures **minimale et maximale** du jour, et non d'une simple moyenne. Elle
ne fait aucun accès réseau : elle s'applique à n'importe quelle série de
températures, qu'elle vienne de MeteoCiel (:doc:`meteociel`), d'une GTB ou d'un
fichier.

Formules, telles que codées
---------------------------

Avec ``base_chauffage`` = 18 °C et ``base_refroidissement`` = 23 °C par défaut,
en notant :math:`T_m = (T_{min}+T_{max})/2` :

**1. Journée froide** (:math:`T_{max} \le` base chauffage) :

.. math::

   DJU_{chauffage} = \text{base}_{chauffage} - T_m

**2. Journée chaude** (:math:`T_{min} \ge` base refroidissement) :

.. math::

   DJU_{raf} = T_m - \text{base}_{raf}

**3. Journée mixte** (la température traverse une base) — pondération COSTIC.
Pour le chauffage, avec :math:`a = T_{max}-T_{min}` et
:math:`b = (\text{base}_{chauffage}-T_{min})/a` :

.. math::

   DJU_{chauffage} = a \cdot b \cdot (0.08 + 0.42\, b)
                   = (\text{base}_{chauffage}-T_{min})\,(0.08 + 0.42\, b)

Pour le rafraîchissement, le code prend :math:`a = T_{max}-\text{base}_{raf}` et
:math:`b = a/(T_{max}-T_{min})`, puis la même expression
:math:`a \cdot b \cdot (0.08 + 0.42\, b)`. La formule publiée est
:math:`a \cdot (0.08 + 0.42\, b)` : le code a un facteur :math:`b` **de trop**. Voir
`Comparaison à la formule publiée`_.

Exemple : trois journées types
------------------------------

.. code-block:: python

   from MeteoCiel.DJU_costic import DJU_costic

   # DJU_costic(Tmin, Tmax, base_chauffage=18, base_refroidissement=23)
   for tmin, tmax in [(2, 10), (5, 25), (24, 30)]:
       chauffage, rafraichissement = DJU_costic(tmin, tmax)
       print(f"Tmin={tmin:>3} °C  Tmax={tmax:>3} °C  ->  "
             f"DJU chauffage = {chauffage:6.3f}   DJU rafraîchissement = {rafraichissement:6.4f}")

Sortie réelle :

.. code-block:: text

   Tmin=  2 °C  Tmax= 10 °C  ->  DJU chauffage = 12.000   DJU rafraîchissement = 0.0000
   Tmin=  5 °C  Tmax= 25 °C  ->  DJU chauffage =  4.589   DJU rafraîchissement = 0.0244
   Tmin= 24 °C  Tmax= 30 °C  ->  DJU chauffage =  0.000   DJU rafraîchissement = 4.0000

La fonction renvoie toujours le couple ``(DJU_chauffage, DJU_rafraichissement)``.
Une même journée mixte peut produire **à la fois** un peu de DJU de chauffage et
de rafraîchissement (cas 5 / 25 °C), ce qu'une formule en moyenne simple ne
restitue pas : avec :math:`T_m` = 15 °C, elle aurait donné 3 DJU de chauffage et
aucun de rafraîchissement.

.. figure:: ../images/008_dju_costic_amplitude.svg
   :alt: DJU de chauffage et de rafraîchissement calculés par DJU_costic selon la température moyenne, pour trois amplitudes journalières
   :align: center
   :width: 652px

   ``DJU_costic`` pour des journées d'amplitude 4, 10 et 20 K, selon leur température moyenne ; en tirets, la
   moyenne simple. Loin des bases, les courbes se confondent avec elle (2 / 10 °C : 12,000). Près d'une base,
   l'écart grandit avec l'amplitude : la journée 5 / 25 °C (20 K) compte 4,589 DJU de chauffage au lieu de 3 et
   0,0244 de rafraîchissement au lieu de 0. Les points rouges sont les trois journées de l'exemple.

Paramètres à personnaliser
--------------------------

.. list-table::
   :widths: 24 40 22 14
   :header-rows: 1

   * - Paramètre
     - Effet
     - Plage usuelle
     - Unité
   * - ``Tmin``, ``Tmax``
     - Températures extrêmes **du jour** (pas horaires) ; l'ordre compte
     - relevés du site
     - °C
   * - ``base_chauffage``
     - Température de non-chauffage : sous elle, le bâtiment chauffe. 18 °C est la
       convention des DJU publiés ; un bâtiment bien isolé ou un entrepôt peu
       chauffé justifie une base plus basse
     - 12 à 18
     - °C
   * - ``base_refroidissement``
     - Température au-delà de laquelle le bâtiment se rafraîchit
     - 21 à 26
     - °C

Variante : base 18 °C ou 15 °C sur une semaine d'hiver
------------------------------------------------------

La base conventionnelle (18 °C) surestime le besoin d'un bâtiment dont les apports
internes couvrent déjà les premiers degrés. La semaine ci-dessous est
**construite** pour l'exemple (sept couples ``(Tmin, Tmax)`` d'une fin d'hiver) :

.. code-block:: python

   # variante : une semaine d'hiver, base 18 °C (bureaux) contre base 15 °C (entrepôt peu chauffé)
   semaine = [(-3, 4), (-1, 6), (2, 9), (4, 12), (6, 15), (9, 17), (11, 19)]   # (Tmin, Tmax) construits
   for base in (18, 15):
       total = sum(DJU_costic(tmin, tmax, base_chauffage=base)[0] for tmin, tmax in semaine)
       print(f"base {base} °C : {total:5.1f} DJU de chauffage sur la semaine")

Sortie réelle :

.. code-block:: text

   base 18 °C :  71.1 DJU de chauffage sur la semaine
   base 15 °C :  51.5 DJU de chauffage sur la semaine

Trois degrés de base en moins retirent **28 %** des DJU de la semaine. Un ratio
« kWh par DJU » n'a donc de sens qu'accompagné de sa base : comparer deux sites
ou deux années exige la même.

Comparaison à la formule publiée
--------------------------------

Météo-France publie les deux formules, déficit (chauffage) et excédent
(climatisation), sous le nom de méthode « Professionnels de l'énergie ». Le bloc
les recopie et les compare à ``DJU_costic`` sur toutes les journées de −10 à
40 °C par pas de 1 °C, puis sur une semaine d'été construite.

.. code-block:: python

   def fiche_meteo_france(tn, tx, s_chaud=18, s_froid=23):
       """Méthode « Professionnels de l'énergie », fiche du 30/03/2005, p. 2."""
       moy = (tn + tx) / 2
       if s_chaud > tx:
           deficit = s_chaud - moy
       elif s_chaud <= tn:
           deficit = 0
       else:
           deficit = (s_chaud - tn) * (0.08 + 0.42 * (s_chaud - tn) / (tx - tn))
       if s_froid > tx:
           excedent = 0
       elif s_froid <= tn:
           excedent = moy - s_froid
       else:
           excedent = (tx - s_froid) * (0.08 + 0.42 * (tx - s_froid) / (tx - tn))
       return deficit, excedent

   journees = [(tn, tx) for tn in range(-10, 40) for tx in range(tn + 1, 41)]
   ecart = [max(abs(DJU_costic(*j)[k] - fiche_meteo_france(*j)[k]) for j in journees) for k in (0, 1)]
   print(f"{len(journees)} journées : écart maximal chauffage {ecart[0]:.3f}, "
         f"rafraîchissement {ecart[1]:.3f} DJU")

   for j in [(5, 25), (18, 28), (20, 26), (24, 30)]:
       print(f"{j[0]:2d} / {j[1]} °C  rafraîchissement : publié {fiche_meteo_france(*j)[1]:.3f}"
             f"   DJU_costic {DJU_costic(*j)[1]:.3f}")

   ete = [(15, 27), (16, 29), (18, 31), (20, 33), (19, 30), (17, 26), (16, 28)]   # construits
   publie, code = (sum(f(*j)[1] for j in ete) for f in (fiche_meteo_france, DJU_costic))
   print(f"semaine d'été : publié {publie:.2f}   DJU_costic {code:.2f} DJU ({100 * (code / publie - 1):+.0f} %)")

Sortie réelle :

.. code-block:: text

   1275 journées : écart maximal chauffage 0.000, rafraîchissement 2.530 DJU
    5 / 25 °C  rafraîchissement : publié 0.244   DJU_costic 0.024
   18 / 28 °C  rafraîchissement : publié 1.450   DJU_costic 0.725
   20 / 26 °C  rafraîchissement : publié 0.870   DJU_costic 0.435
   24 / 30 °C  rafraîchissement : publié 4.000   DJU_costic 4.000
   semaine d'été : publié 13.63   DJU_costic 8.12 DJU (-40 %)

.. admonition:: Validation : fiche méthode de Météo-France (2005), relue
   :class: validation

   **Source** : Météo-France, Direction de la Climatologie, *Fiche méthode Degrés
   Jours*, version 1.1 du 30/03/2005, p. 2. La plaquette *Degrés-Jours Unifiés*
   2019-2020 du COSTIC (p. 2) donne la même formule pour le chauffage, en base
   18 °C ; elle ne traite pas le rafraîchissement.
   **Montage** : formules de la fiche recopiées et comparées à ``DJU_costic``
   (code exécuté ci-dessus). La fiche ne donne pas d'exemple chiffré.

   .. list-table::
      :header-rows: 1

      * - Journée (Tmin / Tmax)
        - Formule publiée
        - ``DJU_costic``
      * - Chauffage, toutes les journées
        - référence
        - écart nul
      * - Rafraîchissement, 24 / 30 °C
        - 4,000
        - 4,000
      * - Rafraîchissement, 20 / 26 °C
        - 0,870
        - **0,435**
      * - Rafraîchissement, 5 / 25 °C
        - 0,244
        - **0,024**

   **Ce que disent les chiffres.** Le chauffage suit la formule publiée sur toutes
   les journées. Le rafraîchissement n'est juste que si la nuit reste au-dessus de
   la base ; sinon il est sous-estimé, de 40 % sur la semaine d'été de l'exemple.

   **Conclusion.** DJU de chauffage : validés. DJU de rafraîchissement : **faux
   pour les journées mixtes**, c'est-à-dire dès que la nuit passe sous la base.
   Utilisez le calcul de la section suivante.

Obtenir des DJU de rafraîchissement justes
------------------------------------------

Les deux formules publiées sont symétriques : changer le signe des températures
transforme un excédent en déficit. La branche chauffage, qui est validée, calcule
donc aussi le rafraîchissement :

.. code-block:: python

   def dju_rafraichissement(tmin, tmax, base=23):
       """DJU de rafraîchissement par la branche chauffage, températures changées de signe."""
       return DJU_costic(-tmax, -tmin, base_chauffage=-base, base_refroidissement=100)[0]

   ecart = max(abs(dju_rafraichissement(*j) - fiche_meteo_france(*j)[1]) for j in journees)
   print(f"écart maximal à la fiche : {ecart:.3f} DJU")
   print(f"semaine d'été : {sum(dju_rafraichissement(*j) for j in ete):.2f} DJU")

Sortie réelle :

.. code-block:: text

   écart maximal à la fiche : 0.000 DJU
   semaine d'été : 13.63 DJU

Pièges
------

- **Ne pas utiliser la deuxième valeur de** ``DJU_costic`` pour une journée qui
  traverse la base de rafraîchissement (section ci-dessus).
- **Deux méthodes portent le nom de degrés-jours.** La méthode « Météo » de la
  même fiche prend ``base − moyenne``, sans traiter à part les journées mixtes.
  Les totaux diffèrent en mi-saison : ne mélangez pas les deux dans un suivi.
- ``Tmin`` et ``Tmax`` sont les extrêmes **journaliers**. Appliquer la fonction à
  deux relevés horaires consécutifs n'a pas de sens.
- Aucune garde sur l'ordre : ``DJU_costic(10, 2)`` ne lève rien et calcule sur
  des bornes inversées. Vérifiez vos colonnes.

Renvois
-------

- :doc:`meteociel` — ``MeteoCiel_histoScraping`` applique ``DJU_costic`` à chaque
  jour et somme les colonnes ``DJU_Chauffage`` et ``DJU_Rafraichissement`` par
  mois (``df_month``) et par année (``df_year``).
- :doc:`../007-ipmvp/index` — les DJU comme variable explicative du modèle de
  référence.
