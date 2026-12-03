.. _composant_anciennes_versions:

Anciennes versions — dossiers ``Old``
=====================================


Les sources de la bibliothèque gardent trois modèles antérieurs, **hérités et
remplacés** par ceux de cette page :

.. list-table::
   :header-rows: 1
   :widths: 34 30 36

   * - Module hérité
     - Remplacé par
     - Ce qui diffère
   * - ``AHU.FreshAir.Old.FreshAir``
     - ``AHU.FreshAir.FreshAir`` (:doc:`composant_air_neuf`)
     - Même calcul ; imprime deux traces à chaque appel, libellés du ``df``
       préfixés par ``self.``, ports non rafraîchis (pas d'``update_properties``).
   * - ``AHU.FreshAir.Old.AirMix``
     - ``AHU.FreshAir.AirMix`` (:doc:`composant_melange`)
     - Débit d'air sec en ``F/(1 + w)`` avec ``w`` en g/kg jusqu'au
       28/09/2026 (mélange faux), ``F/(1 + w/1000)`` depuis. Pas de ``df`` ;
       attributs ``T``, ``RH``, ``F`` sans effet sur le mélange.
   * - ``AHU.Humidification.Old.Humidifier``
     - ``AHU.Humidification.Humidifier`` (section *Humidificateur*
       ci-dessus)
     - Même calcul ; pas de ``df``, ``Outlet.F_dry`` non renseigné.

L'ancien mélangeur (``AHU/FreshAir/Old/AirMix.py``) calculait le débit d'air
sec en divisant par ``1 + w`` avec ``w`` en g/kg : le dénominateur valait 3
pour un air neuf d'hiver et 7 pour l'air repris, et la température du mélange
sortait fausse de plusieurs degrés (6,5 °C au lieu de 12,0 °C sur l'exemple
``AirMix`` ci-dessus). La division par 1000 a été rétablie le 28/09/2026 dans
les sources : les deux mélangeurs rendent désormais 12,03 °C.

.. warning::
   **Ces modules ne sont pas livrés par PyPI.** Les dossiers ``Old`` n'ont pas
   de fichier ``__init__.py`` ; le paquet publié (vérifié sur la version
   ``20260924003``) ne les contient pas, et ``from AHU.FreshAir.Old import
   AirMix`` échoue après ``pip install energysystemmodels``. Aucun nœud de
   l'interface ne les emploie. Utilisez les modules décrits plus haut.
