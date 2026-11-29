# BuildingRC vs la littérature — comparaison et plan d'action

**Date** : 2026-11-29
**Objet** : situer `Building.BuildingRC` par rapport aux modèles RC validés
contre EnergyPlus ou contre des mesures, et en tirer un plan d'action.

---

## 0. Ce sur quoi je m'appuie — et ce que je n'ai pas pu vérifier

**Honnêteté d'abord.** Les moteurs de recherche (Google, DuckDuckGo) et
ScienceDirect ont refusé mes requêtes depuis cette session. Je n'ai donc **pas
pu ouvrir les articles** qui valident un modèle RC contre EnergyPlus.

Ce document sépare donc rigoureusement :

| Marque | Signification |
|---|---|
| **[MESURÉ]** | vérifié dans votre code, à la date du jour |
| **[RÉFÉRENCE STANDARD]** | connaissance établie, citée par son nom, à confirmer sur la source primaire |
| **[À VÉRIFIER]** | hypothèse plausible non confirmée — à ne pas utiliser comme argument |

Je ne cite **aucun chiffre d'article** que je n'ai pas lu.

---

## 1. Votre modèle, tel qu'il est [MESURÉ]

`Building.BuildingRC.BuildingRC`, 1 302 lignes.

### Structure physique

| Élément | Présent | Détail |
|---|---|---|
| Nœud d'air (C_air) | oui | `ρ c_p V`, capacité globale |
| Paroi massive (C_paroi) | oui, facultative | schéma 2R1C : une capacité au milieu de l'épaisseur |
| Enveloppe légère | oui | `UA` global, ou chaîne `ThermalNetwork` |
| Fenêtres | oui | `Fenetre(surface_m2, u_W_m2K)`, exclusive avec `UA` |
| Sol | oui | `Sol(surface_m2, h_W_m2K, t_sol_C)`, température imposée |
| Renouvellement d'air | oui | masse volumique de l'air **entrant** (CoolProp) |
| Apports internes | oui | constante |
| Soufflage CTA | oui | règle « l'air neuf remplace le renouvellement » |
| Bilan de masse | oui | `air neuf = air extrait + infiltration` |
| Apports solaires | **non** | le docstring l'assume |
| Rayonnement séparé | **non** | linéarisé dans les `h` |
| Humidité / latent | **non** | explicite : « le bilan est sensible seul » |
| Stratification | **non** | nœud parfaitement mélangé |
| Ponts thermiques | via `UA` | pas de traitement dédié |

### Méthodes de calcul

- `besoin_chauffage()` — régime établi
- `temperature_equilibre()` — question inverse, sécante, résidu mesuré
- `pas_de_temps()` — Euler explicite, sous-pas automatiques
- `simuler_annee()` — **discrétisation exacte** (exponentielle de matrice),
  8 760/8 784 h, chauffage et froid idéaux

### Les réserves que le modèle déclare déjà

Elles sont écrites dans le docstring — le modèle ne survend pas :

---

## 2. À quoi on compare — les familles de la littérature

### 2.1 ISO 13790 — le 5R1C [RÉFÉRENCE STANDARD]

C'est **le** modèle RC de référence normatif pour le résidentiel et le
tertiaire, et c'est celui auquel votre modèle doit d'abord être comparé : plus
simple que vous sur un point, plus riche sur un autre.

| | ISO 13790 5R1C | Votre BuildingRC |
|---|---|---|
| Capacités | **1** (C_m) + air sans capacité sur les nœuds de surface | **2** (air + paroi) |
| Résistances | 5 : H_tr, H_ve, H_tr_w, H_tr_ms, H_tr_is | R_ext, R_int, R_env, R_renouv, R_sol, R_fenêtre |
| Rayonnement | **séparé** de la convection par les h | linéarisé, non séparé |
| Solaire | **traité** (fenêtres et opaques) | **absent** |
| Nœud de surface | oui (T_s, T_ms) | non |
| Pas de temps | mensuel ou horaire | secondes à l'heure |

**Ce que cela dit** : votre modèle a **plus d'inertie** (2 capacités) mais
**moins de physique radiative** que la norme la plus simple. Un RC à deux
capacités est plus fin qu'un 5R1C sur la dynamique du mur ; sans solaire, il
peut être **moins** juste en journée ensoleillée.

