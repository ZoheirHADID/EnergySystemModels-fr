# BuildingRC vs la littérature — comparaison et plan d'action

**Date** : 2026-11-29 (version 3 : cinq articles fournis et lus)
**Objet** : situer `Building.BuildingRC` par rapport aux modèles RC comparés à
des simulateurs détaillés, et planifier son amélioration.
**Exigences** : ensoleillement calculé par le module solaire de la bibliothèque ;
murs **et** fenêtres distingués par orientation.

---

## 0. Niveau de preuve

| Marque | Signification |
|---|---|
| **[CODE]** | vérifié dans le code (copie de travail du 2026-11-29, modifications non commitées comprises) |
| **[LU]** | texte de l'article lu |
| **[RÉSUMÉ]** | résumé ou notice vus par recherche web |
| **[CONNAISSANCE]** | à confirmer sur la source primaire |
| **[RAISONNEMENT]** | déduction à partir des équations |

Lus : Kuniyoshi 2018, Lauster 2014, Michalak 2014, Wang & Xu 2006,
Ballarini 2020, et le texte de Vivian 2017 (ses tableaux et figures de fin de
manuscrit n'ont pas été examinés : les chiffres cités viennent du corps du
texte). Les PDF sont dans `EnergySystemModels/bibliographie/` (hors git).

---

## 1. Verdict

Le modèle doit être amélioré. Le cœur numérique est bon ; la **structure** et
les **conditions aux limites** sont insuffisantes.

| Point | État actuel [CODE] | Ce que demande la littérature |
|---|---|---|
| Solaire | absent | vitrages et faces opaques |
| Murs par orientation | un seul `paroi` | une sollicitation par façade |
| Fenêtres par orientation | un seul `fenetre`, sans g ni orientation | gain calculé par orientation |
| Masse intérieure | absente | nœud distinct des parois extérieures |
| Apports internes | injectés en totalité dans l'air | parts convective et radiative séparées |
| Rayonnement vers le ciel | absent | terme distinct |
| Parois | une couche homogène, capacité au milieu | paroi multicouche, nœuds placés selon la dynamique |
| Consigne | température d'air | température opérative possible |
| Validation | aucune contre référence | horaire, chaud et froid séparés, par sollicitation |

**Point structurel** : les deux capacités de `BuildingRC` sont l'air et la paroi
extérieure. Dans le modèle d'ordre 2 de VDI 6007, les deux capacités sont la
masse **extérieure** et la masse **intérieure** (Vivian). « Ordre 2 » ne désigne
donc pas la même chose.

---

## 2. Ce que disent les articles

### 2.1 Wang & Xu (2006) — les orientations [LU]

`10.1016/j.ijthermalsci.2005.06.009`

* Les murs extérieurs doivent être traités **séparément par orientation**, car
  leurs sollicitations diffèrent avec la course du soleil.
* Un modèle **3R2C par mur et pour la toiture**, piloté par la température
  air-soleil de chaque face (éq. 1 à 4) ; fenêtres en **résistance pure** ;
  masse intérieure en **2R2C** ; le rayonnement (dont le solaire transmis) va
  sur les nœuds de masse intérieure (éq. 5 à 7).
* R et C d'enveloppe sont obtenus en ajustant la **réponse fréquentielle** du
  3R2C sur la solution théorique de la paroi multicouche (éq. 8 à 29).
* **Le placement des nœuds compte.** Mur brique/lame d'air/béton, écart absolu
  moyen du flux horaire face à la méthode CTF :

| 3R2C | R1 | R3 | R5 | C2 | C4 | Écart |
|---|---|---|---|---|---|---|
| ajusté | 0,0929 | 0,3111 | 0,1415 | 122 420 | 250 380 | **3,4 %** |
| résistances physiques, C en deux moitiés | 0,0586 | 0,3663 | 0,1206 | 186 400 | 186 400 | 6,1 % |
| répartition uniforme | 0,1818 | 0,1818 | 0,1818 | 186 400 | 186 400 | 10,7 % |

