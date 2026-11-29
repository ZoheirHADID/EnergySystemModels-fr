.. _batiment:

Bâtiment
========

Modèles thermiques de bâtiment : le moteur ``BuildingRC``, et le bilan de zone
qu'il calcule.

.. toctree::
   :maxdepth: 3
   :titlesonly:

   buildingrc
   volume_batiment

Les deux pages sont complémentaires :

.. list-table::
   :header-rows: 1
   :widths: 24 38 38

   * - Page
     - Ce qu'elle expose
     - Quand l'utiliser
   * - :doc:`buildingrc`
     - La **classe** ``BuildingRC`` (dataclass), ``ParoiMassive``, ``Sol``
     - Modèle complet : inertie, thermostat, besoin, température d'équilibre,
       simulation annuelle
   * - :doc:`volume_batiment`
     - Le bilan de zone et le nœud ``PyqtSimulator`` op 995
     - Poser le raisonnement, ou câbler **des ports d'air** neuf / extrait
       dans une scène

.. note::

   Le modèle n'est pas un composant de CTA : c'est la zone qu'une CTA dessert.
   Il est donc documenté ici, et non dans :doc:`../003-ahu_modules/composants_cta`.

.. note::

   ``Building.BuildingRC`` a remplacé ``AHU.Building.BuildingRC``. L'ancien
   chemin d'import reste valable en **alias** ; le chemin à utiliser est
   ``Building.BuildingRC``.

   Le modèle n'est pas un composant de CTA : c'est la zone qu'une CTA dessert.
   Il est donc documenté ici, et non dans :doc:`../003-ahu_modules/composants_cta`.
