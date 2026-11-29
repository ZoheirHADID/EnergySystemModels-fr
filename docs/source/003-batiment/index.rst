.. _batiment:

Bâtiment
========

Modèles thermiques de bâtiment : suivre la température d'une zone dans le
temps, ou dimensionner la puissance qui la tient à sa consigne.

.. toctree::
   :maxdepth: 3
   :titlesonly:

   buildingrc
   volume_batiment

Les deux modèles répondent à des questions différentes :

.. list-table::
   :header-rows: 1
   :widths: 22 39 39

   * - Modèle
     - Question traitée
     - Sortie
   * - :doc:`buildingrc`
     - « Quelle température atteint le local à tel pas de temps ? »
     - :math:`T_{int}` et :math:`T_{mur}` au cours du temps
   * - :doc:`volume_batiment`
     - « Quelle puissance faut-il pour tenir la consigne ? »
     - Besoin de chauffage (W), pertes par enveloppe et renouvellement

.. note::

   ``BuildingRC`` est fourni par le paquet ``AHU.Building`` — son import
   s'écrit ``AHU.Building.BuildingRC`` — mais ce n'est pas un composant de
   CTA : c'est la zone qu'une CTA dessert. Il est donc documenté ici, et non
   dans la page :doc:`../003-ahu_modules/composants_cta`.