(R en m²·K/W, C en J/(m²·K).) Les couches sont données au tableau 1 : c'est un
**cas de test reproductible**. La somme des capacités des couches redonne
372 800 ; la somme des résistances du tableau 1 donne 0,5464 pour 0,5455 au
tableau 2 : petit écart à noter dans le test.

* Bureau réel à Hong Kong : écart absolu moyen sur la charge de froid de 7,8 %
  (identification), 9,7 % (validation d'été, heures de bureau ; **22,2 % sur
  toutes les heures**, que les auteurs attribuent en partie à la mesure de
  température) et 12,0 % (une semaine d'hiver).
* **Limite** : la masse intérieure est **identifiée sur les mesures** par
  algorithme génétique. Ce n'est pas une prédiction à partir des seules données
  physiques.

### 2.2 Vivian et al. (2017) — un ou deux ordres [LU]

`10.1016/j.enbuild.2017.06.021`

* 5R1C (ISO 13790) et 7R2C (VDI 6007) comparés à **TRNSYS**, pas horaire d'une
  heure, 4 climats, 4 enveloppes ; une pièce (sud ou ouest) et un appartement
  (parois nord-sud ou est-ouest).
* **Les gains solaires sont pris dans TRNSYS et donnés aux deux modèles RC.**
  L'article évalue le réseau thermique, **pas le calcul du solaire**.
* Pointe de froid : sur la pièce, 5R1C de −15 à −27 % et 7R2C jusqu'à +10 % ;
  sur l'appartement avec ventilation et apports, 5R1C de −7 à −17 % et 7R2C
  entre −4 et +4 %, sauf les cas de Palerme (+7 et +10 %).
* Appartement, 7R2C : RMSE horaire rapportée à la charge moyenne d'environ
  **6 % en chauffage et 9 % en froid**.
* Température d'air en évolution libre : RMSE moyenne **0,35 K** (7R2C) contre
  **0,57 K** (5R1C).
* Les besoins saisonniers sont correctement estimés par les deux. Un bon bilan
  annuel **ne dit rien de la dynamique**.
* Le 7R2C est moins bon sur les bâtiments **légers** en saison froide (au sens
  du refroidissement) : il réagit trop lentement.
* Les auteurs jugent le modèle à deux capacités « air + structure » (Lorenz &
  Masy) moins précis aux hautes fréquences, et attribuent une part du progrès du
  7R2C aux **nœuds de surface**, à la répartition des gains et à l'échange
  radiatif entre parois extérieures et intérieures.

### 2.3 Lauster et al. (2014) — VDI 6007 [LU]

`10.1016/j.buildenv.2013.12.016`

* Deux classes : composants à sollicitation **asymétrique** (murs extérieurs,
  toiture, plancher, fenêtres) et **symétrique** (parois intérieures). Chaque
  classe est fusionnée en un équivalent.
* Le solaire sur les faces opaques passe par une **température extérieure
  équivalente moyennée** sur les orientations (ondes courtes et longues) ; le
  solaire par les fenêtres est calculé par orientation puis agrégé.
* Seule la masse **activable** compte ; elle dépend de la période choisie pour
  la profondeur de pénétration (5 jours recommandés par VDI 6007, 1 jour par
  ISO 13790). Les auteurs indiquent que ce choix pèse plus que les écarts de
  calcul des paramètres.
* Implémentation vérifiée sur les **12 cas de VDI 6007** : RMSE de 0,15 à
  0,56 K, et de 19 à 27 W sur les cas en puissance, face aux valeurs du guide.
* La comparaison avec ISO 13790 utilise une impulsion de température
  extérieure : elle ne teste pas le solaire.
* La comparaison sur un campus **n'est pas une validation** : la simulation
  donne 42 % de la chaleur mesurée avant une correction par régression sur les
  mesures.

### 2.4 Michalak (2014) — 5R1C face à EnergyPlus [LU]

`10.1016/j.energy.2014.08.019`

* Une maison, 10 sites polonais, besoins **annuels** ; le modèle EnergyPlus a
  été rendu équivalent aux hypothèses ISO 13790.
* Écart relatif en chauffage : 3,7 à 11,7 %. En froid : −1,4 à 63,4 % (besoins
  de froid faibles).
* Indicateur rapporté au besoin total de référence : 3,9 à 12,2 % en chauffage,
  0,14 à 2,1 % en froid.
* **Incohérence à ne pas reprendre** : l'article annonce le niveau A, alors que
  son propre critère A exige au plus 5 % en chauffage **et** en froid. Avec
  12,2 %, au moins un site relève du niveau C.
* L'article donne la mise en équations d'état du 5R1C.

### 2.5 Ballarini et al. (2020) — d'où viennent les écarts [LU]

`10.3390/en13236217`

* **ISO 52016-1** (plusieurs nœuds par élément) face à EnergyPlus, un étage de
  maison à Turin.
* Besoins annuels : chauffage +3,4 %, froid −5,6 %. Cet accord **masque des
  compensations**.
* Méthode : ajouter les sollicitations **une par une**, à températures
  intérieures identiques, puis aligner les hypothèses une par une.
* Avec la **seule température extérieure** :

| Alignement | Hiver, RMSD de la puissance de chauffage | Été, RMSD de la température opérative |
|---|---|---|
| aucun | 1,23 W/m² | 1,98 °C |
| + mêmes coefficients convectifs | 0,58 W/m² | 0,41 °C |
| + sans rayonnement vers le ciel | 0,31 W/m² | 0,04 °C |

* Les causes dominantes sont ici le **coefficient d'échange extérieur** (fixe
  d'un côté, fonction du vent de l'autre) et le **rayonnement vers le ciel**.
