.. _batiment:

Bâtiment
========

Modèle thermique de bâtiment : **un seul moteur, résistance-capacité** — la
classe ``BuildingRC``, et le bilan de zone qu'elle calcule.

.. toctree::
   :maxdepth: 3
   :titlesonly:

   buildingrc

La page couvre le modèle de bout en bout : les équations, le besoin de
chauffage, la question inverse, la simulation annuelle et le nœud
``PyqtSimulator`` *Volume de bâtiment* avec ses ports d'air.

.. note::

   ``Building.BuildingRC`` a remplacé ``AHU.Building.BuildingRC``. L'ancien
   chemin d'import reste valable en **alias** ; le chemin à utiliser est
   ``Building.BuildingRC``.

   Le modèle n'est pas un composant de CTA : c'est la zone qu'une CTA dessert.
   Il est donc documenté ici, et non dans :doc:`../003-ahu_modules/composants_cta`.

   ``Building.BuildingRC`` a remplacé ``AHU.Building.BuildingRC``. L'ancien
   chemin d'import reste valable en **alias** ; le chemin à utiliser est
   ``Building.BuildingRC``.

   Le modèle n'est pas un composant de CTA : c'est la zone qu'une CTA dessert.
   Il est donc documenté ici, et non dans :doc:`../003-ahu_modules/composants_cta`.
