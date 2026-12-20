p = r"C:\Users\zohei\AppData\Local\Temp\boucle-loop-energysystemmodels.xml"
b = open(p, "rb").read()
print("taille :", len(b))
print("entete :", b[:4].hex(" "))
# decoder puis reencoder pour voir si le texte survit
t = b.decode("utf-16")
print("nb caracteres :", len(t))
print("aller-retour identique :", t.encode("utf-16") == b)
ligne = t.splitlines()[13]
print("ligne 14 :", ligne)
print("reencodee :", ligne.encode("utf-16-le")[:40].hex(" "))
print("fin fichier :", repr(t[-40:]))