* **Correction de la version précédente** : le résumé de recherche disait que la
  méthode « sous-estime chaque sollicitation ». L'article montre ensuite qu'une
  fois les hypothèses alignées, le solaire passe d'une sous-estimation (−17 à
  −21 %) à une légère **sur**estimation, surtout en été (environ 7 %).
* Hypothèses alignées : consignes sur la température **opérative**, apports
  internes 40 % convectifs et 60 % radiatifs, même facteur g.
* Les auteurs précisent que les chiffres sont propres à leur cas.

### 2.6 Kuniyoshi et al. (2018) — 6R4C face à EnergyPlus [LU]

[PDF en accès libre](https://publications.ibpsa.org/proceedings/esim/2018/papers/esim2018_1-2-B-4.pdf)

* Quatre capacités (air, parois intérieures, composants extérieurs, plancher) ;
  fenêtres N/S/E/O ; faces opaques agrégées en une température équivalente
  pondérée par les U·A.
* Solaire transmis : 9 % vers l'air. Au prorata des surfaces (0,09 / 0,32 /
  0,46 / 0,13 pour air / intérieur / extérieur / plancher) ou calé sur
  EnergyPlus (0,09 / 0,20 / 0,21 / 0,50).
* RMSE de température d'air, deux maisons, 14 au 28 février : 0,28 à 0,45 °C
  sans soleil, 0,96 à 0,99 °C avec soleil, 0,58 à 0,84 °C avec soleil,
  ventilation et ponts thermiques. Le calage fait passer une maison de 1,34 à
  0,96 °C.

### 2.7 Synthèse

| Question | Réponse |
|---|---|
| Séparer les orientations ? | oui pour les sollicitations ; Wang & Xu séparent aussi les nœuds, VDI 6007 et Kuniyoshi les agrègent |
| Quelle seconde capacité ? | la masse intérieure |
| Où vont les gains radiatifs ? | surtout vers les masses et surfaces, pas vers l'air |
| Une capacité par mur au milieu suffit ? | non démontré ; le placement des nœuds change nettement l'erreur |
| Le bilan annuel valide-t-il ? | non (Vivian, Ballarini) |
| Le solaire par orientation est-il validé par ces articles ? | **pas isolément** : à valider nous-mêmes (BESTEST puis EnergyPlus) |

