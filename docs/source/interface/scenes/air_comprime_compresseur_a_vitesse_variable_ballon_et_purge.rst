.. _scene_air_comprime_compresseur_a_vitesse_variable_ballon_et_purge:

Air comprime - compresseur a vitesse variable, ballon et purge
==============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_air_comprime_compresseur_a_vitesse_variable_ballon_et_purge.svg
   :alt: Scène Air comprime - compresseur a vitesse variable, ballon et purge
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un compresseur d'air à vitesse variable (0,10 à 0,60 kg/s), son refroidisseur final à 40 °C et un ballon de 2 m³ dont le condensat est purgé. Un régulateur PID tient 8 bar absolus dans le ballon en réglant le débit. L'appel d'air de l'atelier, synthétique, vaut 0,20, puis 0,45, puis 0,30 kg/s, par paliers de 10 minutes.

**Nœuds employés** (11 nœuds, 15 liaisons) : Capteur ×3, Sortie ×2, Séries chronologiques, PID, Source, Compresseur, Ballon tampon (dynamique), Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Air comprime - compresseur a vitesse variable, ballon et purge**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **non convergé**.

**Ce qu'on observe.** **Simuler** s'arrête sur « non convergé », et c'est normal : d'une passe à l'autre, le régulateur et le ballon se répondent, sans que le temps avance. N'utilisez pas les valeurs du tableau. Double-cliquez sur le nœud *Séries chronologiques*, puis **Simuler la scène sur toute la série**. Le menu « Simulation temporelle… » ne convient pas : il ne traite que les réseaux hydrauliques et répond « type de composant non traduit ». Déroulé du 10/12/2026, 19 premières minutes sur 30, au pas de 15 s : la pression se cale à 8,00 bar. À 10 min, l'appel passe de 0,20 à 0,45 kg/s ; la pression tombe à 5,9 bar en un pas, puis repasse 8 bar en 75 s avec un léger dépassement (8,11 bar). Le débit se stabilise à 0,455 kg/s : l'appel, plus 0,005 kg/s de condensat purgé. Pour limiter cette chute, augmentez le volume du ballon ou les gains du régulateur.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Series chronologiques
     - Séries chronologiques
     - Pas de temps = 121 ; Instant courant (s) = 0 ; Indice courant = 0
   * - PID pression ballon
     - PID
     - Sortie PID = 0.1 ; Delta consigne-mesure = -3.38346 ; Terme P = -0.270677
   * - Air aspire (debit = vitesse)
     - Source
     - Temp. effective (°C) = 30.000 ; Pression effective (bar) = 1.000
   * - Compresseur + refroidisseur final
     - Compresseur
     - Q_comp(kW) = 184.279 ; Energie dissipée (kW) = 192.632 ; Temp. sortie sans refroid. (°C) = 325.79
   * - Ballon tampon 2 m3
     - Ballon tampon (dynamique)
     - Pression (bar abs) = 11.3835 ; Température (°C) = 50.75 ; dP/dt (bar/min) = 13.5338
   * - Reseau d'air
     - Sortie
     - Température (°C) = 50.8 °C ; Pression (bar) = 11.383 bar ; Débit (kg/h) = 720.000 kg/h
   * - Purge condensat
     - Sortie
     - Température (°C) = 50.5 °C ; Pression (bar) = 11.383 bar ; Débit (kg/h) = 0.000 kg/h
   * - Sortie : Compresseur + refroidisseur final
     - Capteur
     - 39.0 °C ; 7.10 bar
   * - Sortie : Ballon tampon 2 m3
     - Capteur
     - 50.8 °C ; 11.38 bar
   * - Sortie : Ballon tampon 2 m3
     - Capteur
     - 50.5 °C ; 11.38 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Compresseur + refroidisseur final, energie dissipée : 192.6 kW ; Compresseur + refroidisseur final, puissance : 184.3 kW ; Ballon tampon 2 m3, dP/dt : 13.5 bar/min ; Valeurs = 192.6 ; 184.3 ; 13.5 ; Source = Compresseur, Ballon tampon (dynamique)

Validation
----------

**Aucun exemple publié n'est rejoué dans cette scène.** Elle montre le
fonctionnement des nœuds qu'elle assemble ; ses valeurs ne sont confrontées à
aucun article ni à aucun exemple résolu. Les modèles qu'elle emploie peuvent
l'être séparément : voir l'encadré *Validation* de leur page. Une scène de
validation par un cas publié reste **à construire** pour cette configuration
(demande du 08/12/2026, suivie dans la feuille de route du guide).

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