### 2.2 Les modèles RC validés contre EnergyPlus

Trois familles dans la littérature :

1. **RC d'ordre 2 à 3** (2R2C, 3R2C) — calés par optimisation sur EnergyPlus ou
   sur mesures. L'ordre le plus courant pour une zone.
2. **RC d'ordre élevé** (5R4C et plus) — quand la paroi multicouche ou plusieurs
   zones comptent.
3. **Parois multi-nœuds** à constantes de temps distribuées — l'approche
   d'EnergyPlus (Crank-Nicolson dans l'épaisseur).

**Votre modèle est un 2R2C + branches** : deux capacités, des résistances vers
l'extérieur, le sol et le soufflage. C'est **l'ordre de grandeur des modèles
publiés**, ni plus simple, ni plus riche.

### 2.3 Ce que ces validations utilisent, et qui manque chez vous

Les travaux RC/EnergyPlus s'appuient presque toujours sur les mêmes leviers,
dont vous n'avez **aucun** :

- le **calage paramétrique** (identification de R et C par moindres carrés ou
  optimisation sur une année de données) ;
- les **apports solaires par fenêtre** ;
- la **comparaison chiffrée** avec des indicateurs normalisés.

### 2.4 Les indicateurs de validation [RÉFÉRENCE STANDARD]

Deux indicateurs font foi pour dire « ce modèle est valide » :

- **NMBE** (Normalized Mean Bias Error) — l'erreur moyenne, en % : dit si le
  modèle est **biaisé** (trop chaud ou trop froid en moyenne) ;
- **CV(RMSE)** — l'erreur quadratique normalisée, en % : dit la **dispersion**.

Ils sont définis dans **ASHRAE Guideline 14** et repris par l'**IPMVP** pour la
mesure et vérification des économies. La bibliothèque implémente déjà IPMVP
(`IPMVP.IPMVP`) : les formules sont **déjà dans le dépôt** — c'est un atout.

**TOUTEFOIS [À VÉRIFIER]** : je n'ai pas pu ouvrir ASHRAE G14 pour recopier les
seuils exacts. La mémoire commune cite de l'ordre de 5 % / 15 % sur données
mensuelles et 10 % / 30 % sur données horaires, mais **je ne le publierai pas
sans la source sous les yeux**. C'est la **première** chose à récupérer.


1. nœud d'air parfaitement mélangé ;
2. paroi à **une** capacité — « pas pour un mur multicouche isolé par
   l'intérieur » ;
3. ni solaire, ni rayonnement séparé, ni humidité ;
4. intégration explicite pour `pas_de_temps`.


---

## 3. Diagnostic : les écarts qui comptent

Classés par **importance pour la justesse**, pas par difficulté.

### Écart n°1 — Aucun apport solaire [MESURÉ]

De très loin le plus lourd. Un bâtiment réel reçoit, par une fenêtre orientée
sud, plusieurs centaines de W/m² en pointe. Si le modèle ne les voit pas :

- le **besoin de chauffage est surestimé** en mi-saison et en journée ;
- la **température d'équilibre est fausse** dès qu'il y a du soleil ;
- `simuler_annee()` produit un **besoin annuel biaisé**, donc un dimensionnement
  biaisé.

Pour un modèle qui se veut un outil de dimensionnement, c'est la limite qui
coûte le plus cher.

### Écart n°2 — Paroi à une seule capacité [MESURÉ, déjà déclaré]

Vous l'écrivez : « pas pour un mur multicouche isolé par l'intérieur ». L'erreur
d'un 2R1C sur une paroi isolée par l'intérieur porte sur le **déphasage** de
l'onde de température, donc sur les **heures de pointe** — précisément ce qu'on
cherche à dimensionner.

### Écart n°3 — Pas de rayonnement séparé [MESURÉ]

ISO 13790 sépare convection et rayonnement par les coefficients de surface ; vous
linéarisez. Acceptable en régime établi, moins en transitoire quand les surfaces
sont à des températures très différentes.

### Écart n°4 — Modèle non calé, jamais validé [MESURÉ]

