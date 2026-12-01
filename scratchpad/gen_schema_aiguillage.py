"""Genere les schemas d'aiguillage des pages usage/section-*.rst.

Chaque page est un point de depart : une liste de questions et, en face, la page
qui porte l'exemple. La figure montre ce trajet dans les deux sens.
"""
import io

W, H = 960, 330
ENCRE, BLEU, VERT, ORANGE, GRIS, ROUGE = ("#1f2933", "#2670a8", "#2f7d4f",
                                          "#b46a00", "#7b8794", "#c0392b")
SECTIONS = {
    "section-1-achat-facturation": (
        "Achat et facturation de l'energie",
        "010-achat-energie",
        [("Ma facture est-elle juste ?", "guide_audit_facture"),
         ("Combien coute le reseau ?", "contrat_electricite"),
         ("Quel tarif souscrire ?", "contrat_electricite"),
         ("Et le gaz ? Et l'Algerie ?", "contrat_gaz")],
        BLEU),
    "section-2-donnees-production": (
        "Donnees et production d'energie",
        "008-meteo / 009-pv-solaire",
        [("Quelle meteo sur l'annee ?", "008-meteo"),
         ("Combien produit mon champ PV ?", "009-pv-solaire"),
         ("Et l'autoconsommation ?", "009-pv-solaire")],
        ORANGE),
    "section-3-transformation": (
        "Transformation de l'energie -- utilites",
        "002-thermodynamic_cycles",
        [("Quel COP pour ma machine ?", "chiller"),
         ("Monter le cycle a la main", "compressor + ..."),
         ("Froid a partir de chaleur ?", "froid_absorption")],
        VERT),
    "section-5-usages-finaux": (
        "Usages finaux de l'energie",
        "003-ahu / 003-batiment / 006-007",
        [("Etat de mon air neuf ?", "cta_air_neuf"),
         ("Quelle puissance de batterie ?", "batteries"),
         ("Comment reagit le batiment ?", "003-batiment"),
         ("Que puis-je recuperer ?", "pinch_analysis")],
        ROUGE),
}


def schemas(cle, titre_section, chapitre, questions, coul):
    p = []
    add = p.append

    def texte(x, y, s, taille=11, couleur=ENCRE, ancre="middle", gras=False,
              mono=False):
        fam = ('Consolas, Courier New, monospace' if mono
               else 'Segoe UI, Arial, Helvetica, sans-serif')
        add('<text x="%s" y="%s" fill="%s" text-anchor="%s" font-family="%s" '
            'font-size="%s"%s>%s</text>'
            % (x, y, couleur, ancre, fam, taille,
               ' font-weight="600"' if gras else "", s))

    add('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
        'viewBox="0 0 %d %d" role="img" aria-label="Point de depart : la '
        'question a gauche, la page qui porte l exemple a droite">'
        % (W, H, W, H))
    add('<title>%s : de la question a la page</title>' % titre_section)
    add('<defs>')
    add('<marker id="m" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="5" markerHeight="5" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % GRIS)
    add('</defs>')
    add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

    # entetes des deux colonnes
    add('<rect x="40" y="34" width="330" height="34" rx="6" '
        'fill="#f7f9fb" stroke="%s" stroke-width="1.2"/>' % GRIS)
    texte(205, 56, "votre question", 11, GRIS, gras=True)
    add('<rect x="600" y="34" width="320" height="34" rx="6" fill="#ffffff" '
        'stroke="%s" stroke-width="1.6"/>' % coul)
    texte(760, 56, chapitre, 9 if len(chapitre) > 18 else 10, coul,
          gras=True, mono=True)

    n = len(questions)
    pas = 44
    y0 = 112
    for i, (q, page) in enumerate(questions):
        y = y0 + i * pas
        add('<rect x="40" y="%d" width="330" height="32" rx="6" '
            'fill="#f7f9fb" stroke="%s" stroke-width="1"/>' % (y, GRIS))
        texte(58, y + 21, "« %s »" % q, 9 if len(q) > 26 else 10, ENCRE,
              ancre="start")
        # la fleche
        add('<line x1="374" y1="%d" x2="592" y2="%d" stroke="%s" '
            'stroke-width="1.6" marker-end="url(#m)"/>'
            % (y + 16, y + 16, GRIS))
        # la page cible
        add('<rect x="600" y="%d" width="320" height="32" rx="6" '
            'fill="#ffffff" stroke="%s" stroke-width="1.4"/>' % (y, coul))
        texte(618, y + 21, page, 10, coul, ancre="start", mono=True)

    # bas de page
    yb = y0 + n * pas + 8
    add('<rect x="40" y="%d" width="880" height="36" rx="6" fill="#ffffff" '
        'stroke="%s" stroke-width="1.2"/>' % (yb, GRIS))
    texte(480, yb + 23, "cette page n'affiche aucun code : elle vous envoie "
          "la ou l'exemple s'execute", 10, GRIS)

    add('</svg>')
    return "\n".join(p) + "\n"


for cle, (titre, chapitre, questions, coul) in SECTIONS.items():
    chemin = "docs/source/images/schema_aiguillage_%s.svg" % cle
    io.open(chemin, "w", encoding="utf-8", newline="").write(
        schemas(cle, titre, chapitre, questions, coul))
    print("ecrit :", chemin)
