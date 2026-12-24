.. _batiment:

Bâtiment
========

Modèle thermique de bâtiment : **un seul modèle, résistance-capacité** — la
classe ``BuildingRC``, et tout ce qu'elle demande.

.. toctree::
   :maxdepth: 3
   :titlesonly:

   buildingrc
   avant_projet
   enveloppe_orientee
   infiltration_tirage_thermique
   etancheite_air
   chauffage_degres_jours
   degres_jours_mensuels
   economies_eau_chaude

La première page couvre le modèle de bout en bout : les équations, le besoin de
chauffage, la question inverse, la simulation annuelle et le nœud
``PyqtSimulator`` *Volume de bâtiment* avec ses ports d'air. Pour estimer les
besoins annuels d'un bâtiment à partir de ses surfaces et d'une météo, commencez
par :doc:`avant_projet`. Pour l'air qui passe par une ouverture ou une porte de quai,
voir :doc:`infiltration_tirage_thermique`. Pour un bilan annuel de chauffage sans simulation,
à partir des degrés-jours, voir :doc:`chauffage_degres_jours`.
Pour exploiter un test à la porte ventilateur, voir :doc:`etancheite_air` ; pour des degrés-jours à une autre base,
:doc:`degres_jours_mensuels` ; pour l'eau chaude des douches et des robinets, :doc:`economies_eau_chaude`.

Il n'existe **aucun autre modèle de thermique du bâtiment** dans la
bibliothèque. Les émetteurs (``Building.emetteur``) fournissent la puissance ;
``TemperatureExterieure`` (``Building.meteo``) est une entrée, pas un modèle.

.. note::

   ``Building.BuildingRC`` a remplacé ``AHU.Building.BuildingRC``. L'ancien
   chemin d'import reste valable en **alias** ; le chemin à utiliser est
   ``Building.BuildingRC``.

   Le modèle n'est pas un composant de CTA : c'est la zone qu'une CTA dessert.
   Il est donc documenté ici, et non dans :doc:`../003-ahu_modules/generic_ahu`
   (CTA complète) ni dans les pages de composants de
   :doc:`../003-ahu_modules/index`.
