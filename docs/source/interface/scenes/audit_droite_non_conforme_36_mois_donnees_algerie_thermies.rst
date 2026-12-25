.. _scene_audit_droite_non_conforme_36_mois_donnees_algerie_thermies:

Audit - droite non conforme, 36 mois (donnees Algerie, thermies)
================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_droite_non_conforme_36_mois_donnees_algerie_thermies.svg
   :alt: Scène Audit - droite non conforme, 36 mois (donnees Algerie, thermies)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un site industriel anonyme sur 36 mois, avec trois variables, puis avec la production totale et les degrés-jours. Le premier nœud rejoue un corrigé de formation.

**Nœuds employés** (5 nœuds, 2 liaisons) : Droite énergie-production ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - droite non conforme, 36 mois (donnees Algerie, thermies)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Avec trois variables, R² ne vaut que **0,6179** (corrigé : 0,6179), sous le seuil de 0,75 : le modèle est non conforme et aucun talon n'est annoncé. Voir :doc:`../../007-ipmvp/droite_energie_production`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Trois variables (corrigé de la formation)
     - Droite énergie-production
     - Conformité du modèle = NON CONFORME : R² 0,618 < 0,75 ; CV(RMSE) 0,592 > 0,2 ; /t/ de la constante 1,61 < 2,04 ; /t/ de « produit 2 » 0,489 < 2,04 ; Droite = E (th) = -657099 + 23,0345 × produit 1 + 3,41518 × produit 2 + 4334,51 × DJU ; Pente (première variable) (énergie/unité) = 23.035
   * - Production totale et DJU
     - Droite énergie-production
     - Conformité du modèle = NON CONFORME : R² 0,524 < 0,75 ; CV(RMSE) 0,651 > 0,2 ; Droite = E (th) = -1,83463e+06 + 15,6047 × production + 5368,44 × DJU ; Pente (première variable) (énergie/unité) = 15.605
   * - Référence
     - Libelle
     - Texte = Site industriel algérien anonyme, 36 mois de gaz en thermies (cas pratique de formation, pas une publication). ; Corrigé : 23,0345 × produit 1 + 3,4151 × produit 2 + 4 334,51 × DJU − 657 098,92 th ; R² 0,6179. ; Les deux droites sont NON CONFORMES : elles ne prouvent aucune économie. Leur constante est négative : ; aucun talon n'est annoncé. Consommation spécifique moyenne 5,22 th par appareil. ; À vérifier avant de recommencer : avril 2011 et avril 2012, volume et coût incohérents dans les factures.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - CUSUM maximal (énergie) : 934574 ; Constante de la droite (énergie) : -657099 ; Pente : 23.0 ; Rang du CUSUM maximal : 17.0 ; Consommation spécifique moyenne : 5.22 ; R² : 0.618 ; Valeurs = 934574 ; -657099 ; 23.0 ; 17.0 ; 5.22 ; 0.618 ; Source = Droite énergie-production
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - CUSUM maximal (énergie) : 2195931 ; Constante de la droite (énergie) : -1834628 ; Rang du CUSUM maximal : 17.0 ; Pente : 15.6 ; Consommation spécifique moyenne : 5.22 ; R² : 0.524 ; Valeurs = 2195931 ; -1834628 ; 17.0 ; 15.6 ; 5.22 ; 0.524 ; Source = Droite énergie-production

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
