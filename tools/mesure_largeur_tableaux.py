# -*- coding: utf-8 -*-
"""Contrôle de largeur des tableaux d'une page construite (chapitre CEE).

Ouvre la page dans un VRAI moteur HTML (QtWebEngine, hors ligne) et compare,
pour chaque tableau, la largeur qu'il réclame à celle qui lui est offerte.
Sert de filet au CSS `_static/esm_pleine_largeur.css` : une règle du thème qui
réintroduirait un `nowrap` ou un plancher de largeur ferait réapparaître
« DEBORDE ».

    python tools/mesure_largeur_tableaux.py docs/_build/html/011-cee/index.html
    python tools/mesure_largeur_tableaux.py --mobile PAGE sortie.txt
    python tools/mesure_largeur_tableaux.py --rendu PAGE capture.png

Prérequis : `pip install PyQtWebEngine` (le moteur est un paquet séparé de
PyQt5). Sur une machine sans affichage, lancer avec
`ESM_QT_CLASSIQUE=1` et `QT_QPA_PLATFORM=windows` : la plateforme `offscreen`
de Qt n'ouvre pas de contexte OpenGL et le moteur ne charge alors rien.
"""
import json
import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
if os.environ.get("ESM_QT_CLASSIQUE") == "1":
    os.environ["QT_OPENGL"] = "software"
    os.environ.setdefault("QT_QUICK_BACKEND", "software")
os.environ.setdefault("QTWEBENGINE_CHROMIUM_FLAGS",
                      "--disable-gpu --disable-software-rasterizer "
                      "--no-sandbox --disable-dev-shm-usage")
os.environ.setdefault("QTWEBENGINE_DISABLE_SANDBOX", "1")
from PyQt5 import QtCore, QtWidgets  # noqa: E402
try:                                   # le moteur HTML est un paquet séparé
    from PyQt5 import QtWebEngineWidgets  # noqa: E402
except ImportError:                    # pragma: no cover - dépend de l'installation
    QtWebEngineWidgets = None

SONDE = r"""
(function () {
  function largeur(el) {
    if (!el) { return 0; }
    var st = window.getComputedStyle(el);
    var l = el.clientWidth;
    return l - parseFloat(st.paddingLeft || 0) - parseFloat(st.paddingRight || 0);
  }
  function premierLigne(t) {
    var tr = t.querySelector('tbody tr') || t.querySelector('tr');
    if (!tr) { return ''; }
    var tds = tr.querySelectorAll('td, th');
    var out = [];
    for (var k = 0; k < Math.min(tds.length, 2); k++) {
      out.push((tds[k].innerText || '').replace(/\s+/g, ' ').trim().slice(0, 28));
    }
    return out.join(' | ');
  }
  var dispo = largeur(document.querySelector('.rst-content'));
  var out = [];
  var tableaux = document.querySelectorAll('.rst-content table.docutils');
  for (var i = 0; i < tableaux.length; i++) {
    var t = tableaux[i];
    var cont = t.parentElement;
    var requis = 0;
    var lignes = t.querySelectorAll('tr');
    for (var j = 0; j < lignes.length; j++) {
      var r = lignes[j];
      var somme = 0;
      var cellules = r.querySelectorAll('td, th');
      for (var c = 0; c < cellules.length; c++) { somme += cellules[c].scrollWidth; }
      requis = Math.max(requis, somme);
    }
    out.push({
      index: i,
      conteneur: cont ? cont.className : '',
      conteneur_dispo: cont ? Math.round(largeur(cont)) : 0,
      conteneur_defile: cont ? (cont.scrollWidth > cont.clientWidth + 1) : null,
      table_largeur: Math.round(t.getBoundingClientRect().width),
      requis: Math.round(requis),
      base_px: window.getComputedStyle(t).fontSize,
      premier: premierLigne(t)
    });
  }
  return JSON.stringify({dispo: Math.round(dispo), doc: document.body.scrollWidth,
                         tableaux: out});
})();
"""


def mesure(chemin):
    if QtWebEngineWidgets is None:
        raise SystemExit(
            "QtWebEngine absent de PyQt5 : installer PyQtWebEngine "
            "(pip install PyQtWebEngine) pour mesurer la largeur des tableaux.")
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(sys.argv)
    vue = QtWebEngineWidgets.QWebEngineView()
    vue.setAttribute(QtCore.Qt.WA_DontShowOnScreen, True)
    vue.setAttribute(QtCore.Qt.WA_DeleteOnClose, False)
    vue.resize(1400, 1000)
    fini = {"ok": False}
    chemin_blanc = True

    def _charge(ok):
        fini["ok"] = ok
        if not ok:
            app.quit()
            return
        if chemin_blanc:
            # Une page blanche amorce le moteur, puis la page réelle est chargée
            # par le même objet : sans cela, le tout premier chargement n'aboutit
            # pas (le moteur n'est pas encore prêt).
            vue.page().loadFinished.disconnect(_charge)
            vue.page().loadFinished.connect(_terminer)
            vue.page().load(QtCore.QUrl.fromLocalFile(os.path.abspath(chemin)))

    def _terminer(ok):
        fini["ok"] = ok
        QtCore.QTimer.singleShot(400, lire)

    def lire():
        def _res(valeur):
            fini["resultat"] = valeur
            app.quit()
        vue.page().runJavaScript(SONDE, _res)

    vue.page().loadFinished.connect(_charge)
    vue.page().setHtml("<html><body>x</body></html>")
    QtCore.QTimer.singleShot(30000, app.quit)
    vue.show()
    app.exec_()
    vue.hide()
    return fini


