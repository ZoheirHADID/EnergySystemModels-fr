"""Liao & Zhao : les pages qui parlent de la pression optimale."""
import fitz

d = fitz.open(r"A:\OneDrive\Bibliographie\Articles scientifiques\liao2000.pdf")
for page in d:
    t = page.get_text()
    bas = t.lower()
    if "optimal pressure" in bas or "p opt" in bas or "p_opt" in bas:
        n = bas.count("optimal pressure")
        print("page %d : %d 'optimal pressure'" % (page.number + 1, n))
    if "correlated" in bas or "correlation of" in bas:
        print("   ... et parle de correlation")