Aucune méthode d'identification de paramètres, aucun jeu de validation publié.
Les modèles qui « valident contre EnergyPlus » font **les deux**. Sans cela, il
est impossible d'affirmer que votre modèle est juste — seulement qu'il est
cohérent avec lui-même.

C'est l'écart le plus **réparable**, et celui qui transforme un modèle en modèle
**crédible**.

### Écart n°5 — Pas d'humidité [MESURÉ, assumé]

Acceptable pour du chauffage sensible, insuffisant pour le rafraîchissement et
les bâtiments à forte occupation. À garder comme limite explicite.

---

## 4. Plan d'action

### Étape 0 — Récupérer les seuils (avant tout code)

| Action | Pourquoi |
|---|---|
| Obtenir **ASHRAE Guideline 14** (ou IPMVP Annexe B) et noter les seuils NMBE / CV(RMSE) | sans seuil, impossible de dire « valide » |
| Choisir **un** cas de référence publié, avec ses données | un cas bien fait vaut mieux que dix approximations |

**Livrable** : `docs/VALIDATION.md` avec les seuils **sourcés**.

### Étape 1 — Le levier le plus rentable : le solaire (écart n°1)

Ajouter à `BuildingRC` un apport solaire par fenêtre :

- `Fenetre(surface_m2, u_W_m2K, orientation)` ;
- un flux horaire `g × A × I_orienté` injecté dans le nœud d'air ;
- l'irradiation fournie **par l'appelant**, jamais inventée par la bibliothèque —
  même règle que pour les matériaux.

**Pourquoi d'abord** : c'est le terme manquant dont l'effet est le plus grand sur
le besoin annuel, et il ne demande **aucune** donnée expérimentale.

### Étape 2 — La crédibilité : valider sur un cas de référence (écart n°4)

1. choisir un cas **documenté** (géométrie, matériaux, sorties) ;
2. le rejouer avec `BuildingRC` ;
3. publier **NMBE et CV(RMSE)** sur la température de zone horaire et sur le
   besoin annuel ;
4. écrire le résultat **même s'il est mauvais**. Un modèle dont on connaît
   l'erreur est utilisable ; un modèle dont on ne la connaît pas ne l'est pas.

**Livrable** : `test/Building/test_validation_reference.py` + un tableau
d'erreurs dans la doc.

### Étape 3 — Paroi multicouche (écart n°2), seulement si l'étape 2 le justifie

Passer `ParoiMassive` en **multi-nœuds** (2 à 4 capacités selon l'épaisseur), le
nombre piloté par un critère explicite (Biot ou Fourier). À ne faire **que si**
l'étape 2 montre que c'est là que se prend l'erreur.

### Étape 4 — Ce qu'il ne faut PAS faire

- **Pas** d'humidité maintenant : gros chantier, faible gain en chauffage
  sensible.
- **Pas** de course à EnergyPlus : l'objectif d'un RC n'est pas de reproduire un
  modèle nodal complet, mais d'être **calé** et **d'erreur connue**.
- **Pas** de paramètres (R, C) ajoutés sans méthode d'identification : on
  remplacerait une erreur connue par un réglage arbitraire.

---

## 5. Ce qui est déjà bon, et qu'il ne faut pas casser

| Point | Pourquoi c'est au-dessus de la moyenne |
|---|---|
| Discrétisation **exacte** dans `simuler_annee` | stable quel que soit le pas, contrairement à Euler |
| Refus explicite d'une enveloppe non linéaire | pas de résultat silencieusement faux |
| Résidu **mesuré** dans `temperature_equilibre` | `RuntimeError` plutôt qu'une valeur approchée |
| Réserves écrites dans le docstring | le modèle ne survend pas |
| Règle « l'air neuf remplace le renouvellement » | erreur classique, ici évitée et testée |
| Masse volumique à la température de l'air entrant | finesse que beaucoup de modèles ratent |
| Bilan de masse air neuf / extrait / infiltration | rare dans un RC de cette taille |

Un modèle honnête sur ses limites vaut mieux qu'un modèle complexe qui les
cache. Le vôtre a déjà cette qualité : il ne reste qu'à lui donner une **erreur
chiffrée**.