def rendu(chemin, png, selector=""):
    """Capture la page telle qu'un navigateur la dessine (contrôle visuel)."""
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(sys.argv)
    vue = QtWebEngineWidgets.QWebEngineView()
    vue.resize(1400, 1000)
    etat = {"prete": False}

    def _blanc(ok):
        if not ok:
            app.quit()
            return
        if not etat["prete"]:
            etat["prete"] = True
            vue.page().loadFinished.disconnect(_blanc)
            vue.page().loadFinished.connect(_charge)
            vue.page().load(QtCore.QUrl.fromLocalFile(os.path.abspath(chemin)))

    def _charge(ok):
        if selector:
            vue.page().runJavaScript(
                "document.querySelector(%r).scrollIntoView({block: 'center'}); 1" % selector)
        QtCore.QTimer.singleShot(1200, capturer)

    def capturer():
        vue.grab().save(png)
        etat["png"] = png
        app.quit()

    vue.page().loadFinished.connect(_blanc)
    vue.page().setHtml("<html><body>x</body></html>")
    QtCore.QTimer.singleShot(30000, app.quit)
    vue.show()
    app.exec_()
    vue.hide()
    return etat


SONDE_LARGE = r"""
(function () {
  var out = [];
  function chaine(nom, el) {
    var st = el ? window.getComputedStyle(el) : null;
    out.push(nom + ' : ' + (el ? el.tagName + '.' + el.className : 'ABSENT') +
             ' ox=' + (st ? st.overflowX : '-') + ' oy=' + (st ? st.overflowY : '-') +
             ' w=' + (el ? Math.round(el.getBoundingClientRect().width) : 0));
  }
  chaine('body', document.body);
  chaine('grid', document.querySelector('.wy-grid-for-nav'));
  chaine('nav', document.querySelector('nav.wy-nav-side'));
  chaine('side-scroll', document.querySelector('.wy-side-scroll'));
  chaine('menu', document.querySelector('.wy-menu-vertical'));
  chaine('section', document.querySelector('section.wy-nav-content-wrap'));
  chaine('content', document.querySelector('.wy-nav-content'));
  chaine('footer', document.querySelector('footer'));
  var main = document.querySelector('[role="main"]');
  chaine('main', main);
  out.push('doc scrollWidth ' + document.documentElement.scrollWidth +
           ' clientWidth ' + document.documentElement.clientWidth);
  var p = document.querySelector('p.caption');
  if (p) {
    var sp = document.createElement('span');
    sp.style.whiteSpace = 'normal';
    sp.style.display = 'block';
    sp.style.width = '100%';
    out.push('caption : texte ' + Math.round(p.getBoundingClientRect().width) + ' px, sw ' + p.scrollWidth);
  }
  return out.join('\n');
})();
"""


def largeur(chemin):
    """Éléments qui dépassent la largeur du document (diagnostic)."""
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(sys.argv)
    vue = QtWebEngineWidgets.QWebEngineView()
    vue.resize(1400, 1000)
    etat = {"prete": False}

    def _blanc(ok):
        if not ok:
            app.quit()
            return
        if not etat["prete"]:
            etat["prete"] = True
            vue.page().loadFinished.disconnect(_blanc)
            vue.page().loadFinished.connect(_charge)
            vue.page().load(QtCore.QUrl.fromLocalFile(os.path.abspath(chemin)))

    def _charge(ok):
        QtCore.QTimer.singleShot(400, lire)

    def lire():
        vue.page().runJavaScript(SONDE_LARGE, _res)

    def _res(valeur):
        etat["resultat"] = valeur
        app.quit()

    vue.page().loadFinished.connect(_blanc)
    vue.page().setHtml("<html><body>x</body></html>")
    QtCore.QTimer.singleShot(30000, app.quit)
    vue.show()
    app.exec_()
    vue.hide()
    return etat