---

## 3. Le module solaire existant [CODE]

`PV.ProductionElectriquePV` s'appuie sur `pvlib` (0.15.2 installée).

| Brique | État |
|---|---|
| `meteo_ciel_clair()`, `lire_meteo_csv()` | fonctions autonomes, réutilisables |
| TMY PVGIS | méthode de `SolarSystem`, à extraire |
| Position solaire et `get_total_irradiance` (Hay-Davies) | **enfermés** dans `SolarSystem.calculate_solar_parameters` |

À faire : extraire une fonction pure `irradiance_sur_plan(meteo, latitude,
longitude, altitude, inclinaison, azimut, albedo, modele)` rendant direct,
diffus et réfléchi, appelée aussi par `SolarSystem`.

1. **Non-régression** : sorties PV identiques au bit près.
2. **Albédo** : non transmis aujourd'hui (défaut `pvlib`). Conserver côté PV,
   exiger avec source côté bâtiment.
3. **Une seule météo** pour température et rayonnement. La température
   synthétique de `Building.meteo` ne produit pas de rayonnement.
4. **Horodatage** : série indexée, fuseau et instant représentatif de l'heure à
   vérifier.
5. **Azimut** pvlib : N = 0, E = 90, S = 180, O = 270.
6. **Vitrage** : angle d'incidence par `pvlib.iam`, modèle à sourcer
   (Ballarini utilise celui de Karlsson & Roos). g, cadre et masque sans défaut.

---

## 4. Structure cible [RAISONNEMENT appuyé sur le § 2]

### 4.1 Nœuds

```
air                              capacité de l'air (et mobilier si déclaré)
par paroi extérieure i           2 capacités (3R2C), orientation, inclinaison,
(murs et toiture)                absorptance, émissivité
masse intérieure                 cloisons, planchers intermédiaires
fenêtres j                       sans masse : U·A + gain solaire orienté
sol                              comme aujourd'hui
surfaces intérieures             nœuds SANS capacité, qui reçoivent le radiatif
```

Les nœuds sans capacité s'éliminent algébriquement : ils n'ajoutent pas d'état
à `simuler_annee`. La discrétisation exacte reste valable.

Le 2R1C actuel reste accepté (`paroi`), au bit près. Le 3R2C est une option.

### 4.2 Conditions aux limites

```
T_eq,i = T_ext + α_i · I_i / h_ext,i − Δ_ciel,i
```

