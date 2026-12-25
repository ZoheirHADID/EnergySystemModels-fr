.. _scene_echangeur_eaux_usees_boucle_glycolee_rex_energido_arras_le_guilly_2015:

Echangeur eaux usees - boucle glycolee (REX Energido Arras, Le Guilly 2015)
===========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_echangeur_eaux_usees_boucle_glycolee_rex_energido_arras_le_guilly_2015.svg
   :alt: Scène Echangeur eaux usees - boucle glycolee (REX Energido Arras, Le Guilly 2015)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** La récupération de chaleur sur les eaux usées d'Arras (Energido, Veolia), qui chauffe les bassins du centre aquatique Aquarena. Un échangeur spiralé Alfa Laval reçoit 26 m³/h d'eaux usées à 15,5 °C et 40 m³/h de boucle glycolée à 9,5 °C. Ce sont les moyennes d'octobre 2014.

**Nœuds employés** (9 nœuds, 7 liaisons) : Source ×2, Sortie ×2, Capteur ×2, Échangeur ε-NUT, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Echangeur eaux usees - boucle glycolee (REX Energido Arras, Le Guilly 2015)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** L'échangeur transfère **90,3 kW** (efficacité 0,498). Les eaux usées sortent à 12,5 °C et la boucle glycolée à 11,4 °C. **À essayer.** Passez le débit d'eaux usées au débit de la fiche (60 m³/h, soit 16,651 kg/s) : la puissance monte à 105,4 kW et les eaux usées ne sortent plus qu'à 13,99 °C. **Piège.** La boucle glycolée est calculée en eau : la concentration du glycol n'est pas publiée.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Eaux usees (26 m3/h)
     - Source
     - Temp. effective (°C) = 15.500 ; Pression effective (bar) = 2.000
   * - Boucle glycolee (40 m3/h)
     - Source
     - Temp. effective (°C) = 9.500 ; Pression effective (bar) = 2.000
   * - Echangeur spirale ALSHE SW 625
     - Échangeur ε-NUT
     - Puissance (kW) = 90.258 ; Efficacité ε (-) = 0.498 ; Efficacité sur les enthalpies (-) = 0.497
   * - Rejet eaux usees
     - Sortie
     - Température (°C) = 12.5 °C ; Pression (bar) = 2.000 bar ; Débit (kg/h) = 25975.800 kg/h
   * - Vers PAC
     - Sortie
     - Température (°C) = 11.4 °C ; Pression (bar) = 2.000 bar ; Débit (kg/h) = 39991.680 kg/h
   * - Référence
     - Libelle
     - Texte = Le Guilly (Veolia), REX Energido Arras, dec. 2015, p. 6 et 16-17 ; Moyennes d'octobre 2014 : EU 15,5 -> 12,5 C (26 m3/h) ; EG 9,5 -> 11,9 C (40 m3/h). ; UA 25,7 kW/K deduit de la fiche Alfa Laval (130 kW, pincement 4,6 K).
   * - Sortie : Echangeur spirale ALSHE SW 625
     - Capteur
     - 12.5 °C ; 2.00 bar
   * - Sortie : Echangeur spirale ALSHE SW 625
     - Capteur
     - 11.4 °C ; 2.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Efficacité ε : 49.8 % ; Puissance : 90.3 kW ; NUT : 0.851 ; Valeurs = 49.8 ; 90.3 ; 0.851 ; Source = Échangeur ε-NUT

Validation : p. 6 (fiche Alfa Laval ALSHE SW 625) et p. 16-17 (moyennes d'octobre 2014)
---------------------------------------------------------------------------------------

**Source.** Le Guilly (Veolia), *REX Energido Arras apres un an d'exploitation*, Rapport, decembre 2015, 2015 — p. 6 (fiche Alfa Laval ALSHE SW 625) et p. 16-17 (moyennes d'octobre 2014) (clé de registre ``le_guilly_2015``).

**L'exemple publié.** eaux usées 26 m3/h à 15,5 °C, boucle glycolée 40 m3/h à 9,5 °C, échangeur spiralé contre-courant

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance = bilan eaux usées (kW)
     - 90,70
     - **90,26**
     - **−0,49 %**
     - ± 1 %
   * - sortie eaux usées (°C)
     - 12,50
     - **12,51**
     - **+0,11 %**
     - ± 0,0500

**Écart connu du modèle, déclaré.** Boucle glycolée : 11,44 °C calculés pour 11,9 mesurés. La mesure côté glycol (102-112 kW) dépasse le bilan eaux usées de plus de 10 % : les deux mesures ne peuvent pas être justes ensemble. Côté glycol calculé en eau (concentration non publiée). DOCUMENTÉ, NON CORRIGÉ.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
