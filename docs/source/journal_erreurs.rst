.. _journal_erreurs:

Retrouver les erreurs d'un calcul
=================================

Mettez ces deux lignes en tête de votre script. Tout ce que la librairie signale va dans ``calcul.log`` (depuis la version
202612232200) :

.. code-block:: python

   import logging
   from energysystemmodels import activer_journal

   open("calcul.log", "w").close()     # facultatif : repartir d'un fichier vide
   activer_journal("calcul.log")

Le module ``logging`` de Python ne suffit pas seul : il n'enregistre que ce qu'on lui envoie, et les classes signalent leurs
erreurs autrement.

.. list-table::
   :header-rows: 1
   :widths: 34 33 33

   * - Ce que fait la classe
     - ``logging`` seul
     - avec ``activer_journal``
   * - Elle refuse le calcul (exception) et le programme s'arrête
     - rien
     - écrit, avec la ligne du code
   * - Elle avertit et continue (``warnings.warn``)
     - rien
     - écrit
   * - Elle contourne une erreur par une méthode de secours
     - rien par défaut
     - écrit (« Erreur contournée »)
   * - Votre code attrape l'exception (``try`` / ``except``)
     - rien
     - rien : écrivez-la vous-même, voir plus bas

L'affichage à l'écran ne change pas, et aucun résultat non plus.

Écrire une erreur que vous attrapez
-----------------------------------

.. code-block:: python

   # à la suite
   from ThermodynamicCycles.Signals.TimeSeries import TimeSeriesTable

   try:
       TimeSeriesTable.from_file("mesures_absentes.csv")
   except Exception:
       logging.exception("Lecture des mesures impossible")

   for ligne in open("calcul.log", encoding="utf-8").read().splitlines():
       if "Lecture" in ligne or "TimeSeriesError" in ligne:
           print(ligne[24:] if "Lecture" in ligne else ligne)

Sortie réelle :

.. code-block:: text

   ERROR root : Lecture des mesures impossible
       raise TimeSeriesError("Fichier introuvable : %s" % path)
   ThermodynamicCycles.Signals.TimeSeries.TimeSeriesError: Fichier introuvable : mesures_absentes.csv

Paramètres à personnaliser
--------------------------

.. code-block:: python

   # variante : seulement les alertes et les erreurs, dans un autre fichier
   import warnings
   from energysystemmodels import desactiver_journal

   open("alertes.log", "w").close()
   activer_journal("alertes.log", niveau="WARNING")
   logging.getLogger("mon_etude").info("étape 1 terminée")
   logging.getLogger("mon_etude").warning("débit hors plage")
   warnings.warn("rendement extrapolé")
   desactiver_journal()

   for ligne in open("alertes.log", encoding="utf-8").read().splitlines():
       print(ligne[24:].split(" (")[0])

Sortie réelle :

.. code-block:: text

   WARNING mon_etude : débit hors plage
   WARNING avertissement : UserWarning : rendement extrapolé

* ``niveau="DEBUG"`` ajoute les essais internes sans conséquence ; ``"INFO"`` est la valeur par défaut.
* ``desactiver_journal()`` ferme le fichier.
* Le fichier est complété à chaque calcul, jamais effacé.
* Python n'affiche qu'une fois un avertissement émis au même endroit : le journal aussi. Pour les avoir tous, ajoutez
  ``warnings.simplefilter("always")``.

Dans PyqtSimulator et sur le site
---------------------------------

* L'erreur d'un nœud se lit en passant la souris dessus.
* PyqtSimulator l'écrit aussi dans ``pyqtsimulator_runtime.log``, dans le dossier où il est lancé : cherchez ``node_error``. Chaque
  message n'y figure qu'une fois par nœud, même si le solveur recalcule cent fois.
* Certaines classes rangent leurs alertes dans leurs résultats : attribut ``avertissements``, ou colonne ``Erreur`` des CTA
  (:ref:`generic_ahu`).
