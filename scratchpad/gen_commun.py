"""Briques communes des generateurs de schemas SVG."""
import io

ENCRE, BLEU, VERT, ORANGE, GRIS, ROUGE = ("#1f2933", "#2670a8", "#2f7d4f",
                                          "#b46a00", "#7b8794", "#c0392b")


def texte(add, x, y, s, taille=11, couleur=ENCRE, ancre="middle", gras=False,
          mono=False):
    fam = ('Consolas, Courier New, monospace' if mono
           else 'Segoe UI, Arial, Helvetica, sans-serif')
    add('<text x="%s" y="%s" fill="%s" text-anchor="%s" font-family="%s" '
        'font-size="%s"%s>%s</text>'
        % (x, y, couleur, ancre, fam, taille,
           ' font-weight="600"' if gras else "", s))


def entete(p, titre, w, h):
    add = p.append
    add('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
        'viewBox="0 0 %d %d" role="img" aria-label="%s">' % (w, h, w, h, titre))
    add('<title>%s</title>' % titre)
    add('<defs>')
    for nom, c in (("ma", GRIS), ("mb", BLEU), ("mv", VERT), ("mo", ORANGE),
                   ("mr", ROUGE)):
        add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
            'markerWidth="5" markerHeight="5" orient="auto">'
            '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
    add('</defs>')
    add('<rect width="%d" height="%d" fill="#ffffff"/>' % (w, h))


def ecrire(p, chemin):
    io.open(chemin, "w", encoding="utf-8", newline="").write(
        "\n".join(p) + "\n")
    print("ecrit :", chemin)