`Δ_ciel,i` (rayonnement de grande longueur d'onde vers le ciel) dépend de
l'orientation par le facteur de vue. Il entre **dès l'ajout des parois**, et
non plus en option tardive : c'est une des deux causes d'écart dominantes chez
Ballarini. Son expression doit être sourcée (ISO 52016-1 ou VDI 6007-1) ; à nul,
le modèle redonne le résultat sans ciel.

```
Φ_sol = Σ_j g_j · A_j · (1 − f_cadre,j) · F_masque,j · I_efficace,j
```

Chaque source (solaire transmis, apports internes, émetteur) déclare sa part
**convective** (vers l'air) et **radiative** (vers les surfaces). Sans
déclaration : tout dans l'air, comme aujourd'hui.

### 4.3 Paramètres des parois

| Voie | Source | Statut |
|---|---|---|
| ajustement fréquentiel du 3R2C | Wang & Xu, éq. 8 à 29 | équations disponibles et lues ; cas de référence disponible |
| méthode matricielle périodique de VDI 6007 | Lauster ; formules reproduites par Kuniyoshi | à vérifier sur VDI 6007-1 |

Retenir d'abord l'**ajustement fréquentiel** : il traite les parois
multicouches à partir des seules données physiques et s'écrit avec `scipy`
(un optimiseur déterministe à la place de l'algorithme génétique, à vérifier
sur le tableau 2). La masse intérieure doit être **calculée à partir de ses
couches**, l'identification sur mesures restant une option séparée.

### 4.4 Un nœud par orientation

Wang & Xu séparent les orientations ; VDI 6007 les fusionne. [RAISONNEMENT]
Si plusieurs murs ont la même composition et les mêmes h, le réseau étant
linéaire, un nœud unique alimenté par la moyenne des `T_eq,i` pondérée par les
surfaces donne la même température d'air que N nœuds (gains intérieurs répartis
au prorata des surfaces, mêmes conditions initiales).

* Choix retenu : **un élément par paroi** (saisie claire, flux par façade,
  compositions différentes possibles).
* L'égalité ci-dessus sert de **test exact**, non encore exécuté.
* Un nœud d'air unique ne représente pas des façades à besoins opposés : ce
  n'est pas un modèle multizone.

---

## 5. Plan d'action

Règle : tout est **facultatif**, sorties figées avant et après, suite complète à
chaque étape.

| Étape | Contenu | Critère de fin |
|---|---|---|
| **0** | Stabiliser les modifications en cours (`BuildingRC.py`, nœud 995) ; figer les sorties | tests verts, référence enregistrée |
| **1** | Extraire `irradiance_sur_plan()` | PV identique au bit près ; nuit nulle ; contrôle sur une valeur publiée ; symétrie E/O contrôlée |
| **2** | Réduction de paroi multicouche en 3R2C | cas de Wang & Xu retrouvé (tableau 2), flux face à une référence détaillée |
| **3** | Surfaces sans capacité, parts convective/radiative, masse intérieure | sans les options : au bit près ; bilan d'énergie fermé |
| **4** | Fenêtres orientées et gains solaires | g = 0 redonne l'ancien ; bilan fermé |
| **5** | Parois et toiture orientées, `T_eq` avec soleil et ciel | α = 0 et ciel nul redonnent l'ancien ; test d'équivalence du § 4.4 |
| **6** | Option de consigne en température opérative | définition sourcée ; consigne d'air inchangée par défaut |
| **7** | Cas VDI 6007 puis BESTEST (600FF, 900FF, 600, 900, 620, 920) | écarts publiés, même hors plage |
| **8** | Comparaison à EnergyPlus, année complète, par sollicitation | voir § 6 |
| **9** | Selon les écarts : h extérieur selon le vent, calage | une amélioration à la fois, gain mesuré |
| **10** | Nœud 995 : listes de parois et fenêtres, météo et solaire, scène | ancienne scène rouverte sans changement |

### Avancement au 2026-11-29

| Étape | État | Mesure |
|---|---|---|
| 0 | faite : travail sur `BuildingRC.py` commité (`daa4450d`) | |
| 1 | faite : `SolarSystem.calculer_irradiance()` (méthode de la classe existante, avec `albedo`, `modele_ciel`, `decalage_position_min`) | sorties PV identiques au bit près (15 cas, 135 grandeurs) ; identités géométriques testées |
| 2 | faite : `CompositeWall.Object.reponse_frequentielle()` et `reduire_3r2c()` | tableau 2 de Wang & Xu retrouvé à moins de 2,5 % ; accord avec les CTF du tableau 1 |
| 3 à 5, 7 | faites : enveloppe orientée (`Building.enveloppe`), confrontée à BESTEST, Wang & Xu et Vivian | voir `VALIDATION_BUILDINGRC.md` |
| 6, 8, 10 | à faire (température opérative, EnergyPlus, nœud 995) | |

Reste ouvert sur l'étape 1 : aucun contrôle contre une **valeur publiée** de
position solaire (le rapport NREL n'a pas pu être téléchargé).

Règle d'architecture pour la suite : réutiliser les classes existantes
(`SolarSystem`, `CompositeWall`, `ThermalNetwork` et ses `HeatPort`,
`FluidPort` pour l'air) plutôt que d'en créer en parallèle.

L'étape 7 dépend de documents non détenus. En leur absence, les étapes 1 à 6 et
8 restent réalisables.

---

## 6. Protocole de validation

Inspiré de Ballarini et de Vivian.

1. **Rayonnement d'abord** : irradiation par façade, pvlib contre EnergyPlus,
   même fichier météo.
2. **Mêmes hypothèses** : g, absorptance, coefficients d'échange, ciel,
   répartition convective/radiative, type de consigne. Noter chaque écart
   d'hypothèse.
3. **Sollicitations une par une** : température extérieure ; + ventilation ;
   + apports internes ; + solaire. Pour séparer les contributions en puissance,
   imposer la même température intérieure dans toutes les simulations.
4. Puis activer le ciel et le vent pour **chiffrer** leur effet.
5. **Année complète**, évolution libre et chauffage/froid idéaux, au moins un
   bâtiment lourd et un léger, une orientation sud et une est/ouest.
6. **Sorties** : RMSE et écart maximal de température ; RMSE horaire des
   puissances rapportée à la charge moyenne ; besoins mensuels et annuels ;
   pointes de chaud et de froid.

**Objectifs proposés** (choix de projet, **pas** des seuils normatifs), calés sur
le 7R2C de Vivian face à TRNSYS : environ 0,35 K en évolution libre, 6 % en
chauffage et 9 % en froid sur le RMSE relatif horaire. Vivian impose les gains
solaires : avec notre propre calcul solaire, l'écart sera probablement plus
grand.

Les seuils ASHRAE Guideline 14 (horaire : NMBE ±10 %, CV(RMSE) 30 % ; mensuel :
±5 % et 15 %, **sources secondaires**) concernent l'énergie d'un modèle calé sur
des mesures.

---

## 7. À conserver [CODE]

Discrétisation exacte dans `simuler_annee` ; refus d'une enveloppe non
linéaire ; résidu mesuré dans `temperature_equilibre` ; règle « l'air neuf
remplace le renouvellement » ; bilan de masse air neuf / extrait /
infiltration ; limites écrites dans le docstring.

À corriger au passage : le docstring de `Fenetre` affiche `rac{1}` au lieu de
`\frac{1}`.

---

## 8. Documents

### Reçus et lus

| DOI | Article |
|---|---|
| `10.1016/j.ijthermalsci.2005.06.009` | Wang & Xu, 2006 |
| `10.1016/j.enbuild.2017.06.021` | Vivian et al., 2017 (manuscrit accepté) |
| `10.1016/j.buildenv.2013.12.016` | Lauster et al., 2014 (manuscrit accepté) |
| `10.1016/j.energy.2014.08.019` | Michalak, 2014 |
| `10.3390/en13236217` | Ballarini et al., 2020 |

### Encore utiles, par ordre d'importance

1. **ANSI/ASHRAE 140** avec ses résultats de référence. À défaut : Judkoff &
   Neymark, 1995, NREL/TP-472-6231 (<https://www.osti.gov/biblio/90674>).
2. **VDI 6007-1** (12 cas tests chiffrés, paramètres, température équivalente)
   et **VDI 6007-3** (rayonnement solaire).
3. **ISO 52016-1** et **ISO 52010-1**. Le dépôt note que l'ISO 52016 n'est pas
   détenue : aucune valeur ne doit en être citée tant qu'elle manque.
4. Karlsson & Roos, 2000, *Solar Energy* 69, 321–329, « Modelling the angular
   behaviour of the total solar energy transmittance of windows » (angle
   d'incidence des vitrages, référence citée par Ballarini ; DOI non relevé).

### Facultatifs

| DOI | Article | Utilité |
|---|---|---|
| `10.1016/j.enbuild.2013.01.014` | Ramallo-González et al., 2013 | autre réduction de paroi |
| `10.1016/S0360-1323(01)00121-4` | Gouda et al., 2002 | réduction d'ordre |
| `10.1016/j.enbuild.2011.02.005` | Bacher & Madsen, 2011 | calage (étape 9) |
| `10.1016/j.enbuild.2014.07.025` | Reynders et al., 2014 | qualité des données de calage |
| `10.1016/0038-092X(90)90055-H` | Perez et al., 1990 | diffus sur plan incliné |