SONDE_MOBILE = r"""
(function () {
  function largeur(el) {
    if (!el) { return 0; }
    var st = window.getComputedStyle(el);
    return el.clientWidth - parseFloat(st.paddingLeft || 0) - parseFloat(st.paddingRight || 0);
  }
  var dispo = largeur(document.querySelector('.rst-content'));
  var out = [];
  var tableaux = document.querySelectorAll('.rst-content table.docutils');
  for (var i = 0; i < tableaux.length; i++) {
    var t = tableaux[i];
    var cont = t.parentElement;
    var requis = 0;
    var lignes = t.querySelectorAll('tr');
    for (var j = 0; j < lignes.length; j++) {
      var cellules = lignes[j].querySelectorAll('td, th');
      var somme = 0;
      for (var c = 0; c < cellules.length; c++) { somme += cellules[c].scrollWidth; }
      requis = Math.max(requis, somme);
    }
    out.push({index: i, conteneur_dispo: cont ? Math.round(largeur(cont)) : 0,
              table_largeur: Math.round(t.getBoundingClientRect().width),
              requis: Math.round(requis),
              conteneur_defile: cont ? (cont.scrollWidth > cont.clientWidth + 1) : null});
  }
  return JSON.stringify({dispo: Math.round(dispo),
                         doc: document.documentElement.scrollWidth,
                         tableaux: out});
})();
"""


def mesure_mobile(chemin, largeurs=(1400, 1024, 768, 414)):
    """Largeur des tableaux à plusieurs largeurs de fenêtre (responsive)."""
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(sys.argv)
    vue = QtWebEngineWidgets.QWebEngineView()
    vue.resize(largeurs[0], 1000)
    etat = {"prete": False, "resultats": [], "largeurs": list(largeurs)}

    def _blanc(ok):
        if not ok:
            app.quit()
            return
        if not etat["prete"]:
            etat["prete"] = True
            vue.page().loadFinished.disconnect(_blanc)
            vue.page().loadFinished.connect(_charge)
            vue.page().load(QtCore.QUrl.fromLocalFile(os.path.abspath(chemin)))

    def _charge(ok):
        QtCore.QTimer.singleShot(600, suivant)

    def suivant():
        vue.page().runJavaScript(SONDE_MOBILE, _res)

    def _res(valeur):
        etat["resultats"].append((vue.width(), valeur))
        etat["largeurs"].pop(0)
        if etat["largeurs"]:
            vue.resize(etat["largeurs"][0], 1000)
            QtCore.QTimer.singleShot(600, suivant)
        else:
            app.quit()

    vue.page().loadFinished.connect(_blanc)
    vue.page().setHtml("<html><body>x</body></html>")
    QtCore.QTimer.singleShot(60000, app.quit)
    vue.show()
    app.exec_()
    vue.hide()
    return etat


if __name__ == "__main__":
    if sys.argv[1] == "--rendu":
        print(rendu(sys.argv[2], sys.argv[3]))
        raise SystemExit(0)
    if sys.argv[1] == "--mesure":
        resultat = mesure(sys.argv[2])
        with open(sys.argv[3], "w", encoding="utf-8") as f:
            f.write(resultat.get("resultat", repr(resultat)))
        raise SystemExit(0)
    if sys.argv[1] == "--large":
        resultat = largeur(sys.argv[2])
        with open(sys.argv[3], "w", encoding="utf-8") as f:
            f.write(resultat.get("resultat", repr(resultat)))
        raise SystemExit(0)
    if sys.argv[1] == "--page":
        resultat = mesure(sys.argv[2])
        with open(sys.argv[3], "w", encoding="utf-8") as f:
            f.write(resultat.get("resultat", repr(resultat)))
        raise SystemExit(0)
    if sys.argv[1] == "--mobile":
        resultat = mesure_mobile(sys.argv[2])
        with open(sys.argv[3], "w", encoding="utf-8") as f:
            for largeur_vue, valeur in resultat["resultats"]:
                f.write("=== fenetre %d px\n%s\n" % (largeur_vue, valeur))
        raise SystemExit(0)
    chemin = sys.argv[1]
    if QtWebEngineWidgets is None:
        # Repli : lance ce même script avec le paquet PyQtWebEngine s'il est
        # installé ailleurs (venv nommé par la variable ESM_PYTHON).
        if os.environ.get("ESM_MESURE_REPLI") != "1":
            print("QtWebEngine absent : mesure impossible dans cet interpréteur.")
            raise SystemExit(3)
    res = mesure(chemin)
    if "resultat" not in res:
        print("mesure impossible :", res)
        raise SystemExit(2)
    data = json.loads(res["resultat"])
    print("contenu disponible : %d px" % data["dispo"])
    for t in data["tableaux"]:
        etat = "DEBORDE" if t["requis"] > t["conteneur_dispo"] + 1 else "tient"
        print("%2d %-7s table %4d px pour %4d dispo (conteneur %s, defile=%s) base %s | %s"
              % (t["index"], etat, t["requis"], t["conteneur_dispo"],
                 t["conteneur"], t["conteneur_defile"], t["base_px"], t["premier"]))
